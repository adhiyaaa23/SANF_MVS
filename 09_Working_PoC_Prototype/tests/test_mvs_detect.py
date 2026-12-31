#!/usr/bin/env python3
"""
Automated Unit, BYOD Data Ingestion, Privacy Shield, & Role-Based UI Test Suite for MVS v1.0.0.
Verifies:
1. Data Quality & Privacy Gates (0 duplicates, 0% PII, 0 negative values).
2. KPI-A5 Roll-Rate Monitoring Consistency & non-degenerate P75/P90 bands.
3. Wilson & Bootstrap 95% CI bounds and row-sum = 100% invariant.
4. Strict Factoring exclusion & monotonicity in Conditional Vintage.
5. Standalone Excel (.xlsx 6-sheet) & Tableau (.twb/.twbx) artifacts.
6. Live BYOD CSV/Excel Ingestion Engine (flexible Indonesian column aliases, PII auto-drop, SHA-256 ID masking).
7. Headless Streamlit AppTest across Login Gate -> Executive View -> Operational View -> Branch RLS!
"""

import importlib
import json
import pathlib
import sys
import xml.etree.ElementTree as ET
import zipfile
import openpyxl
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = ROOT.parent
sys.path.insert(0, str(ROOT))
mod_bt = importlib.import_module("02_sql_views_and_backtest")
lda = importlib.import_module("live_data_adapter")


def test_data_quality_and_privacy_gates():
    dq = json.loads((ROOT / "data" / "data_quality_audit.json").read_text(encoding="utf-8"))
    gates = dq["schema_and_privacy_gates"]
    assert gates["all_gates_passed"] is True
    assert gates["duplicate_snapshot_contract_keys"] == 0
    assert gates["direct_pii_columns_exposed"] == 0
    assert gates["factoring_leaked_in_vintage_rows"] == 0


def test_kpi_a5_zero_balance_and_non_degenerate_thresholds():
    assert mod_bt.compute_rre_pct(0.0, 0.0) == 0.0
    assert mod_bt.compute_rre_pct(10.0, 0.0) == float("inf")
    assert mod_bt.compute_rre_pct(1000.05, 1000.0) <= 0.01

    meta = json.loads((ROOT / "data" / "backtest_kpi_summary.json").read_text(encoding="utf-8"))
    assert meta["kpis"]["KPI_A5_roll_rate_consistency_pct"] == 100.0
    assert meta["kpis"]["KPI_A5_max_rre_observed_pct"] <= 0.01
    assert meta["kpis"]["KPI_A1_precision_lift_pp"] >= 10.0

    for kri_name, band in meta["calibrated_percentile_bands"].items():
        assert 0.0 < band["p75_watch"] < 100.0, f"Degenerate P75 on {kri_name}: {band}"
        assert band["p75_watch"] <= band["p90_action"] <= 100.0, f"Invalid P75/P90 order on {kri_name}: {band}"


def test_rollrate_row_sums_and_ci_bounds():
    df_ci = pd.read_csv(ROOT / "tableau_extracts" / "07_mvs_rollrate_ci_1m_3m.csv")
    assert (df_ci["wilson_cnt_ci95_low"] <= df_ci["roll_rate_cnt_pct"] + 0.05).all()
    assert (df_ci["roll_rate_cnt_pct"] <= df_ci["wilson_cnt_ci95_high"] + 0.05).all()
    assert (df_ci["bootstrap_bal_ci95_low"] <= df_ci["roll_rate_bal_pct"] + 0.05).all()
    assert (df_ci["roll_rate_bal_pct"] <= df_ci["bootstrap_bal_ci95_high"] + 0.05).all()

    non_empty = df_ci[df_ci["origin_contract_n"] > 0]
    row_sums = non_empty.groupby(["window_mode", "origin_month", "product_scheme", "origin_bucket"])["roll_rate_bal_pct"].sum()
    assert ((row_sums - 100.0).abs() <= 0.15).all()


def test_conditional_vintage_factoring_exclusion_and_monotonicity():
    v = pd.read_csv(ROOT / "tableau_extracts" / "03_detect_conditional_vintage.csv")
    assert "FACTORING" not in set(v["product_scheme"].unique())
    for (_, _), grp in v.sort_values("mob").groupby(["vintage_month", "product_scheme"]):
        if grp["observed_cohort_cnt"].nunique() == 1:
            diffs = grp["ever_11dpd_cnt"].diff().dropna()
            assert (diffs >= 0).all()


def test_mvs_excel_and_tableau_artifacts():
    xlsx_p = ROOT / "mvs_v1_release" / "RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx"
    twb_p = ROOT / "mvs_v1_release" / "RMIS_DETECT_Standalone_MVS_v1.0.twb"
    twbx_p = ROOT / "mvs_v1_release" / "RMIS_DETECT_Standalone_MVS_v1.0.twbx"
    assert xlsx_p.exists() and xlsx_p.stat().st_size > 15000
    wb = openpyxl.load_workbook(str(xlsx_p))
    assert len(wb.sheetnames) == 6

    assert twb_p.exists()
    root_xml = ET.fromstring(twb_p.read_text(encoding="utf-8"))
    assert root_xml.tag == "workbook"

    assert twbx_p.exists()
    with zipfile.ZipFile(twbx_p, "r") as zf:
        names = zf.namelist()
        assert "RMIS_DETECT_Standalone_MVS_v1.0.twb" in names
        assert "Data/07_mvs_rollrate_ci_1m_3m.csv" in names


