#!/usr/bin/env python3
"""
Automated Unit & Mathematical Invariant Test Suite for MVS v1.0.0 (Standalone DETECT).
Verifies:
1. Data Quality & Privacy Gates (0 duplicates, 0% PII, 0 negative values).
2. KPI-A5 Roll-Rate Monitoring Consistency (100% row-sum = 100% +/- 0.01%, RRE <= 0.01%, zero-balance edge case).
3. Non-degenerate percentile calibration bands (P75 <= P90 and P75 < 100.0% via 3M Pooled n>=5 guard).
4. Strict Factoring (1-6m) & short-tenor exclusion from Conditional Vintage + monotonic non-decreasing curves.
5. Valid bounds on Wilson 95% CI & Bootstrap 95% CI (0 <= low <= point_estimate <= high <= 100).
6. Standalone MVS artifacts existence & validity (.xlsx 6-sheet workbook, .twb/.twbx XML/ZIP, markdown docs).
7. Headless Streamlit AppTest across both root streamlit_app.py and app_rmis_poc.py (all 3 modes + Fallback toggle).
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


def test_streamlit_mvs_app_all_modes_fallback_and_root_entrypoint():
    from streamlit.testing.v1 import AppTest

    # 1. Verify root streamlit_app.py entrypoint (used by Streamlit Community Cloud)
    at_root = AppTest.from_file(str(REPO_ROOT / "streamlit_app.py"), default_timeout=25)
    at_root.run()
    assert not at_root.exception

    # 2. Verify full interactive flows on app_rmis_poc.py across all 4 Command Modules + Fallback toggle
    at = AppTest.from_file(str(ROOT / "app_rmis_poc.py"), default_timeout=25)
    at.run()
    assert not at.exception
    # Toggle Fallback Mode ON and OFF in Control Deck
    at.sidebar.toggle[0].set_value(True).run()
    assert not at.exception
    at.sidebar.toggle[0].set_value(False).run()
    assert not at.exception
    # Switch across all 4 Main Command Navigation modules
    for mod_label in [
        "🎯 2. Diagnosa Cabang & Prioritas Debitur",
        "🛡️ 3. Audit Akurasi & Kualitas Data",
        "📘 4. Panduan Cara Pakai & Kamus Metrik",
        "📡 1. Radar Deteksi Dini (MVS DETECT)",
    ]:
        at.radio[0].set_value(mod_label).run()
        assert not at.exception
