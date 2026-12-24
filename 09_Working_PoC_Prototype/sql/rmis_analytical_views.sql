-- ============================================================================
-- RMIS READ-ONLY ANALYTICAL VIEWS (PoC — 100% SYNTHETIC DATA WAREHOUSE)
-- Architecture: Risk Management DW -> Data Prep -> Analytical View -> Tableau
-- Guardrails  : 100% Read-Only (SELECT/VIEW only), Masked IDs, Zero Core Mod.
-- ============================================================================

-- 1. METRIC BASIS BRIDGE VIEW
-- Explicitly separates Gross Receivables (DPD & Stage 2 Ref) vs OJK Principal (Lancar/DPK/NPF)
DROP VIEW IF EXISTS vw_metric_basis_bridge;
CREATE VIEW vw_metric_basis_bridge AS
SELECT
    s.snapshot_date,
    s.product_scheme,
    c.economic_sector,
    s.kskc_code,
    COUNT(s.masked_contract_id)                                                                       AS active_contract_cnt,
    COUNT(DISTINCT s.masked_group_id)                                                                 AS active_group_cnt,
    -- Basis A: Contractual DPD over Gross Financing Receivables
    ROUND(SUM(s.gross_receivable_juta), 2)                                                            AS total_gross_receivable_juta,
    ROUND(SUM(CASE WHEN s.dpd_days = 0 THEN s.gross_receivable_juta ELSE 0 END), 2)                   AS gross_0_dpd_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 1 AND 30 THEN s.gross_receivable_juta ELSE 0 END), 2)      AS gross_1_30_dpd_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 31 AND 90 THEN s.gross_receivable_juta ELSE 0 END), 2)     AS gross_31_90_dpd_juta,
    ROUND(SUM(CASE WHEN s.dpd_days > 90 THEN s.gross_receivable_juta ELSE 0 END), 2)                  AS gross_gt_90_dpd_juta,
    -- Basis B: OJK Collectibility Proxy over Outstanding Principal (1-10 DPD is still Lancar!)
    ROUND(SUM(s.outstanding_principal_juta), 2)                                                       AS total_principal_ojk_juta,
    ROUND(SUM(CASE WHEN s.dpd_days <= 10 THEN s.outstanding_principal_juta ELSE 0 END), 2)            AS principal_lancar_0_10_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 1 AND 10 THEN s.outstanding_principal_juta ELSE 0 END), 2) AS principal_early_1_10_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 11 AND 90 THEN s.outstanding_principal_juta ELSE 0 END), 2) AS principal_dpk_proxy_11_90_juta,
    ROUND(SUM(CASE WHEN s.dpd_days > 90 THEN s.outstanding_principal_juta ELSE 0 END), 2)             AS principal_npf_gt_90_juta,
    -- Basis C: Accounting PSAK 109 Reference (Read-Only from Finance/ECL source, NOT equated to 31 DPD!)
    ROUND(SUM(CASE WHEN s.psak109_stage_official_ref = 'Stage 2' THEN s.gross_receivable_juta ELSE 0 END), 2) AS gross_stage2_ref_juta
FROM fact_contract_monthly_snapshot s
JOIN dim_contract_origination c
  ON s.masked_contract_id = c.masked_contract_id
WHERE s.contract_status = 'ACTIVE'
GROUP BY s.snapshot_date, s.product_scheme, c.economic_sector, s.kskc_code;

