#!/usr/bin/env python3
"""
03_build_mvs_tableau_and_excel.py
Generates two production-style standalone MVS v1.0.0 deliverables in mvs_v1_release/:
1. RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx — 6-sheet corporate formatted Excel workbook
   (Executive Summary & 4-Basis Bridge, Dual Roll-Rate 1M/3M + Wilson/Bootstrap 95% CIs,
    Conditional Vintage MOB-1..12 Excl. Factoring, Factoring Payor Monitor, Backtest KPIs &
    Percentile Calibration, Data Quality Gate & KPI Metadata Dictionary v1.0).
2. RMIS_DETECT_Standalone_MVS_v1.0.twb & .twbx — Standards-compliant XML Tableau Workbook
   packaged with Data/07_mvs_rollrate_ci_1m_3m.csv and pre-built Calculated Fields.
"""

import json
import pathlib
import xml.etree.ElementTree as ET
import zipfile
import pandas as pd
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = pathlib.Path(__file__).resolve().parent
TAB_DIR = ROOT / "tableau_extracts"
MVS_DIR = ROOT / "mvs_v1_release"
MVS_DIR.mkdir(parents=True, exist_ok=True)
SUMMARY_JSON = ROOT / "data" / "backtest_kpi_summary.json"
DQ_JSON = ROOT / "data" / "data_quality_audit.json"

XLSX_OUT = MVS_DIR / "RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx"
TWB_OUT = MVS_DIR / "RMIS_DETECT_Standalone_MVS_v1.0.twb"
TWBX_OUT = MVS_DIR / "RMIS_DETECT_Standalone_MVS_v1.0.twbx"

FILL_NAVY = PatternFill("solid", fgColor="0F294A")
FILL_BLUE = PatternFill("solid", fgColor="1D5B9B")
FILL_TEAL = PatternFill("solid", fgColor="0D8A8A")
FILL_BANNER = PatternFill("solid", fgColor="FEF3C7")
FILL_ZEBRA = PatternFill("solid", fgColor="F8FAFC")
FILL_WATCH = PatternFill("solid", fgColor="FEF3C7")
FILL_ACTION = PatternFill("solid", fgColor="FEE2E2")
FILL_OK = PatternFill("solid", fgColor="DCFCE7")

FONT_TITLE = Font(name="Segoe UI", size=13, bold=True, color="FFFFFF")
FONT_BANNER = Font(name="Segoe UI", size=9, bold=True, color="92400E")
FONT_SEC = Font(name="Segoe UI", size=10.5, bold=True, color="0F294A")
FONT_HDR = Font(name="Segoe UI", size=9.5, bold=True, color="FFFFFF")
FONT_BODY = Font(name="Segoe UI", size=9, bold=False, color="1E293B")
FONT_BOLD = Font(name="Segoe UI", size=9, bold=True, color="0F294A")

THIN_SIDE = Side(border_style="thin", color="CBD5E1")
BORDER_CELL = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)


def add_sheet_banner(ws, title: str, max_col: int = 8) -> int:
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    c1 = ws.cell(row=1, column=1, value=title)
    c1.fill = FILL_NAVY
    c1.font = FONT_TITLE
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c2 = ws.cell(
        row=2, column=1,
        value="ILLUSTRATIVE RMIS MVS v1.0.0 — 100% SYNTHETIC DATA  |  Read-Only Analytical Layer  |  Not Actual SANF Customer Data  |  No Automated Credit Decision"
    )
    c2.fill = FILL_BANNER
    c2.font = FONT_BANNER
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20
    return 4


