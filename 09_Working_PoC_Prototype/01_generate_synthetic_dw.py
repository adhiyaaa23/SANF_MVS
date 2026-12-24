#!/usr/bin/env python3
"""
01_generate_synthetic_dw.py
Builds a 100% SYNTHETIC Risk Management Data Warehouse (SQLite: data/rmis_synthetic_dw.db)
calibrated to publicly disclosed aggregate proportions of SANF FY2025 (AR & Audited FS 2025):
- 4 Product Schemes: Finance Lease (~82.4%, tenor 36-60m), Consumer Financing (~13.9%, tenor 12-48m),
  Factoring (~3.1%, tenor 1-6m, invoice-based with Payor ID), Working Capital (~0.6%, tenor 24-36m).
- 7 Economic Sectors: Coal Mining (45%), Non-Coal Mining (14%), Transport & Logistics (23%),
  Agribusiness (6%), Forestry (6%), Construction (3%), Industry (3%).
- 17 KSKC + Head Office, heavy-tailed B2B corporate exposures, Rule 96 grades, asset brands,
  18 monthly snapshots (2025-01-31 to 2026-06-30), and read-only LAR follow-up logs.

DISCLAIMER: 100% synthetic dummy records. Contains ZERO real customer or internal SANF data.
"""

import pathlib
import sqlite3
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "rmis_synthetic_dw.db"

KSKC_LIST = [
    "KP-Jakarta", "KSKC-Balikpapan", "KSKC-Samarinda", "KSKC-Banjarmasin",
    "KSKC-Palembang", "KSKC-Pekanbaru", "KSKC-Jambi", "KSKC-Medan",
    "KSKC-Surabaya", "KSKC-Semarang", "KSKC-Bandung", "KSKC-Makassar",
    "KSKC-Kendari", "KSKC-Pontianak", "KSKC-Lampung", "KSKC-Cilegon",
    "KSKC-Cikarang", "KSKC-Berau",
]

SECTORS = [
    ("Pertambangan Batu Bara", 0.45),
    ("Transportasi & Logistik", 0.23),
    ("Pertambangan Non-Batu Bara", 0.14),
    ("Agribisnis", 0.06),
    ("Kehutanan", 0.06),
    ("Konstruksi", 0.03),
    ("Industri", 0.03),
]

BRANDS = [
    ("Komatsu", 0.37),
    ("Isuzu", 0.06),
    ("Hino", 0.06),
    ("UD Trucks", 0.06),
    ("Scania", 0.03),
    ("Hitachi / Mitsubishi", 0.02),
    ("Merek Lainnya", 0.40),
]

SNAPSHOT_MONTHS = pd.date_range("2025-01-31", "2026-06-30", freq="ME").strftime("%Y-%m-%d").tolist()