-- 2. DETECT: ROLL-RATE TRANSITION VIEW (Consistent Origin-Period Principal E_k(t) & Contract Count)
DROP VIEW IF EXISTS vw_detect_roll_rate;
CREATE VIEW vw_detect_roll_rate AS
WITH month_map AS (
    SELECT
        snapshot_date AS origin_month,
        LEAD(snapshot_date) OVER (ORDER BY snapshot_date) AS next_month
    FROM (SELECT DISTINCT snapshot_date FROM fact_contract_monthly_snapshot)
),
bucketed AS (
    SELECT
        s.snapshot_date,
        s.masked_contract_id,
        s.masked_group_id,
        s.product_scheme,
        c.economic_sector,
        s.kskc_code,
        s.outstanding_principal_juta,
        s.restructured_flag,
        CASE
            WHEN s.contract_status = 'PAID_OFF'    THEN '7_PAID_OFF'
            WHEN s.contract_status = 'WRITTEN_OFF' THEN '8_WRITTEN_OFF'
            WHEN s.dpd_days = 0                    THEN '0_0_DPD'
            WHEN s.dpd_days BETWEEN 1 AND 10       THEN '1_01_10_DPD'
            WHEN s.dpd_days BETWEEN 11 AND 30      THEN '2_11_30_DPD'
            WHEN s.dpd_days BETWEEN 31 AND 60      THEN '3_31_60_DPD'
            WHEN s.dpd_days BETWEEN 61 AND 90      THEN '4_61_90_DPD'
            ELSE                                        '5_GT_90_DPD'
        END AS dpd_bucket
    FROM fact_contract_monthly_snapshot s
    JOIN dim_contract_origination c
      ON s.masked_contract_id = c.masked_contract_id
)
SELECT
    m.origin_month,
    m.next_month,
    t0.product_scheme,
    t0.economic_sector,
    t0.kskc_code,
    t0.dpd_bucket                                           AS origin_bucket,
    COALESCE(t1.dpd_bucket, '7_PAID_OFF')                   AS dest_bucket,
    COUNT(t0.masked_contract_id)                            AS transition_contract_cnt,
    ROUND(SUM(t0.outstanding_principal_juta), 2)            AS transition_origin_principal_juta,
    SUM(CASE WHEN COALESCE(t1.dpd_bucket, '7_PAID_OFF') = '0_0_DPD'
              AND COALESCE(t1.restructured_flag, 0) = 1
              AND t0.dpd_bucket >= '2_11_30_DPD'
             THEN 1 ELSE 0 END)                             AS restructured_cure_cnt
FROM month_map m
JOIN bucketed t0
  ON t0.snapshot_date = m.origin_month
LEFT JOIN bucketed t1
  ON t1.masked_contract_id = t0.masked_contract_id
 AND t1.snapshot_date = m.next_month
WHERE m.next_month IS NOT NULL
  AND t0.dpd_bucket NOT IN ('7_PAID_OFF', '8_WRITTEN_OFF')
GROUP BY
    m.origin_month, m.next_month,
    t0.product_scheme, t0.economic_sector, t0.kskc_code,
    t0.dpd_bucket, COALESCE(t1.dpd_bucket, '7_PAID_OFF');