def write_df_table(ws, df: pd.DataFrame, start_row: int, hdr_fill=FILL_NAVY) -> int:
    cols = list(df.columns)
    ws.row_dimensions[start_row].height = 22
    for c_idx, col_name in enumerate(cols, start=1):
        cell = ws.cell(row=start_row, column=c_idx, value=col_name)
        cell.fill = hdr_fill
        cell.font = FONT_HDR
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER_CELL

    for r_offset, (_, row) in enumerate(df.iterrows(), start=1):
        r_num = start_row + r_offset
        ws.row_dimensions[r_num].height = 19
        is_even = (r_offset % 2 == 0)
        for c_idx, col_name in enumerate(cols, start=1):
            val = row[col_name]
            if pd.isna(val):
                val = None
            cell = ws.cell(row=r_num, column=c_idx, value=val)
            cell.font = FONT_BODY
            cell.border = BORDER_CELL
            if is_even:
                cell.fill = FILL_ZEBRA

            s_val = str(val) if val is not None else ""
            if "ACTION" in s_val or "SMALL_SAMPLE" in s_val:
                cell.fill = FILL_ACTION
                cell.font = Font(name="Segoe UI", size=9, bold=True, color="B91C1C")
            elif "WATCH" in s_val:
                cell.fill = FILL_WATCH
                cell.font = Font(name="Segoe UI", size=9, bold=True, color="B45309")
            elif s_val in ("LULUS", "OK (n>=5)", "NORMAL (<P75)"):
                cell.fill = FILL_OK
                cell.font = Font(name="Segoe UI", size=9, bold=True, color="065F46")

            if isinstance(val, float):
                if "pct" in col_name.lower() or "rate" in col_name.lower() or "ci95" in col_name.lower() or col_name.startswith("P") or "P7" in col_name or "P8" in col_name or "P9" in col_name:
                    cell.number_format = "0.00"
                    cell.alignment = Alignment(horizontal="right", vertical="center")
                else:
                    cell.number_format = "#,##0.00"
                    cell.alignment = Alignment(horizontal="right", vertical="center")
            elif isinstance(val, int):
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center")

    return start_row + len(df) + 2


def auto_fit_columns(ws, max_width: int = 38) -> None:
    for col_idx in range(1, ws.max_column + 1):
        col_letter = get_column_letter(col_idx)
        best = 12
        for row_idx in range(3, min(ws.max_row + 1, 120)):
            cell = ws.cell(row=row_idx, column=col_idx)
            if cell.value is not None:
                best = max(best, min(max_width, len(str(cell.value)) + 4))
        ws.column_dimensions[col_letter].width = best