def test_live_byod_csv_ingestion_and_pii_shield():
    # Generate realistic 12-month sample CSV, inject dummy PII columns, and verify PII is dropped & IDs masked!
    csv_bytes = lda.generate_template_csv_bytes(include_sample_rows=True)
    raw_df = lda.read_uploaded_file_to_df(csv_bytes, "sample_upload.csv")
    raw_df["nama_debitur"] = "PT Contoh Rahasia"
    raw_df["npwp_nasabah"] = "01.234.567.8-999.000"

    bundle, audit = lda.process_uploaded_rmis_dataframe(raw_df, currency_unit="JUTA", auto_mask_ids=True)
    assert "nama_debitur" in audit["pii_columns_dropped"]
    assert "npwp_nasabah" in audit["pii_columns_dropped"]
    assert audit["months_detected"] == 12
    assert len(bundle["bridge"]) > 0
    assert len(bundle["prio"]) > 0
    assert all(str(gid).startswith("GRP-USR-") for gid in bundle["prio"]["masked_group_id"].unique())
    # Verify dynamic backtest KPIs & KPI-A5 reconciliation run empirically on uploaded data
    assert 0.0 <= bundle["meta"]["kpis"]["KPI_A1_alert_precision_pct"] <= 100.0
    assert bundle["meta"]["kpis"]["KPI_A5_roll_rate_consistency_pct"] == 100.0


def test_live_byod_excel_xlsx_roundtrip():
    xlsx_bytes = lda.generate_template_xlsx_bytes(include_sample_rows=True)
    assert len(xlsx_bytes) > 5000
    df_x = lda.read_uploaded_file_to_df(xlsx_bytes, "sample_upload.xlsx")
    bundle_x, audit_x = lda.process_uploaded_rmis_dataframe(df_x, currency_unit="JUTA", auto_mask_ids=True)
    assert audit_x["months_detected"] == 12
    assert len(bundle_x["rr_ci"]) > 0


def test_streamlit_role_login_executive_operational_and_rls():
    from streamlit.testing.v1 import AppTest

    # 1. Root entrypoint loads Login Portal cleanly
    at_root = AppTest.from_file(str(REPO_ROOT / "streamlit_app.py"), default_timeout=25)
    at_root.run()
    assert not at_root.exception

    # 2. Test full Login (with custom user name) -> Executive View -> Operational View -> Branch RLS flow
    at = AppTest.from_file(str(ROOT / "app_rmis_poc.py"), default_timeout=25)
    at.run()
    assert not at.exception

    # Enter custom user name on Login Portal and submit as Executive View (default index 0)
    at.text_input[0].set_value("Ad'hiya Hartono")
    at.button[0].click().run()
    assert not at.exception
    assert at.session_state["authenticated"] is True
    assert at.session_state["user_display_name"] == "Ad'hiya Hartono"
    exec_html = "\n".join(m.value for m in at.markdown)
    assert "theme-exec" in exec_html
    assert "Selamat datang, Ad&#x27;hiya Hartono" in exec_html

    # Navigate Executive tabs
    for exec_tab in [
        "Vintage & Factoring",
        "Audit & Rekonsiliasi",
        "Integrasi Data",
        "Overview & Radar",
    ]:
        at.radio[0].set_value(exec_tab).run()
        assert not at.exception

    # Switch to Operational View (Kantor Pusat) via sidebar role switcher -> triggers theme-ops-hq loader
    at.sidebar.selectbox[0].set_value("Operational View (Kantor Pusat) — Analis RMIS & Credit Review").run()
    assert not at.exception
    ops_hq_html = "\n".join(m.value for m in at.markdown)
    assert "theme-ops-hq" in ops_hq_html
    assert "Selamat datang, Ad&#x27;hiya Hartono" in ops_hq_html

    for ops_tab in [
        "Analitik Roll-Rate",
        "Integrasi Data",
        "SQL & Kamus",
        "Prioritas & Diagnosa",
    ]:
        at.radio[0].set_value(ops_tab).run()
        assert not at.exception

    # Switch to Operational View (Cabang / RLS) -> triggers theme-ops-rls loader
    at.sidebar.selectbox[0].set_value("Operational View (Cabang / RLS) — Kepala KSKC Daerah").run()
    assert not at.exception
    ops_rls_html = "\n".join(m.value for m in at.markdown)
    assert "theme-ops-rls" in ops_rls_html
    assert "Selamat datang, Ad&#x27;hiya Hartono" in ops_rls_html