-- 3. DETECT: CONDITIONAL VINTAGE VIEW (Strictly Tenor >= 9m & Excluding FACTORING 1-6m!)
DROP VIEW IF EXISTS vw_detect_conditional_vintage;
CREATE VIEW vw_detect_conditional_vintage AS
WITH max_obs AS (
    SELECT MAX(snapshot_date) AS latest_snap FROM fact_contract_monthly_snapshot
),
eligible_contracts AS (
    SELECT
        c.masked_contract_id,
        c.vintage_month,
        c.disbursement_date,
        c.product_scheme,
        c.economic_sector,
        c.kskc_code,
        c.rule96_grade,
        c.tenor_months,
        c.initial_principal_juta
    FROM dim_contract_origination c
    WHERE c.product_scheme != 'FACTORING'
      AND c.tenor_months >= 9
      AND c.vintage_month >= '2024-07'
),
ever_delinq_by_mob AS (
    SELECT
        e.masked_contract_id,
        e.vintage_month,
        e.product_scheme,
        e.rule96_grade,
        e.initial_principal_juta,
        s.mob,
        MAX(s.dpd_days) OVER (
            PARTITION BY e.masked_contract_id
            ORDER BY s.mob
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS cum_max_dpd
    FROM eligible_contracts e
    JOIN fact_contract_monthly_snapshot s
      ON e.masked_contract_id = s.masked_contract_id
    WHERE s.mob BETWEEN 1 AND 12
)
SELECT
    vintage_month,
    product_scheme,
    mob,
    COUNT(DISTINCT masked_contract_id)                                                      AS observed_cohort_cnt,
    ROUND(SUM(initial_principal_juta), 2)                                                   AS observed_initial_principal_juta,
    SUM(CASE WHEN cum_max_dpd >= 11 THEN 1 ELSE 0 END)                                      AS ever_11dpd_cnt,
    ROUND(SUM(CASE WHEN cum_max_dpd >= 11 THEN initial_principal_juta ELSE 0 END), 2)       AS ever_11dpd_init_principal_juta,
    SUM(CASE WHEN cum_max_dpd >= 31 THEN 1 ELSE 0 END)                                      AS ever_31dpd_cnt,
    ROUND(SUM(CASE WHEN cum_max_dpd >= 31 THEN initial_principal_juta ELSE 0 END), 2)       AS ever_31dpd_init_principal_juta
FROM ever_delinq_by_mob
GROUP BY vintage_month, product_scheme, mob;

-- 4. DETECT (COMPLEMENTARY): FACTORING SHORT-TENOR INVOICE AGING & PAYOR CONCENTRATION
DROP VIEW IF EXISTS vw_detect_factoring_aging;
CREATE VIEW vw_detect_factoring_aging AS
SELECT
    s.snapshot_date,
    c.payor_masked_id,
    s.kskc_code,
    c.economic_sector,
    COUNT(s.masked_contract_id)                                                             AS active_invoice_cnt,
    ROUND(SUM(s.outstanding_principal_juta), 2)                                             AS factoring_principal_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 1 AND 10 THEN s.outstanding_principal_juta ELSE 0 END), 2)  AS past_due_1_10_juta,
    ROUND(SUM(CASE WHEN s.dpd_days BETWEEN 11 AND 30 THEN s.outstanding_principal_juta ELSE 0 END), 2) AS past_due_11_30_juta,
    ROUND(SUM(CASE WHEN s.dpd_days >= 31 THEN s.outstanding_principal_juta ELSE 0 END), 2)             AS past_due_ge_31_juta
FROM fact_contract_monthly_snapshot s
JOIN dim_contract_origination c
  ON s.masked_contract_id = c.masked_contract_id
WHERE s.contract_status = 'ACTIVE'
  AND s.product_scheme = 'FACTORING'
GROUP BY s.snapshot_date, c.payor_masked_id, s.kskc_code, c.economic_sector;

-- 5. PRIORITIZE BASE: ONE-OBLIGOR GROUP AGGREGATION + READ-ONLY LAR STATUS
DROP VIEW IF EXISTS vw_group_one_obligor_base;
CREATE VIEW vw_group_one_obligor_base AS
SELECT
    s.snapshot_date,
    s.masked_group_id,
    g.economic_sector,
    g.primary_kskc                                                      AS kskc_code,
    g.rule96_grade,
    COUNT(s.masked_contract_id)                                         AS active_contracts_in_group,
    GROUP_CONCAT(DISTINCT s.product_scheme)                             AS active_schemes,
    GROUP_CONCAT(DISTINCT c.asset_brand_category)                       AS collateral_brands,
    MIN(s.mob)                                                          AS youngest_contract_mob,
    MAX(s.dpd_days)                                                     AS group_worst_dpd,
    ROUND(SUM(s.outstanding_principal_juta), 2)                         AS group_principal_juta,
    ROUND(SUM(s.gross_receivable_juta), 2)                              AS group_gross_juta,
    MAX(s.restructured_flag)                                            AS any_restructured_flag,
    COALESCE(l.official_lar_flag, 0)                                    AS official_lar_flag,
    COALESCE(l.followup_status_readonly, 'Tidak Tersedia (Read-Only)')  AS followup_status_readonly,
    l.last_review_date
FROM fact_contract_monthly_snapshot s
JOIN dim_obligor_group g
  ON s.masked_group_id = g.masked_group_id
JOIN dim_contract_origination c
  ON s.masked_contract_id = c.masked_contract_id
LEFT JOIN ref_lar_followup_log l
  ON s.snapshot_date = l.snapshot_date
 AND s.masked_group_id = l.masked_group_id
WHERE s.contract_status = 'ACTIVE'
GROUP BY
    s.snapshot_date, s.masked_group_id,
    g.economic_sector, g.primary_kskc, g.rule96_grade,
    l.official_lar_flag, l.followup_status_readonly, l.last_review_date;