def build_synthetic_warehouse(seed: int = 2026) -> None:
    rng = np.random.default_rng(seed)

    # 1. Generate Obligor Groups (165 corporate B2B groups)
    n_groups = 165
    sec_names, sec_probs = zip(*SECTORS)
    group_sectors = rng.choice(sec_names, size=n_groups, p=sec_probs)
    mining_kskc_weights = np.array([
        0.10, 0.14, 0.12, 0.10, 0.09, 0.06, 0.05, 0.04,
        0.05, 0.03, 0.02, 0.04, 0.05, 0.03, 0.02, 0.02, 0.02, 0.02
    ])
    mining_kskc_weights /= mining_kskc_weights.sum()
    general_kskc_weights = np.ones(len(KSKC_LIST)) / len(KSKC_LIST)

    groups = []
    for g_idx in range(1, n_groups + 1):
        sec = group_sectors[g_idx - 1]
        w = mining_kskc_weights if "Pertambangan" in sec else general_kskc_weights
        kskc = rng.choice(KSKC_LIST, p=w)
        r96 = rng.choice(["Grade A (Low Risk)", "Grade B (Moderate)", "Grade C (Watch Project)"],
                         p=[0.52, 0.36, 0.12])
        # Latent credit stress propensity (higher in late-2025 commodity pressure for Grade B/C)
        base_hazard = 0.010 if "Grade A" in r96 else (0.026 if "Grade B" in r96 else 0.062)
        if "Pertambangan" in sec:
            base_hazard *= 1.18
        groups.append({
            "masked_group_id": f"GRP-SYN-{g_idx:03d}",
            "economic_sector": sec,
            "primary_kskc": kskc,
            "rule96_grade": r96,
            "latent_hazard": round(float(base_hazard), 5),
        })
    df_groups = pd.DataFrame(groups)

    # Payor pools for Factoring (SANF-Chain supply chain bouwheers)
    payor_ids = [f"PAYOR-SYN-{i:02d}" for i in range(1, 16)]
    payor_probs = rng.dirichlet(np.ones(len(payor_ids)) * 0.8)  # concentrated payors

    # 2. Generate Contracts (~520 B2B contracts across 4 schemes)
    scheme_specs = [
        ("FINANCE_LEASE", 355, (36, 48, 60), 23.5, 0.82),       # high-ticket heavy equipment
        ("CONSUMER_FINANCING", 95, (12, 24, 36, 48), 11.5, 0.65),
        ("FACTORING", 62, (2, 3, 4, 6), 5.4, 0.55),             # short invoice maturity 1-6m
        ("WORKING_CAPITAL", 23, (24, 36), 2.8, 0.50),
    ]
    brand_names, brand_probs = zip(*BRANDS)
    orig_months_pool = pd.date_range("2023-07-31", "2026-04-30", freq="ME")

    contracts = []
    c_counter = 1
    for scheme, n_c, tenors, median_miliar, sigma_ln in scheme_specs:
        for _ in range(n_c):
            grp = df_groups.iloc[rng.integers(0, n_groups)]
            tenor = int(rng.choice(tenors))
            # Factoring originates more recently due to 1-6m turnover
            if scheme == "FACTORING":
                disb_dt = pd.Timestamp(rng.choice(pd.date_range("2024-10-31", "2026-05-31", freq="ME")))
            else:
                disb_dt = pd.Timestamp(rng.choice(orig_months_pool))

            # Heavy-tailed Log-Normal principal (in Rp Juta)
            init_principal_juta = float(np.clip(
                rng.lognormal(mean=np.log(median_miliar * 1000.0), sigma=sigma_ln),
                450.0, 145000.0
            ))
            margin_rate = 0.145 if scheme != "FACTORING" else 0.045
            brand = "Invoice / Tanpa Agunan Unit" if scheme == "FACTORING" else str(rng.choice(brand_names, p=brand_probs))
            payor = str(rng.choice(payor_ids, p=payor_probs)) if scheme == "FACTORING" else None

            contracts.append({
                "masked_contract_id": f"CTR-SYN-{c_counter:04d}",
                "masked_group_id": grp["masked_group_id"],
                "product_scheme": scheme,
                "economic_sector": grp["economic_sector"],
                "kskc_code": grp["primary_kskc"],
                "rule96_grade": grp["rule96_grade"],
                "asset_brand_category": brand,
                "payor_masked_id": payor,
                "disbursement_date": disb_dt.strftime("%Y-%m-%d"),
                "vintage_month": disb_dt.strftime("%Y-%m"),
                "tenor_months": tenor,
                "initial_principal_juta": round(init_principal_juta, 2),
                "gross_margin_factor": 1.0 + margin_rate,
                "latent_hazard": grp["latent_hazard"],
            })
            c_counter += 1
    df_contracts = pd.DataFrame(contracts)

    # 3. Simulate Monthly Snapshots (2025-01-31 .. 2026-06-30) with realistic Markov DPD transitions
    snapshots = []
    for _, c in df_contracts.iterrows():
        disb = pd.Timestamp(c["disbursement_date"])
        tenor = int(c["tenor_months"])
        init_p = float(c["initial_principal_juta"])
        g_factor = float(c["gross_margin_factor"])
        haz = float(c["latent_hazard"])

        # Track DPD state from origination month up to last snapshot
        sim_months = pd.date_range(disb, "2026-06-30", freq="ME")
        dpd = 0
        status = "ACTIVE"
        restructured_ever = 0

        for m_idx, snap_ts in enumerate(sim_months):
            mob = m_idx  # 0 at disbursement month, 1 at first installment, etc.
            snap_str = snap_ts.strftime("%Y-%m-%d")

            if status in ("PAID_OFF", "WRITTEN_OFF"):
                break

            # Normal maturity or rare early settlement
            if mob >= tenor or (mob >= max(3, tenor // 2) and dpd == 0 and rng.random() < 0.012):
                status = "PAID_OFF"
                dpd = 0
                out_p = 0.0
                gross_r = 0.0
            else:
                # Elevate early-delinquency drift slightly during H2-2025..H1-2026 & around MOB 5-9
                wave = 1.38 if snap_ts >= pd.Timestamp("2025-08-31") else 1.0
                mob_bump = 1.35 if (5 <= mob <= 9 and c["product_scheme"] != "FACTORING") else 1.0
                p_slip = min(0.45, haz * wave * mob_bump)

                restructured_this_month = 0
                if dpd == 0:
                    if mob >= 1:
                        u0 = rng.random()
                        # Rare sudden external project shock (0 DPD -> 32..40 DPD directly)
                        if u0 < p_slip * 0.055:
                            dpd = int(rng.integers(32, 42))
                        elif u0 < p_slip:
                            dpd = int(rng.integers(2, 10))  # 1-10 DPD (still Lancar OJK)
                elif 1 <= dpd <= 10:
                    u = rng.random()
                    if u < 0.58:
                        dpd = 0  # cash cure
                    elif u < 0.80:
                        dpd = int(rng.integers(3, 10))  # stay 1-10
                    else:
                        dpd = int(rng.integers(12, 28))  # roll into 11-30 DPD (DPK early)
                elif 11 <= dpd <= 30:
                    u = rng.random()
                    p_worsen = 0.56 if (init_p >= 28000 or not c["rule96_grade"].startswith("Grade A")) else 0.32
                    if u < 0.20:
                        dpd = 0
                    elif u < 0.30:
                        dpd = int(rng.integers(3, 10))
                    elif u < (1.0 - p_worsen):
                        dpd = int(rng.integers(15, 30))
                    else:
                        dpd = int(rng.integers(32, 58))  # cross operational >= 31 DPD!
                elif 31 <= dpd <= 60:
                    u = rng.random()
                    if u < 0.14:
                        # Half of cures from 31-60 are restructured cures
                        dpd = 0
                        if rng.random() < 0.55:
                            restructured_this_month = 1
                            restructured_ever = 1
                    elif u < 0.30:
                        dpd = int(rng.integers(15, 29))
                    elif u < 0.78:
                        dpd = int(rng.integers(35, 60))
                    else:
                        dpd = int(rng.integers(62, 89))
                elif 61 <= dpd <= 90:
                    u = rng.random()
                    if u < 0.12:
                        dpd = 0
                        restructured_this_month = 1
                        restructured_ever = 1
                    elif u < 0.76:
                        dpd = int(rng.integers(63, 90))
                    else:
                        dpd = int(rng.integers(92, 135))  # NPF (>90 DPD)
                else:
                    # >90 DPD (kept small, mirroring SANF low NPF ~0.5-0.8%)
                    if rng.random() < 0.18:
                        dpd = int(rng.integers(40, 75))
                        restructured_ever = 1
                    else:
                        dpd = min(210, dpd + 30)

                rem_ratio = max(0.04, 1.0 - (mob / float(tenor)) * (0.92 if dpd <= 30 else 0.75))
                out_p = round(init_p * rem_ratio, 2)
                gross_r = round(out_p * (1.0 + (g_factor - 1.0) * rem_ratio), 2)

            if snap_str in SNAPSHOT_MONTHS:
                # Reference-only accounting Stage 2 PSAK 109 (includes qualitative/SICR/restructured even <31 DPD!)
                if dpd > 90:
                    stage_ref = "Stage 3"
                elif dpd >= 31 or restructured_ever == 1 or (c["rule96_grade"].startswith("Grade C") and dpd >= 11):
                    stage_ref = "Stage 2"
                else:
                    stage_ref = "Stage 1"

                snapshots.append({
                    "snapshot_date": snap_str,
                    "masked_contract_id": c["masked_contract_id"],
                    "masked_group_id": c["masked_group_id"],
                    "product_scheme": c["product_scheme"],
                    "kskc_code": c["kskc_code"],
                    "mob": int(mob),
                    "installment_seq_no": int(mob) if c["product_scheme"] != "FACTORING" else None,
                    "contract_status": status,
                    "dpd_days": int(dpd),
                    "outstanding_principal_juta": out_p,
                    "gross_receivable_juta": gross_r,
                    "restructured_flag": int(restructured_ever),
                    "psak109_stage_official_ref": stage_ref if status == "ACTIVE" else "CLOSED",
                })

    df_snap = pd.DataFrame(snapshots)

    # 4. Build Read-Only LAR / Watchlist Follow-Up Log for the latest snapshot
    latest_dt = SNAPSHOT_MONTHS[-1]
    latest_active = df_snap[(df_snap["snapshot_date"] == latest_dt) & (df_snap["contract_status"] == "ACTIVE")]
    grp_agg = latest_active.groupby("masked_group_id").agg(
        max_dpd=("dpd_days", "max"),
        any_restruct=("restructured_flag", "max"),
    ).reset_index()

    lar_rows = []
    statuses_pool = [
        "Dalam Evaluasi KSKC",
        "Konfirmasi Tagihan / Payor",
        "Kunjungan & Review Arus Kas Proyek",
        "Belum Ada Catatan Tinjauan",
    ]
    for _, gr in grp_agg.iterrows():
        if gr["max_dpd"] >= 1 or gr["any_restruct"] == 1:
            is_lar = 1 if (gr["max_dpd"] >= 11 or gr["any_restruct"] == 1) else 0
            st = str(rng.choice(statuses_pool, p=[0.34, 0.28, 0.20, 0.18]))
            lar_rows.append({
                "snapshot_date": latest_dt,
                "masked_group_id": gr["masked_group_id"],
                "official_lar_flag": is_lar,
                "followup_status_readonly": st,
                "last_review_date": "2026-06-25" if st != "Belum Ada Catatan Tinjauan" else None,
            })
    df_lar = pd.DataFrame(lar_rows)

    # Save to SQLite database
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(str(DB_PATH))
    df_groups.drop(columns=["latent_hazard"]).to_sql("dim_obligor_group", conn, index=False)
    df_contracts.drop(columns=["gross_margin_factor", "latent_hazard"]).to_sql("dim_contract_origination", conn, index=False)
    df_snap.to_sql("fact_contract_monthly_snapshot", conn, index=False)
    df_lar.to_sql("ref_lar_followup_log", conn, index=False)
    conn.close()

    # Print quick portfolio sanity summary for latest snapshot
    lat = df_snap[(df_snap["snapshot_date"] == latest_dt) & (df_snap["contract_status"] == "ACTIVE")]
    tot_gross = lat["gross_receivable_juta"].sum()
    tot_pokok = lat["outstanding_principal_juta"].sum()
    npf_pokok = lat.loc[lat["dpd_days"] > 90, "outstanding_principal_juta"].sum()
    dpk_pokok = lat.loc[lat["dpd_days"].between(11, 90), "outstanding_principal_juta"].sum()
    print(f"[OK] Created Synthetic RMIS DW: {DB_PATH}")
    print(f"     Groups: {len(df_groups)} | Contracts: {len(df_contracts)} | Monthly Snapshots: {len(df_snap):,}")
    print(f"     Latest ({latest_dt}) Active Gross: Rp{tot_gross/1e6:.2f}T | Pokok: Rp{tot_pokok/1e6:.2f}T | "
          f"DPK(DPD-proxy): {dpk_pokok/tot_pokok*100:.2f}% | NPF Gross: {npf_pokok/tot_pokok*100:.2f}%")


if __name__ == "__main__":
    build_synthetic_warehouse()