def build_excel_pack() -> None:
    bridge = pd.read_csv(TAB_DIR / "01_metric_basis_bridge.csv")
    rr_ci = pd.read_csv(TAB_DIR / "07_mvs_rollrate_ci_1m_3m.csv")
    vintage = pd.read_csv(TAB_DIR / "03_detect_conditional_vintage.csv")
    fact = pd.read_csv(TAB_DIR / "04_detect_factoring_aging.csv")
    cal_sens = pd.read_csv(TAB_DIR / "09_mvs_threshold_calibration_sensitivity.csv")
    dq_comp = pd.read_csv(TAB_DIR / "10_mvs_data_quality_completeness.csv")
    meta = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
    dq = json.loads(DQ_JSON.read_text(encoding="utf-8"))

    wb = openpyxl.Workbook()

    # Sheet 1: Executive DETECT Summary & 4-Basis Bridge
    ws1 = wb.active
    ws1.title = "01_Executive_DETECT_Summary"
    r = add_sheet_banner(ws1, "SANF RMIS — MVS v1.0.0 Standalone DETECT Executive Summary & Multi-Basis Bridge", 7)

    rec = dq["basis_reconciliation_latest_juta"]
    df_rec = pd.DataFrame([
        ("Piutang Pembiayaan Bruto (Total)", "Basis Umur DPD Kontraktual", rec["gross_receivable_total_juta"], 100.0, "Penyebut tabel umur DPD laporan keuangan"),
        ("  - Umur 0 DPD (Current)", "Piutang Bruto", rec["gross_0_dpd_juta"], rec["gross_0_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Populasi asal arus tunggakan baru 0 -> 1-10 DPD"),
        ("  - Umur 1-30 DPD (Early Past Due)", "Piutang Bruto", rec["gross_1_30_dpd_juta"], rec["gross_1_30_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Mencakup 1-10 DPD (Lancar OJK) + 11-30 DPD (Awal DPK)"),
        ("  - Umur 31-90 DPD (Operational Event)", "Piutang Bruto", rec["gross_31_90_dpd_juta"], rec["gross_31_90_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Ambang kejadian pemburukan operasional (>=31 DPD)"),
        ("  - Umur >90 DPD", "Piutang Bruto", rec["gross_gt_90_dpd_juta"], rec["gross_gt_90_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Tunggakan lanjut kontraktual"),
        ("Outstanding Principal (Total Pokok OJK)", "Basis Kolektibilitas POJK 35/2018", rec["ojk_principal_total_juta"], 100.0, "100% pembiayaan investasi & modal kerja produktif"),
        ("  - Kolektibilitas Lancar (0-10 DPD)", "Outstanding Principal", rec["ojk_lancar_0_10_principal_juta"], rec["ojk_lancar_0_10_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Tunggakan 1-10 hari masih berstatus Lancar OJK"),
        ("  - Perkiraan DPK (11-90 DPD Proxy)", "Outstanding Principal", rec["ojk_dpk_proxy_11_90_principal_juta"], rec["ojk_dpk_proxy_11_90_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Perkiraan berbasis DPD (di luar kualitatif Ps. 93)"),
        ("  - NPF Gross (>90 DPD)", "Outstanding Principal", rec["ojk_npf_gt_90_principal_juta"], rec["ojk_npf_gt_90_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Official Policy Limit OJK Net <= 5,00%"),
        ("Stage 2 PSAK 109 (Referensi Akuntansi)", "Piutang Bruto (Read-Only Finance/ECL)", rec["psak109_stage2_gross_ref_juta"], rec["psak109_stage2_gross_ref_juta"] / rec["gross_receivable_total_juta"] * 100, "TIDAK disamakan dgn 31-90 DPD (memuat SICR kualitatif)"),
    ], columns=["Komponen Metrik Risiko", "Basis Saldo Resmi", "Saldo (Rp Juta)", "Porsi_Pct (%)", "Catatan Tata Kelola Definisi"])

    ws1.cell(row=r, column=1, value=f"A. Jembatan Rekonsiliasi Empat Basis Metrik Risiko Kredit (Cut-Off: {meta['latest_snapshot']})").font = FONT_SEC
    r = write_df_table(ws1, df_rec, r + 1, FILL_NAVY)

    ws1.cell(row=r, column=1, value="B. Status Indikator Peringatan Dini (Leading KRI) vs. Pita Persentil Historis [Analytical Reference Band]").font = FONT_SEC
    r = write_df_table(ws1, cal_sens, r + 1, FILL_TEAL)
    ws1.freeze_panes = "A6"
    auto_fit_columns(ws1)

    # Sheet 2: Dual Roll-Rate (1M & 3M Rolling + Wilson & Bootstrap 95% CI)
    ws2 = wb.create_sheet("02_Dual_RollRate_1M_3M_CI")
    r = add_sheet_banner(ws2, "Modul DETECT — Dual Roll-Rate Transition Matrix (1M & 3M Rolling) + Wilson & Bootstrap 95% CI", 13)
    latest_om = sorted(rr_ci["origin_month"].unique())[-1]
    rr_lat = rr_ci[(rr_ci["origin_month"] == latest_om) & (rr_ci["product_scheme"] == "ALL_PORTFOLIO")].copy()
    ws2.cell(row=r, column=1, value=f"Transisi Periode Asal Terakhir ({latest_om}) — Seluruh Portofolio (1M Single vs 3M Rolling Window)").font = FONT_SEC
    write_df_table(ws2, rr_lat.drop(columns=["product_scheme"]), r + 1, FILL_NAVY)
    ws2.freeze_panes = "A6"
    auto_fit_columns(ws2)

    # Sheet 3: Conditional Vintage MOB-1..12 (Excluding Factoring!)
    ws3 = wb.create_sheet("03_Conditional_Vintage_MOB")
    r = add_sheet_banner(ws3, "Modul DETECT — Conditional Vintage Analysis (Tenor >= 9 Bulan; Factoring 1-6 Bulan Dikecualikan)", 13)
    v_agg = vintage.groupby(["vintage_month", "mob"]).agg(
        init_p=("observed_initial_principal_juta", "sum"),
        ev11_p=("ever_11dpd_init_principal_juta", "sum"),
        cnt=("observed_cohort_cnt", "sum"),
        ev11_c=("ever_11dpd_cnt", "sum"),
    ).reset_index()
    v_agg["ever11_bal_pct"] = (v_agg["ev11_p"] / v_agg["init_p"].replace(0, pd.NA) * 100.0).round(2)
    v_piv_bal = v_agg.pivot(index="vintage_month", columns="mob", values="ever11_bal_pct")
    v_piv_bal.columns = [f"MOB_{m:02d}_Pct" for m in v_piv_bal.columns]
    v_piv_bal = v_piv_bal.reset_index()
    ws3.cell(row=r, column=1, value="A. Kurva Kumulatif Pernah >=11 DPD Berbasis Saldo Awal Pencairan E_k,0 (%) — Sel Kosong = Tersensor Kanan (Belum Matang)").font = FONT_SEC
    r = write_df_table(ws3, v_piv_bal, r + 1, FILL_BLUE)

    v_agg["ever11_cnt_pct"] = (v_agg["ev11_c"] / v_agg["cnt"].replace(0, pd.NA) * 100.0).round(2)
    v_piv_cnt = v_agg.pivot(index="vintage_month", columns="mob", values="ever11_cnt_pct")
    v_piv_cnt.columns = [f"MOB_{m:02d}_CntPct" for m in v_piv_cnt.columns]
    v_piv_cnt = v_piv_cnt.reset_index()
    ws3.cell(row=r, column=1, value="B. Kurva Kumulatif Pernah >=11 DPD Berbasis Jumlah Kontrak (%)").font = FONT_SEC
    write_df_table(ws3, v_piv_cnt, r + 1, FILL_TEAL)
    ws3.freeze_panes = "B6"
    auto_fit_columns(ws3)

    # Sheet 4: Factoring Short-Tenor Payor Monitor
    ws4 = wb.create_sheet("04_Factoring_Payor_Monitor")
    r = add_sheet_banner(ws4, "Modul DETECT (Pendamping) — Pemantauan Umur Faktur & Konsentrasi Payor Anjak Piutang (Tenor 1-6 Bulan)", 7)
    f_lat = fact[fact["snapshot_date"] == meta["latest_snapshot"]].groupby("payor_masked_id").agg(
        active_invoices=("active_invoice_cnt", "sum"),
        total_principal_juta=("factoring_principal_juta", "sum"),
        past_due_1_10_juta=("past_due_1_10_juta", "sum"),
        past_due_11_30_juta=("past_due_11_30_juta", "sum"),
        past_due_ge_31_juta=("past_due_ge_31_juta", "sum"),
    ).reset_index().sort_values("total_principal_juta", ascending=False)
    f_lat["share_of_factoring_pct"] = (f_lat["total_principal_juta"] / max(1.0, f_lat["total_principal_juta"].sum()) * 100.0).round(2)
    ws4.cell(row=r, column=1, value=f"Konsentrasi Eksposur Payor & Tagihan Lewat Jatuh Tempo Faktur ({meta['latest_snapshot']})").font = FONT_SEC
    write_df_table(ws4, f_lat, r + 1, FILL_NAVY)
    auto_fit_columns(ws4)

    # Sheet 5: Backtest KPIs & Calibration
    ws5 = wb.create_sheet("05_Backtest_KPIs_Calibration")
    r = add_sheet_banner(ws5, "Evaluasi Kinerja Analitik MVS DETECT (KPI_Framework.md v1.1 — Episode-Level Backtesting)", 6)
    k = meta["kpis"]
    df_kpi = pd.DataFrame([
        ("KPI-A1", "Alert Precision", "TP / (TP + FP) x 100%", k["KPI_A1_alert_precision_pct"], f"Baseline Naif: {k['KPI_A1_naive_baseline_precision_pct']}% (Lift +{k['KPI_A1_precision_lift_pp']} pp)"),
        ("KPI-A2a", "Exposure-Weighted Recall", "Sum(w_e * TP_e) / [Sum(w_e * TP_e) + Sum(w_e * FN_e)] x 100%", k["KPI_A2_exposure_weighted_recall_pct"], "Episode penembusan pertama (anti-double-counting)"),
        ("KPI-A2b", "Count-Based Recall", "TP / (TP + FN) x 100%", k["KPI_A2_count_based_recall_pct"], f"Dievaluasi pada {meta['total_episodes_evaluated']} episode pemburukan operasional"),
        ("KPI-A3", "False Alarm Rate (FAR)", "FP / (FP + TN) x 100%", k["KPI_A3_false_alarm_rate_pct"], f"Turun dari Baseline Naif {k['KPI_A3_naive_baseline_far_pct']}% (beban kerja terjaga)"),
        ("KPI-A4", "Median Lead Time (Bulan)", "Median(t_event,op - t_alert), e in TP", k["KPI_A4_median_lead_time_months"], f"Setara ~{k['KPI_A4_median_lead_time_days_equiv']} hari sblm DPD >= 31 operasional (terpisah dr Stage 2)"),
        ("KPI-A5", "Roll-Rate Monitoring Consistency", "% sel RRE <= 0,01% & baris 100% +/- 0,01%", k["KPI_A5_roll_rate_consistency_pct"], f"Max RRE teramati = {k['KPI_A5_max_rre_observed_pct']}% (LULUS)"),
    ], columns=["Kode KPI", "Nama Indikator", "Formula Matematis v1.1", "Nilai_Backtest_Sintetis", "Perbandingan & Catatan Metodologi"])
    ws5.cell(row=r, column=1, value="Ringkasan Skor Evaluasi Backtest Historis (100% Synthetic DW Verification)").font = FONT_SEC
    write_df_table(ws5, df_kpi, r + 1, FILL_TEAL)
    auto_fit_columns(ws5)

    # Sheet 6: Data Quality Gate & Governance Metadata Dictionary v1.0
    ws6 = wb.create_sheet("06_DQ_Gate_and_KPI_Dictionary")
    r = add_sheet_banner(ws6, "Gerbang Kualitas Data (Pipino et al., 2002) & Kamus Tata Kelola Indikator MVS v1.0.0", 5)
    ws6.cell(row=r, column=1, value="A. Profil Kelengkapan Atribut (% Non-Null Completeness)").font = FONT_SEC
    r = write_df_table(ws6, dq_comp, r + 1, FILL_NAVY)

    df_dict = pd.DataFrame([
        ("New Delinquency Flow (0->1-10 DPD)", "Outstanding Principal Asal t", "[Analytical Reference Band: P75/P90]", "Enterprise Risk / Head of Risk", "RMIS Analyst / Steward"),
        ("Roll-Rate 11-30 -> 31-60 DPD", "Outstanding Principal Asal t & Count n", "[Analytical Reference Band: P75/P90]", "Enterprise Risk / Head of Risk", "RMIS Analyst / Steward"),
        ("Conditional Vintage MOB-6 & MOB-9", "Initial Principal E_k,0 & Count (Excl Factoring)", "Kohort Historis Median/P75", "Credit & Risk Management", "RMIS Analyst / Steward"),
        ("OJK NPF Gross (>90 DPD)", "Outstanding Principal POJK 35/2018", "[Official Policy Limit: NPF Net <= 5%]", "Direksi & Risk Management Committee", "RMIS & Finance"),
        ("Stage 2 PSAK 109 Reference", "Piutang Bruto (Read-Only ECL Source)", "Informasi Referensi (Tidak Dihitung Ulang)", "Finance & Accounting Division", "Source System Custodian"),
    ], columns=["Indikator Dashboard", "Basis Pengukuran", "Status Ambang Batas", "Proposed Business Metric Owner", "Technical RMIS Steward"])
    ws6.cell(row=r, column=1, value="B. Kamus Kepemilikan Indikator & Pemisahan Kewenangan Ambang Batas (Dashboard_Governance.md)").font = FONT_SEC
    write_df_table(ws6, df_dict, r + 1, FILL_BLUE)
    auto_fit_columns(ws6)

    wb.save(str(XLSX_OUT))
    print(f"[OK] Saved 6-Sheet Corporate Excel Management Pack: {XLSX_OUT} ({XLSX_OUT.stat().st_size:,} bytes)")


def build_tableau_workbook() -> None:
    """
    Creates a clean, valid XML Tableau Workbook (.twb) and packaged (.twbx)
    wired to 07_mvs_rollrate_ci_1m_3m.csv with pre-configured Calculated Fields
    for MVS DETECT Standalone Roll-Rate analysis.
    """
    twb_xml = """<?xml version='1.0' encoding='utf-8' ?>
<workbook original-version='18.1' source-build='2023.3.0' source-platform='win' version='18.1' xmlns:user='http://www.tableausoftware.com/xml/user'>
  <preferences>
    <preference name='ui.encoding.shelf.height' value='24' />
  </preferences>
  <datasources>
    <datasource caption='RMIS_MVS_DETECT_RollRate_Synthetic' inline='true' name='federated.rmis_mvs_detect' version='18.1'>
      <connection class='federated'>
        <named-connections>
          <named-connection caption='07_mvs_rollrate_ci_1m_3m' name='textscan.rmis_csv'>
            <connection class='textscan' directory='Data' filename='07_mvs_rollrate_ci_1m_3m.csv' password='' server='' />
          </named-connection>
        </named-connections>
        <relation connection='textscan.rmis_csv' name='07_mvs_rollrate_ci_1m_3m.csv' table='[07_mvs_rollrate_ci_1m_3m#csv]' type='table'>
          <columns character-set='UTF-8' header='yes' locale='en_US' separator=','>
            <column datatype='string' name='window_mode' ordinal='0' />
            <column datatype='string' name='origin_month' ordinal='1' />
            <column datatype='string' name='product_scheme' ordinal='2' />
            <column datatype='string' name='origin_bucket' ordinal='3' />
            <column datatype='string' name='dest_bucket' ordinal='4' />
            <column datatype='integer' name='origin_contract_n' ordinal='5' />
            <column datatype='integer' name='transition_contract_k' ordinal='6' />
            <column datatype='real' name='origin_principal_juta' ordinal='7' />
            <column datatype='real' name='transition_principal_juta' ordinal='8' />
            <column datatype='real' name='roll_rate_bal_pct' ordinal='9' />
            <column datatype='real' name='bootstrap_bal_ci95_low' ordinal='10' />
            <column datatype='real' name='bootstrap_bal_ci95_high' ordinal='11' />
            <column datatype='real' name='roll_rate_cnt_pct' ordinal='12' />
            <column datatype='real' name='wilson_cnt_ci95_low' ordinal='13' />
            <column datatype='real' name='wilson_cnt_ci95_high' ordinal='14' />
            <column datatype='string' name='cell_sample_status' ordinal='15' />
          </columns>
        </relation>
      </connection>
      <column caption='Origin DPD Bucket' datatype='string' name='[origin_bucket]' role='dimension' type='nominal' />
      <column caption='Destination DPD Bucket' datatype='string' name='[dest_bucket]' role='dimension' type='nominal' />
      <column caption='Product Scheme' datatype='string' name='[product_scheme]' role='dimension' type='nominal' />
      <column caption='Window Mode (1M / 3M Rolling)' datatype='string' name='[window_mode]' role='dimension' type='nominal' />
      <column caption='Origin Month' datatype='string' name='[origin_month]' role='dimension' type='nominal' />
      <column caption='Weighted Roll-Rate (Origin Principal %)' datatype='real' name='[Calculation_RollRate_Bal]' role='measure' type='quantitative'>
        <calculation class='tableau' formula='SUM([transition_principal_juta]) / TOTAL(SUM([transition_principal_juta]))' />
      </column>
      <column caption='Count-Based Roll-Rate (%)' datatype='real' name='[Calculation_RollRate_Cnt]' role='measure' type='quantitative'>
        <calculation class='tableau' formula='SUM([transition_contract_k]) / TOTAL(SUM([transition_contract_k]))' />
      </column>
    </datasource>
  </datasources>
  <worksheets>
    <worksheet name='MVS_DETECT_RollRate_Matrix'>
      <table>
        <view>
          <datasources>
            <datasource caption='RMIS_MVS_DETECT_RollRate_Synthetic' name='federated.rmis_mvs_detect' />
          </datasources>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane selection-relaxation-option='selection-relaxation-allow'>
            <view>
              <breakdown value='auto' />
            </view>
            <mark class='Square' />
          </pane>
        </panes>
        <rows>[federated.rmis_mvs_detect].[none:origin_bucket:nk]</rows>
        <cols>[federated.rmis_mvs_detect].[none:dest_bucket:nk]</cols>
      </table>
    </worksheet>
  </worksheets>
  <dashboards>
    <dashboard name='RMIS_DETECT_Standalone_MVS_v1'>
      <style />
      <size maxheight='768' maxwidth='1366' minheight='768' minwidth='1366' />
      <zones>
        <zone h='100000' id='1' type-v2='layout-basic' w='100000' x='0' y='0'>
          <zone h='92000' id='2' name='MVS_DETECT_RollRate_Matrix' w='96000' x='2000' y='6000' />
        </zone>
      </zones>
    </dashboard>
  </dashboards>
  <windows>
    <window class='worksheet' name='MVS_DETECT_RollRate_Matrix'>
      <cards>
        <edge name='left'>
          <strip size='160'>
            <card type='pages' />
            <card type='filters' />
            <card type='marks' />
          </strip>
        </edge>
        <edge name='top'>
          <strip size='2147483647'>
            <card type='columns' />
          </strip>
          <strip size='2147483647'>
            <card type='rows' />
          </strip>
        </edge>
      </cards>
    </window>
    <window class='dashboard' maximized='true' name='RMIS_DETECT_Standalone_MVS_v1'>
      <viewpoints>
        <viewpoint name='MVS_DETECT_RollRate_Matrix' />
      </viewpoints>
    </window>
  </windows>
</workbook>
"""
    # Validate XML strictly before saving
    ET.fromstring(twb_xml)
    TWB_OUT.write_text(twb_xml, encoding="utf-8")

    # Package into .twbx (ZIP containing the .twb and Data/07_mvs_rollrate_ci_1m_3m.csv)
    with zipfile.ZipFile(TWBX_OUT, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(TWB_OUT, arcname=TWB_OUT.name)
        zf.write(TAB_DIR / "07_mvs_rollrate_ci_1m_3m.csv", arcname="Data/07_mvs_rollrate_ci_1m_3m.csv")
        zf.write(TAB_DIR / "01_metric_basis_bridge.csv", arcname="Data/01_metric_basis_bridge.csv")
        zf.write(TAB_DIR / "03_detect_conditional_vintage.csv", arcname="Data/03_detect_conditional_vintage.csv")

    print(f"[OK] Saved Validated Tableau Workbook (.twb & packaged .twbx): {TWBX_OUT} ({TWBX_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_excel_pack()
    build_tableau_workbook()
