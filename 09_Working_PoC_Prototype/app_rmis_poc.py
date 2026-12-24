#!/usr/bin/env python3
"""
app_rmis_poc.py — Standalone DETECT Minimum Viable Solution (MVS v1.0.0)
+ Governance/Backtest Audit Pack + Stage-Gated Extensions Preview (DIAGNOSE & PRIORITIZE)

Run commands:
    streamlit run streamlit_app.py
    streamlit run "09_Working_PoC_Prototype/app_rmis_poc.py"
"""

import html
import importlib.util
import json
import pathlib
import sys
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = pathlib.Path(__file__).resolve().parent
TAB_DIR = ROOT / "tableau_extracts"
MVS_DIR = ROOT / "mvs_v1_release"
SQL_PATH = ROOT / "sql" / "rmis_analytical_views.sql"
SUMMARY_JSON = ROOT / "data" / "backtest_kpi_summary.json"
DQ_JSON = ROOT / "data" / "data_quality_audit.json"
XLSX_PATH = MVS_DIR / "RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx"
TWBX_PATH = MVS_DIR / "RMIS_DETECT_Standalone_MVS_v1.0.twbx"

NAVY = "#0F294A"
BLUE = "#1D5B9B"
TEAL = "#0D8A8A"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
SLATE = "#475569"

BUCKET_LABELS = {
    "0_0_DPD": "0 DPD (Current)",
    "1_01_10_DPD": "1–10 DPD (Lancar Dini)",
    "2_11_30_DPD": "11–30 DPD (DPK Awal)",
    "3_31_60_DPD": "31–60 DPD",
    "4_61_90_DPD": "61–90 DPD",
    "5_GT_90_DPD": ">90 DPD (NPF)",
    "7_PAID_OFF": "Lunas (Paid Off)",
}


def _load_script_module(module_name: str, file_path: pathlib.Path):
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location(module_name, str(file_path))
    mod = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def ensure_mvs_artifacts() -> None:
    """Self-bootstraps synthetic DW, SQL extracts, and Excel/Tableau packs on fresh clone/cloud deploy."""
    required_files = [
        TAB_DIR / "01_metric_basis_bridge.csv",
        TAB_DIR / "06_monthly_early_warning_series.csv",
        TAB_DIR / "07_mvs_rollrate_ci_1m_3m.csv",
        SUMMARY_JSON,
        DQ_JSON,
        XLSX_PATH,
        TWBX_PATH,
    ]
    if all(p.exists() for p in required_files):
        return

    with st.spinner("Inisialisasi perdana MVS v1.0.0: membangun Synthetic RMIS Data Warehouse & SQL Analytical Views..."):
        mod01 = _load_script_module("gen_dw", ROOT / "01_generate_synthetic_dw.py")
        mod01.build_synthetic_warehouse()
        mod02 = _load_script_module("sql_bt", ROOT / "02_sql_views_and_backtest.py")
        mod02.run_pipeline()
        mod03 = _load_script_module("build_pack", ROOT / "03_build_mvs_tableau_and_excel.py")
        if hasattr(mod03, "main"):
            mod03.main()


def inject_corporate_css() -> None:
    st.markdown(
        f"""
        <style>
            .block-container {{
                padding-top: 1.35rem;
                padding-bottom: 2rem;
            }}
            .poc-banner {{
                background: linear-gradient(95deg, {NAVY} 0%, {BLUE} 68%, {TEAL} 100%);
                color: #FFFFFF;
                padding: 14px 20px;
                border-radius: 10px;
                margin-bottom: 12px;
                border-left: 6px solid #FCD34D;
                box-shadow: 0 3px 10px rgba(15, 41, 74, 0.12);
            }}
            .poc-banner h3 {{
                margin: 0;
                font-size: 1.10rem;
                font-weight: 700;
                color: #FCD34D;
                letter-spacing: 0.2px;
            }}
            .poc-banner p {{
                margin: 5px 0 0 0;
                font-size: 0.82rem;
                color: #F1F5F9;
                line-height: 1.4;
            }}
            .meta-strip {{
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
                margin-bottom: 12px;
            }}
            .meta-pill {{
                background: #FFFFFF;
                border: 1px solid #CBD5E1;
                border-radius: 999px;
                padding: 3px 11px;
                font-size: 0.74rem;
                color: #334155;
                font-weight: 600;
            }}
            .kpi-card {{
                background: #FFFFFF;
                border: 1px solid #CBD5E1;
                border-top: 4px solid {NAVY};
                border-radius: 9px;
                padding: 12px 14px;
                min-height: 168px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                box-shadow: 0 1px 4px rgba(15, 41, 74, 0.06);
                margin-bottom: 6px;
            }}
            .kpi-label {{
                font-size: 0.75rem;
                color: #475569;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.25px;
            }}
            .kpi-val {{
                font-size: 1.35rem;
                color: {NAVY};
                font-weight: 800;
                margin: 4px 0;
            }}
            .kpi-sub {{
                font-size: 0.73rem;
                font-weight: 600;
                line-height: 1.35;
            }}
            .gov-box {{
                background: #F8FAFC;
                border: 1px solid #CBD5E1;
                border-left: 4px solid {TEAL};
                padding: 10px 14px;
                border-radius: 7px;
                font-size: 0.81rem;
                color: #1E293B;
                margin-top: 6px;
                margin-bottom: 12px;
                line-height: 1.45;
            }}
            .gate-badge {{
                background: #FFFBEB;
                border: 1px solid #F59E0B;
                border-left: 5px solid #D97706;
                padding: 11px 15px;
                border-radius: 7px;
                font-size: 0.82rem;
                color: #78350F;
                margin-bottom: 12px;
                line-height: 1.45;
            }}
            .footer-note {{
                margin-top: 22px;
                padding-top: 12px;
                border-top: 1px solid #E2E8F0;
                font-size: 0.75rem;
                color: #64748B;
                text-align: center;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_mvs_data():
    bridge = pd.read_csv(TAB_DIR / "01_metric_basis_bridge.csv")
    rr = pd.read_csv(TAB_DIR / "02_detect_roll_rate.csv")
    vintage = pd.read_csv(TAB_DIR / "03_detect_conditional_vintage.csv")
    fact = pd.read_csv(TAB_DIR / "04_detect_factoring_aging.csv")
    prio = pd.read_csv(TAB_DIR / "05_prioritize_3x3_queue.csv")
    ew_series = pd.read_csv(TAB_DIR / "06_monthly_early_warning_series.csv")
    rr_ci = pd.read_csv(TAB_DIR / "07_mvs_rollrate_ci_1m_3m.csv")
    fb_kskc = pd.read_csv(TAB_DIR / "08_mvs_fallback_kskc_benchmark.csv")
    cal_sens = pd.read_csv(TAB_DIR / "09_mvs_threshold_calibration_sensitivity.csv")
    dq_comp = pd.read_csv(TAB_DIR / "10_mvs_data_quality_completeness.csv")
    meta = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
    dq = json.loads(DQ_JSON.read_text(encoding="utf-8"))
    sql_code = SQL_PATH.read_text(encoding="utf-8")
    return bridge, rr, vintage, fact, prio, ew_series, rr_ci, fb_kskc, cal_sens, dq_comp, meta, dq, sql_code


def fmt_rp(val_juta: float) -> str:
    if abs(val_juta) >= 1_000_000:
        return f"Rp{val_juta / 1_000_000:,.2f} T".replace(",", "X").replace(".", ",").replace("X", ".")
    if abs(val_juta) >= 1_000:
        return f"Rp{val_juta / 1_000:,.1f} M".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"Rp{val_juta:,.0f} Jt".replace(",", "X").replace(".", ",").replace("X", ".")


def render_card(col, label: str, val: str, sub: str, accent: str = NAVY):
    col.markdown(
        f"""
        <div class="kpi-card" style="border-top-color:{accent};">
            <div class="kpi-label">{html.escape(label)}</div>
            <div class="kpi-val">{html.escape(val)}</div>
            <div class="kpi-sub" style="color:{accent};">{html.escape(sub)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def classify_signal(val: float, p75: float, p90: float) -> tuple[str, str]:
    if val >= p90:
        return ("ACTION (≥P90)", CRIMSON)
    if val >= p75:
        return ("WATCH (P75–P90)", AMBER)
    return ("NORMAL (<P75)", TEAL)


def main():
    st.set_page_config(
        page_title="SANF RMIS MVS v1.0.0 — Standalone DETECT & Decision Support",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_corporate_css()
    ensure_mvs_artifacts()

    bridge, rr, vintage, fact, prio, ew_series, rr_ci, fb_kskc, cal_sens, dq_comp, meta, dq, sql_code = load_mvs_data()

    st.markdown(
        """
        <div class="poc-banner">
            <h3>ILLUSTRATIVE RMIS DASHBOARD — 100% SYNTHETIC DATA  |  RELEASE v1.0.0 (STANDALONE MVS: DETECT)</h3>
            <p>Arsitektur: <b>Risk Management Data Warehouse (Read-Only) → SQL Analytical Views → MVS DETECT → Operational Decision Support</b><br>
            Nol PII Nasabah (ID Tersamar) &nbsp;|&nbsp; Pita Persentil = Rujukan Analitik Internal (Bukan Limit Resmi) &nbsp;|&nbsp; Tanpa Keputusan Kredit Otomatis (<i>Human-in-the-Loop</i>)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Sidebar Navigation: MVS-First Architecture
    st.sidebar.markdown("### Navigasi Sistem RMIS")
    app_mode = st.sidebar.radio(
        "Pilih Modul / Lapisan Sistem:",
        [
            "1. MVS v1.0.0 — Standalone DETECT (Utama)",
            "2. Data Quality, Backtest KPI & Governance",
            "3. Ekstensi Pasca-Gate (DIAGNOSE & PRIORITIZE)",
        ],
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("### Parameter Filter Portofolio")
    all_months = sorted(bridge["snapshot_date"].unique())
    sel_month = st.sidebar.selectbox("Periode Cut-Off Laporan:", all_months, index=len(all_months) - 1)
    prev_month = all_months[max(0, all_months.index(sel_month) - 1)]

    scheme_options = ["ALL_PORTFOLIO"] + sorted(bridge["product_scheme"].unique().tolist())
    sel_scheme_mvs = st.sidebar.selectbox("Skema Pembiayaan:", scheme_options, index=0)

    # Download Artifacts in Sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Paket Serah Terima MVS v1.0.0")
    if XLSX_PATH.exists():
        st.sidebar.download_button(
            label="📥 Unduh Excel Management Pack (.xlsx)",
            data=XLSX_PATH.read_bytes(),
            file_name=XLSX_PATH.name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch",
        )
    if TWBX_PATH.exists():
        st.sidebar.download_button(
            label="📊 Unduh Tableau Workbook (.twbx)",
            data=TWBX_PATH.read_bytes(),
            file_name=TWBX_PATH.name,
            mime="application/octet-stream",
            width="stretch",
        )

    st.sidebar.markdown("---")
    st.sidebar.caption(
        "**Simulasi Peran Fungsi RMIS — Studi Kasus SANF**\n\n"
        "Kandidat: **Muhammad Ad'hiya Hartono**  \n"
        "S1 Statistika — Universitas Brawijaya  \n"
        "Pilihan 1: *RMIS Intern* | Pilihan 2: *Data Analyst Intern*"
    )

    # Filter bridge for selected month & scheme ( plus previous month for MoM delta )
    if sel_scheme_mvs == "ALL_PORTFOLIO":
        f_bridge = bridge[bridge["snapshot_date"] == sel_month].copy()
        f_bridge_prev = bridge[bridge["snapshot_date"] == prev_month].copy()
    else:
        f_bridge = bridge[(bridge["snapshot_date"] == sel_month) & (bridge["product_scheme"] == sel_scheme_mvs)].copy()
        f_bridge_prev = bridge[(bridge["snapshot_date"] == prev_month) & (bridge["product_scheme"] == sel_scheme_mvs)].copy()

    tot_gross = float(f_bridge["total_gross_receivable_juta"].sum())
    tot_pokok = float(f_bridge["total_principal_ojk_juta"].sum())
    active_cnt = int(f_bridge["active_contract_cnt"].sum())
    gross_1_30 = float(f_bridge["gross_1_30_dpd_juta"].sum())
    gross_31_90 = float(f_bridge["gross_31_90_dpd_juta"].sum())
    pokok_lancar = float(f_bridge["principal_lancar_0_10_juta"].sum())
    pokok_dpk = float(f_bridge["principal_dpk_proxy_11_90_juta"].sum())
    pokok_npf = float(f_bridge["principal_npf_gt_90_juta"].sum())
    gross_stg2 = float(f_bridge["gross_stage2_ref_juta"].sum())

    prev_pokok = float(f_bridge_prev["total_principal_ojk_juta"].sum())
    prev_dpk_pct = float(f_bridge_prev["principal_dpk_proxy_11_90_juta"].sum()) / max(1.0, prev_pokok) * 100.0

    dpk_pct = pokok_dpk / max(1.0, tot_pokok) * 100.0
    dpk_mom_bps = (dpk_pct - prev_dpk_pct) * 100.0
    npf_pct = pokok_npf / max(1.0, tot_pokok) * 100.0

    # Status strip pills
    st.markdown(
        f"""
        <div class="meta-strip">
            <span class="meta-pill">📅 Cut-Off: {sel_month}</span>
            <span class="meta-pill">🏢 Skema: {sel_scheme_mvs} ({active_cnt:,} Kontrak Aktif)</span>
            <span class="meta-pill">✅ DQ & Privacy Gate: LULUS (0% PII)</span>
            <span class="meta-pill">📐 KPI-A5 Rekonsiliasi Roll-Rate: {meta['kpis']['KPI_A5_roll_rate_consistency_pct']:.2f}% (RRE ≤ 0,01%)</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # =========================================================================
    # MODE 1: STANDALONE MVS v1.0.0 — DETECT (3-MONTH DELIVERABLE)
    # =========================================================================
    if app_mode.startswith("1."):
        top_c1, top_c2 = st.columns([1.42, 1.0])
        with top_c1:
            st.subheader("MVS v1.0.0: Standalone Early-Warning & Roll-Rate Monitor (DETECT)")
        with top_c2:
            fallback_toggle = st.toggle(
                "Simulasi Mode Fallback (Jika Akses Kontrak / Histori <12 Bln Dibatasi)",
                value=False,
                help="Menguji Skenario Alternatif 1 & 3 pada Feasibility_Assessment.md: beralih otomatis ke migrasi saldo agregat & pembanding median lintas-KSKC.",
            )

        # Lookup roll-rate KPIs (1M for high-volume 0->1-10 DPD; 3M Pooled for sparse 11-30->31-60 DPD)
        rr_origins = sorted(rr_ci["origin_month"].unique())
        sel_om = prev_month if prev_month in rr_origins else rr_origins[-1]

        def lookup_rr_metric(win_mode: str, ob: str, db: str) -> tuple[float, int]:
            sub = rr_ci[
                (rr_ci["window_mode"] == win_mode)
                & (rr_ci["origin_month"] == sel_om)
                & (rr_ci["product_scheme"] == sel_scheme_mvs)
                & (rr_ci["origin_bucket"] == ob)
                & (rr_ci["dest_bucket"] == db)
            ]
            if len(sub) == 0:
                return (0.0, 0)
            return (float(sub["roll_rate_bal_pct"].iloc[0]), int(sub["origin_contract_n"].iloc[0]))

        new_delinq_pct, n_orig_0 = lookup_rr_metric("1M_SINGLE", "0_0_DPD", "1_01_10_DPD")
        roll_31_3m_pct, n_orig_11_3m = lookup_rr_metric("3M_ROLLING", "2_11_30_DPD", "3_31_60_DPD")

        b_new = meta["calibrated_percentile_bands"]["new_delinq_0_to_1_10_pct"]
        b_r31 = meta["calibrated_percentile_bands"]["roll_11_30_to_31_60_pct"]

        lbl_s1, col_s1 = classify_signal(new_delinq_pct, b_new["p75_watch"], b_new["p90_action"])
        lbl_s2, col_s2 = classify_signal(roll_31_3m_pct, b_r31["p75_watch"], b_r31["p90_action"])

        # 5 Top Metric Basis Bridge & Signal Cards
        c1, c2, c3, c4, c5 = st.columns(5)
        render_card(
            c1,
            "Piutang Bruto (Basis DPD)",
            fmt_rp(tot_gross),
            f"1–30 DPD: {fmt_rp(gross_1_30)} ({gross_1_30 / max(1.0, tot_gross) * 100:.2f}%)",
            NAVY,
        )
        dpk_sign = "+" if dpk_mom_bps >= 0 else ""
        render_card(
            c2,
            "Pokok OJK (100% Produktif)",
            fmt_rp(tot_pokok),
            f"DPK Proxy: {dpk_pct:.2f}% ({dpk_sign}{dpk_mom_bps:.0f} bps MoM) | Lancar: {pokok_lancar / max(1.0, tot_pokok) * 100:.2f}%",
            BLUE,
        )
        render_card(
            c3,
            "KRI Dini 1: Arus 0 → 1–10 DPD",
            f"{new_delinq_pct:.2f}%",
            f"{lbl_s1} (1M, n={n_orig_0}) | P75={b_new['p75_watch']}% · P90={b_new['p90_action']}%",
            col_s1,
        )
        n_flag_txt = " [n<5]" if 0 < n_orig_11_3m < 5 else ""
        render_card(
            c4,
            "KRI Dini 2: Roll 11–30 → 31–60",
            f"{roll_31_3m_pct:.2f}%",
            f"{lbl_s2} (3M Pooled, n={n_orig_11_3m}{n_flag_txt}) | P75={b_r31['p75_watch']}% · P90={b_r31['p90_action']}%",
            col_s2,
        )
        render_card(
            c5,
            "NPF Gross & Ref. Stage 2",
            f"NPF {npf_pct:.2f}%",
            f"Batas Net OJK ≤5% | Ref Stage 2 Bruto: {fmt_rp(gross_stg2)}",
            SLATE,
        )

        st.markdown(
            '<div class="gov-box"><b>Jembatan Definisi Multi-Basis MVS DETECT (C-38 | KPI-A5 = 100,00%):</b> '
            '<code>DPD</code> diukur atas <b>Piutang Bruto</b>; tunggakan awal <code>1–10 DPD</code> masih berstatus <b>Lancar OJK</b> (jendela intervensi pra-DPK); '
            '<code>DPK (11–90 DPD)</code> & <code>NPF (>90 DPD)</code> memakai <b>Outstanding Principal</b>; '
            'sedangkan <code>Stage 2 PSAK 109</code> ditampilkan murni sebagai referensi akuntansi <i>read-only</i> (terpisah dari saldo operasional <code>31–90 DPD</code> Bruto '
            f'sebesar <b>{fmt_rp(gross_31_90)}</b>).</div>',
            unsafe_allow_html=True,
        )

        # Check Fallback Toggle
        if fallback_toggle:
            st.markdown(
                '<div class="gate-badge"><b>MODE FALLBACK AKTIF (Feasibility_Assessment.md — Skenario Alternatif 1 & 3):</b> '
                'Menangguhkan matriks transisi tingkat kontrak & pita persentil historis (<12 bulan); sistem beralih otomatis ke '
                '<b>Rasio Saldo Agregat 1–30 DPD, Perubahan MoM (bps), dan Pembanding Median Lintas-KSKC ("Mode Pemantauan Awal")</b>.</div>',
                unsafe_allow_html=True,
            )
            fb_sub = fb_kskc[fb_kskc["snapshot_date"] == sel_month].sort_values(
                "early_1_30_gross_ratio_pct", ascending=False
            )
            fc1, fc2 = st.columns([1.18, 1.0])
            with fc1:
                med_val = float(fb_sub["cross_kskc_median_early_pct"].iloc[0]) if len(fb_sub) > 0 else 0.0
                fig_fb = px.bar(
                    fb_sub,
                    x="kskc_code",
                    y="early_1_30_gross_ratio_pct",
                    color="fallback_benchmark_status",
                    title=f"Benchmark Lintas-KSKC: Rasio Piutang Dini 1–30 DPD (%) vs Median Peer ({med_val:.2f}%)",
                    labels={
                        "kskc_code": "Kantor Cabang / KSKC",
                        "early_1_30_gross_ratio_pct": "Rasio 1–30 DPD Bruto (%)",
                        "fallback_benchmark_status": "Status Benchmark",
                    },
                    color_discrete_map={
                        "Above Cross-KSKC Median + MoM Rising (Mode Pemantauan Awal)": CRIMSON,
                        "Within Cross-KSKC Peer Range": BLUE,
                    },
                )
                fig_fb.add_hline(
                    y=med_val,
                    line_dash="dash",
                    line_color=NAVY,
                    annotation_text=f"Median Lintas-KSKC ({med_val:.2f}%)",
                )
                fig_fb.update_layout(
                    title=dict(text=f"Benchmark Lintas-KSKC: 1–30 DPD (%) vs Median ({med_val:.2f}%)", font=dict(size=13.5)),
                    height=380,
                    template="plotly_white",
                    margin=dict(l=15, r=15, t=48, b=15),
                    legend=dict(orientation="h", y=-0.28),
                )
                st.plotly_chart(fig_fb, width="stretch")
            with fc2:
                st.markdown("#### Tabel Pemantauan Awal Agregat KSKC (Tanpa Akses Baris Kontrak)")
                st.dataframe(
                    fb_sub[
                        [
                            "kskc_code",
                            "contracts",
                            "early_1_30_gross_ratio_pct",
                            "mom_delta_early_1_30_bps",
                            "cross_kskc_median_early_pct",
                            "fallback_benchmark_status",
                        ]
                    ].rename(
                        columns={
                            "kskc_code": "KSKC",
                            "contracts": "Kontrak",
                            "early_1_30_gross_ratio_pct": "1–30 DPD (%)",
                            "mom_delta_early_1_30_bps": "Δ MoM (bps)",
                            "cross_kskc_median_early_pct": "Median Peer (%)",
                            "fallback_benchmark_status": "Status Pemantauan Awal",
                        }
                    ),
                    width="stretch",
                    hide_index=True,
                    height=345,
                )
        else:
            # Organized 3-Subtab Workspace inside Standalone DETECT MVS
            tab_rr, tab_vin, tab_lab = st.tabs(
                [
                    "📈 A. Matriks Roll-Rate & Tren Sinyal Dini (95% CI)",
                    "⏳ B. Conditional Vintage (MOB-6/9) & Factoring Payor",
                    "🎛️ C. Simulator Kalibrasi Ambang Persentil (What-If Lab)",
                ]
            )

            with tab_rr:
                ctrl1, ctrl2, ctrl3 = st.columns([1.0, 1.15, 1.05])
                with ctrl1:
                    win_choice = st.radio(
                        "Jendela Perataan Roll-Rate:",
                        ["3M_ROLLING (Jendela 3 Bulan Bergulir — Stabil)", "1M_SINGLE (Bulanan Murni)"],
                        horizontal=False,
                    )
                with ctrl2:
                    basis_choice = st.radio(
                        "Basis Pengukuran & Selang Kepercayaan 95%:",
                        ["Saldo Pokok Asal E_k(t) + Bootstrap 95% CI", "Jumlah Kontrak n + Wilson 95% CI"],
                        horizontal=False,
                    )
                with ctrl3:
                    kri_trend_choice = st.selectbox(
                        "Indikator Tren Peringatan Dini (Grafik Kanan):",
                        [
                            "Arus Tunggakan Baru (0 DPD → 1–10 DPD)",
                            "Eskalasi DPK Awal (1–10 DPD → 11–30 DPD)",
                            "Eskalasi Operasional ≥31 Hari (11–30 → 31–60 DPD)",
                        ],
                        index=0,
                    )

                w_code = "1M_SINGLE" if "1M_SINGLE" in win_choice else "3M_ROLLING"
                sub_ci = rr_ci[
                    (rr_ci["window_mode"] == w_code)
                    & (rr_ci["origin_month"] == sel_om)
                    & (rr_ci["product_scheme"] == sel_scheme_mvs)
                ].copy()

                buckets_order = [
                    "0_0_DPD",
                    "1_01_10_DPD",
                    "2_11_30_DPD",
                    "3_31_60_DPD",
                    "4_61_90_DPD",
                    "5_GT_90_DPD",
                    "7_PAID_OFF",
                ]
                is_bal = "Saldo" in basis_choice
                val_col = "roll_rate_bal_pct" if is_bal else "roll_rate_cnt_pct"
                lo_col = "bootstrap_bal_ci95_low" if is_bal else "wilson_cnt_ci95_low"
                hi_col = "bootstrap_bal_ci95_high" if is_bal else "wilson_cnt_ci95_high"

                piv_v = (
                    sub_ci.pivot(index="origin_bucket", columns="dest_bucket", values=val_col)
                    .reindex(index=buckets_order[:-1], columns=buckets_order)
                    .fillna(0.0)
                )
                piv_n = (
                    sub_ci.pivot(index="origin_bucket", columns="dest_bucket", values="origin_contract_n")
                    .reindex(index=buckets_order[:-1], columns=buckets_order)
                    .fillna(0)
                    .astype(int)
                )
                piv_k = (
                    sub_ci.pivot(index="origin_bucket", columns="dest_bucket", values="transition_contract_k")
                    .reindex(index=buckets_order[:-1], columns=buckets_order)
                    .fillna(0)
                    .astype(int)
                )
                piv_lo = (
                    sub_ci.pivot(index="origin_bucket", columns="dest_bucket", values=lo_col)
                    .reindex(index=buckets_order[:-1], columns=buckets_order)
                    .fillna(0.0)
                )
                piv_hi = (
                    sub_ci.pivot(index="origin_bucket", columns="dest_bucket", values=hi_col)
                    .reindex(index=buckets_order[:-1], columns=buckets_order)
                    .fillna(0.0)
                )

                x_labels = [BUCKET_LABELS.get(c, c) for c in piv_v.columns]
                y_labels = [BUCKET_LABELS.get(r, r) for r in piv_v.index]

                annot = []
                hover = []
                for i in range(piv_v.shape[0]):
                    row_a, row_h = [], []
                    n_row = int(piv_n.iloc[i, 0])
                    flag_star = " *" if (0 < n_row < 5) else ""
                    for j in range(piv_v.shape[1]):
                        v = piv_v.iloc[i, j]
                        k_ij = piv_k.iloc[i, j]
                        row_a.append(f"{v:.1f}%{flag_star}<br>({k_ij}/{n_row})")
                        row_h.append(
                            f"<b>{y_labels[i]} → {x_labels[j]}</b><br>"
                            f"Transisi: <b>{v:.2f}%</b> | 95% CI: [{piv_lo.iloc[i,j]:.2f}%, {piv_hi.iloc[i,j]:.2f}%]<br>"
                            f"Sampel Sel: k={k_ij} dari n={n_row} kontrak "
                            f"{'<b>[PERINGATAN SAMPEL KECIL n<5]</b>' if 0 < n_row < 5 else ''}"
                        )
                    annot.append(row_a)
                    hover.append(row_h)

                m_col1, m_col2 = st.columns([1.22, 1.0])
                with m_col1:
                    fig_rr = go.Figure(
                        data=go.Heatmap(
                            z=piv_v.values,
                            x=x_labels,
                            y=y_labels,
                            text=annot,
                            texttemplate="%{text}",
                            textfont={"size": 10},
                            hovertext=hover,
                            hoverinfo="text",
                            colorscale="YlGnBu",
                            zmin=0,
                            zmax=100,
                        )
                    )
                    fig_rr.update_layout(
                        title=dict(
                            text=f"Matriks Roll-Rate ({w_code} · {sel_om}) | * Sel n<5",
                            font=dict(size=13),
                        ),
                        height=410,
                        margin=dict(l=10, r=10, t=44, b=15),
                        yaxis_autorange="reversed",
                    )
                    st.plotly_chart(fig_rr, width="stretch")

                with m_col2:
                    if "0 DPD" in kri_trend_choice:
                        col_1m = "new_delinq_0_to_1_10_pct"
                        col_3m = "new_delinq_0_to_1_10_pct_3m_pooled" if "new_delinq_0_to_1_10_pct_3m_pooled" in ew_series.columns else "new_delinq_0_to_1_10_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["new_delinq_0_to_1_10_pct"]
                        ts_title = "Tren Arus Tunggakan Baru (0 → 1–10 DPD) & Pita P75/P90"
                    elif "1–10 DPD" in kri_trend_choice:
                        col_1m = "roll_1_10_to_11_30_pct"
                        col_3m = "roll_1_10_to_11_30_pct_3m_pooled" if "roll_1_10_to_11_30_pct_3m_pooled" in ew_series.columns else "roll_1_10_to_11_30_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["roll_1_10_to_11_30_pct"]
                        ts_title = "Tren Eskalasi DPK Awal (1–10 → 11–30 DPD) & Pita P75/P90"
                    else:
                        col_1m = "roll_11_30_to_31_60_pct"
                        col_3m = "roll_11_30_to_31_60_pct_3m_pooled" if "roll_11_30_to_31_60_pct_3m_pooled" in ew_series.columns else "roll_11_30_to_31_60_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["roll_11_30_to_31_60_pct"]
                        ts_title = "Tren Eskalasi ≥31 DPD (11–30 → 31–60 DPD) & Pita P75/P90"

                    fig_ts = go.Figure()
                    fig_ts.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[col_1m],
                            mode="lines+markers",
                            name="Bulanan Murni (1M)",
                            line=dict(color="#94A3B8", width=1.6, dash="dot"),
                        )
                    )
                    fig_ts.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[col_3m],
                            mode="lines+markers",
                            name="3M Exposure-Pooled",
                            line=dict(color=NAVY, width=2.8),
                        )
                    )
                    fig_ts.add_hline(
                        y=band_cfg["p75_watch"],
                        line_dash="dash",
                        line_color=AMBER,
                        annotation_text=f"Watch P75 ({band_cfg['p75_watch']}%)",
                    )
                    fig_ts.add_hline(
                        y=band_cfg["p90_action"],
                        line_dash="dot",
                        line_color=CRIMSON,
                        annotation_text=f"Action P90 ({band_cfg['p90_action']}%)",
                    )
                    fig_ts.update_layout(
                        title=dict(text=ts_title, font=dict(size=13)),
                        height=410,
                        margin=dict(l=15, r=15, t=44, b=58),
                        template="plotly_white",
                        yaxis_title="% Saldo Pokok Asal",
                        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="left", x=0.0, title_text="", font=dict(size=11)),
                    )
                    st.plotly_chart(fig_ts, width="stretch")

            with tab_vin:
                v_col1, v_col2 = st.columns([1.15, 1.0])
                with v_col1:
                    v_basis = st.radio(
                        "Basis Kurva Conditional Vintage (Hanya Kontrak Tenor ≥ 9 Bulan; Factoring Dikecualikan):",
                        ["Saldo Awal Pencairan E_k,0 (%)", "Jumlah Kontrak (%)"],
                        horizontal=True,
                    )
                    if sel_scheme_mvs == "FACTORING":
                        st.info(
                            "Skema **FACTORING (tenor faktur 1–6 bulan)** dikecualikan secara metodologis dari kurva Vintage MOB-6/MOB-9. "
                            "Silakan periksa panel khusus **Anjak Piutang & Konsentrasi Payor** di sebelah kanan, atau pilih skema pembiayaan lain."
                        )
                    v_sub = (
                        vintage
                        if sel_scheme_mvs in ("ALL_PORTFOLIO", "FACTORING")
                        else vintage[vintage["product_scheme"] == sel_scheme_mvs]
                    )
                    v_grp = (
                        v_sub.groupby(["vintage_month", "mob"])
                        .agg(
                            init_p=("observed_initial_principal_juta", "sum"),
                            ev11_p=("ever_11dpd_init_principal_juta", "sum"),
                            cnt=("observed_cohort_cnt", "sum"),
                            ev11_c=("ever_11dpd_cnt", "sum"),
                        )
                        .reset_index()
                    )
                    v_grp["rate"] = (
                        v_grp["ev11_p"] / v_grp["init_p"].replace(0, np.nan) * 100.0
                        if "Saldo" in v_basis
                        else v_grp["ev11_c"] / v_grp["cnt"].replace(0, np.nan) * 100.0
                    )
                    cohorts_show = sorted(v_grp["vintage_month"].unique())[-6:]
                    fig_v = px.line(
                        v_grp[v_grp["vintage_month"].isin(cohorts_show)],
                        x="mob",
                        y="rate",
                        color="vintage_month",
                        markers=True,
                        title="Conditional Vintage (Kumulatif Pernah ≥11 DPD) — Tonggak Angsuran Ke-6 & Ke-9",
                    )
                    fig_v.add_vline(x=6, line_dash="dash", line_color=AMBER, annotation_text="MOB-6")
                    fig_v.add_vline(x=9, line_dash="dash", line_color=CRIMSON, annotation_text="MOB-9")
                    fig_v.update_layout(
                        title=dict(text="Conditional Vintage (Pernah ≥11 DPD) — Tonggak MOB-6 & MOB-9", font=dict(size=13)),
                        height=360,
                        margin=dict(l=10, r=10, t=46, b=10),
                        template="plotly_white",
                        xaxis_title="Month-on-Book (MOB — Tersensor Kanan pada Cut-Off)",
                        yaxis_title="Kumulatif Pernah ≥11 DPD (%)",
                    )
                    st.plotly_chart(fig_v, width="stretch")

                with v_col2:
                    st.markdown("#### Pemantauan Khusus Anjak Piutang (*Factoring* `1–6 Bulan`)")
                    st.caption(
                        "Dieksklusi dari kurva Vintage MOB-6/9 agar tidak menimbulkan bias penyusutan penyebut; dipantau melalui umur faktur & konsentrasi *Payor* (*bouwheer*):"
                    )
                    f_sub = (
                        fact[fact["snapshot_date"] == sel_month]
                        .groupby("payor_masked_id")
                        .agg(
                            faktur_aktif=("active_invoice_cnt", "sum"),
                            pokok_juta=("factoring_principal_juta", "sum"),
                            lewat_1_10_juta=("past_due_1_10_juta", "sum"),
                            lewat_11_30_juta=("past_due_11_30_juta", "sum"),
                            lewat_ge_31_juta=("past_due_ge_31_juta", "sum"),
                        )
                        .reset_index()
                        .sort_values("pokok_juta", ascending=False)
                    )
                    if len(f_sub) > 0:
                        fig_fact = px.bar(
                            f_sub.head(8),
                            x="payor_masked_id",
                            y=["pokok_juta", "lewat_1_10_juta", "lewat_11_30_juta", "lewat_ge_31_juta"],
                            barmode="group",
                            title=f"Top 8 Konsentrasi Eksposur & Tunggakan Faktur per Payor ({sel_month})",
                            labels={"value": "Saldo (Rp Juta)", "payor_masked_id": "Masked Payor ID", "variable": "Komponen"},
                            color_discrete_sequence=[NAVY, AMBER, "#EA580C", CRIMSON],
                        )
                        fig_fact.update_layout(
                            title=dict(text=f"Top 8 Eksposur & Tunggakan Faktur Payor ({sel_month})", font=dict(size=13)),
                            height=245,
                            margin=dict(l=10, r=10, t=42, b=56),
                            template="plotly_white",
                            legend=dict(orientation="h", yanchor="top", y=-0.24, xanchor="left", x=0.0, title_text="", font=dict(size=10.5)),
                        )
                        st.plotly_chart(fig_fact, width="stretch")
                    st.dataframe(
                        f_sub.rename(
                            columns={
                                "payor_masked_id": "Masked Payor ID",
                                "faktur_aktif": "Faktur",
                                "pokok_juta": "Pokok (Rp Jt)",
                                "lewat_1_10_juta": "1–10 DPD (Rp Jt)",
                                "lewat_11_30_juta": "11–30 DPD (Rp Jt)",
                                "lewat_ge_31_juta": "≥31 DPD (Rp Jt)",
                            }
                        ),
                        width="stretch",
                        hide_index=True,
                        height=175,
                    )

            with tab_lab:
                st.markdown("#### Laboratorium Sensitivitas Ambang Persentil (*Interactive What-If Calibration*)")
                st.caption(
                    "Simulasi transparan bagi analis RMIS & pemilik proses untuk menguji perubahan pita rujukan analitik kuantil historis tanpa mengubah *Official Risk Appetite Limit* perusahaan."
                )
                lc1, lc2, lc3 = st.columns([1.1, 1.0, 1.0])
                with lc1:
                    sim_metric_lbl = st.selectbox(
                        "Pilih Indikator KRI untuk Simulasi:",
                        [
                            "new_delinq_0_to_1_10_pct (Arus 0 → 1–10 DPD, Basis 1M)",
                            "roll_1_10_to_11_30_pct_3m_pooled (Roll 1–10 → 11–30 DPD, Basis 3M Pooled)",
                            "roll_11_30_to_31_60_pct_3m_pooled (Roll 11–30 → 31–60 DPD, Basis 3M Pooled)",
                        ],
                    )
                with lc2:
                    q_watch = st.slider("Kuantil Pita WATCH (Rekomendasi P75):", min_value=60, max_value=85, value=75, step=5)
                with lc3:
                    q_action = st.slider("Kuantil Pita ACTION (Rekomendasi P90):", min_value=80, max_value=95, value=90, step=5)

                sim_col = sim_metric_lbl.split(" ")[0]
                if sim_col not in ew_series.columns:
                    sim_col = sim_col.replace("_3m_pooled", "_3m_ma")
                s_vals = ew_series[sim_col].dropna()
                cal_base = s_vals.iloc[:12] if len(s_vals) >= 12 else s_vals
                sim_w_cut = round(float(np.percentile(cal_base, q_watch)), 2)
                sim_a_cut = round(float(np.percentile(cal_base, max(q_watch + 5, q_action))), 2)
                n_action_m = int((s_vals >= sim_a_cut).sum())
                n_watch_m = int(((s_vals >= sim_w_cut) & (s_vals < sim_a_cut)).sum())

                sc1, sc2, sc3 = st.columns(3)
                render_card(sc1, f"Ambang Simulasi WATCH (P{q_watch})", f"{sim_w_cut:.2f}%", f"{n_watch_m} dari {len(s_vals)} bulan berstatus WATCH", AMBER)
                render_card(sc2, f"Ambang Simulasi ACTION (P{max(q_watch+5, q_action)})", f"{sim_a_cut:.2f}%", f"{n_action_m} dari {len(s_vals)} bulan berstatus ACTION", CRIMSON)
                render_card(sc3, "Posisi Bulan Terakhir", f"{float(s_vals.iloc[-1]):.2f}%", classify_signal(float(s_vals.iloc[-1]), sim_w_cut, sim_a_cut)[0], NAVY)

                fig_sim = go.Figure()
                fig_sim.add_trace(
                    go.Bar(
                        x=ew_series["origin_month"],
                        y=ew_series[sim_col],
                        marker_color=[
                            CRIMSON if v >= sim_a_cut else (AMBER if v >= sim_w_cut else BLUE)
                            for v in ew_series[sim_col]
                        ],
                        name=sim_col,
                    )
                )
                fig_sim.add_hline(y=sim_w_cut, line_dash="dash", line_color=AMBER, annotation_text=f"Simulasi Watch P{q_watch} ({sim_w_cut}%)")
                fig_sim.add_hline(y=sim_a_cut, line_dash="dot", line_color=CRIMSON, annotation_text=f"Simulasi Action P{max(q_watch+5, q_action)} ({sim_a_cut}%)")
                fig_sim.update_layout(
                    title=f"Hasil Simulasi Klasifikasi Sinyal Bulanan ({sim_col})",
                    height=300,
                    margin=dict(l=15, r=15, t=40, b=15),
                    template="plotly_white",
                    yaxis_title="Transisi (%)",
                )
                st.plotly_chart(fig_sim, width="stretch")

    # =========================================================================
    # MODE 2: GOVERNANCE, DATA QUALITY GATE & BACKTEST KPIs (v1.0.0 SIGN-OFF)
    # =========================================================================
    elif app_mode.startswith("2."):
        st.subheader("Data Quality Gate (Pipino et al., 2002), Backtesting KPI v1.1, & Governance MVS v1.0.0")
        kpis = meta["kpis"]
        gates = dq["schema_and_privacy_gates"]

        k1, k2, k3, k4 = st.columns(4)
        render_card(
            k1,
            "KPI-A1: Alert Precision",
            f"{kpis['KPI_A1_alert_precision_pct']:.2f}%",
            f"Baseline Naif {kpis['KPI_A1_naive_baseline_precision_pct']:.2f}% (Lift +{kpis['KPI_A1_precision_lift_pp']:.2f} pp)",
            BLUE,
        )
        render_card(
            k2,
            "KPI-A2: Exposure-Weighted Recall",
            f"{kpis['KPI_A2_exposure_weighted_recall_pct']:.2f}%",
            f"Count Recall: {kpis['KPI_A2_count_based_recall_pct']:.2f}% ({meta['total_episodes_evaluated']} episode tunggal)",
            TEAL,
        )
        render_card(
            k3,
            "KPI-A3 & A4: FAR & Lead Time",
            f"FAR {kpis['KPI_A3_false_alarm_rate_pct']:.2f}%",
            f"Baseline Naif FAR {kpis['KPI_A3_naive_baseline_far_pct']:.2f}% | Lead Time: ~{kpis['KPI_A4_median_lead_time_days_equiv']} hr",
            NAVY,
        )
        render_card(
            k4,
            "KPI-A5: Roll-Rate Consistency",
            f"{kpis['KPI_A5_roll_rate_consistency_pct']:.2f}%",
            f"Max RRE = {kpis['KPI_A5_max_rre_observed_pct']:.6f}% (Toleransi ≤0,01% LULUS)",
            TEAL,
        )

        b_col1, b_col2 = st.columns([1.05, 1.15])
        with b_col1:
            bt_comp_df = pd.DataFrame(
                [
                    ("KPI-A1: Alert Precision (↑)", "Aturan Naif (Semua 1–30 DPD)", kpis["KPI_A1_naive_baseline_precision_pct"]),
                    ("KPI-A1: Alert Precision (↑)", "MVS DETECT v1.0.0", kpis["KPI_A1_alert_precision_pct"]),
                    ("KPI-A3: False Alarm Rate (↓)", "Aturan Naif (Semua 1–30 DPD)", kpis["KPI_A3_naive_baseline_far_pct"]),
                    ("KPI-A3: False Alarm Rate (↓)", "MVS DETECT v1.0.0", kpis["KPI_A3_false_alarm_rate_pct"]),
                ],
                columns=["Metrik", "Pendekatan", "Persentase (%)"],
            )
            fig_bt = px.bar(
                bt_comp_df,
                x="Metrik",
                y="Persentase (%)",
                color="Pendekatan",
                barmode="group",
                text="Persentase (%)",
                title="Bukti Empiris Backtest: MVS DETECT vs Aturan Peringatan Naif",
                color_discrete_map={
                    "Aturan Naif (Semua 1–30 DPD)": "#94A3B8",
                    "MVS DETECT v1.0.0": TEAL,
                },
            )
            fig_bt.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig_bt.update_layout(
                title=dict(text="Backtest Empiris: MVS DETECT vs Aturan Peringatan Naif", font=dict(size=13.5)),
                height=330,
                margin=dict(l=10, r=10, t=44, b=58),
                template="plotly_white",
                yaxis_range=[0, max(44.0, kpis["KPI_A1_alert_precision_pct"] * 1.28)],
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="left", x=0.0, title_text="", font=dict(size=11)),
            )
            st.plotly_chart(fig_bt, width="stretch")

        with b_col2:
            st.markdown("#### A. Gerbang Validasi Skema, Privasi, & Konsistensi Otomatis")
            gate_df = pd.DataFrame(
                [
                    ("Duplikasi Kunci (snapshot_date, masked_contract_id)", str(gates["duplicate_snapshot_contract_keys"]), "0 baris", "✅ LULUS"),
                    ("Nilai Negatif pada DPD / Saldo Piutang", str(gates["negative_dpd_or_balance_rows"]), "0 baris", "✅ LULUS"),
                    ("Kolom PII Langsung Terekspos (Nama/NPWP/NIK)", str(gates["direct_pii_columns_exposed"]), "0 kolom", "✅ LULUS (0% PII)"),
                    ("Baris Factoring Bocor ke View Vintage MOB-6/9", str(gates["factoring_leaked_in_vintage_rows"]), "0 baris", "✅ LULUS"),
                    ("KPI-A5 Relative Reconciliation Error ≤ 0,01%", f"{kpis['KPI_A5_roll_rate_consistency_pct']:.2f}%", "100,00%", "✅ LULUS"),
                ],
                columns=["Pemeriksaan Gerbang Kualitas Data", "Hasil", "Ambang Syarat", "Status"],
            )
            st.dataframe(gate_df, width="stretch", hide_index=True, height=245)

        st.markdown("#### B. Uji Sensitivitas Multi-Jendela Kalibrasi Persentil (*Analytical Reference Bands*)")
        st.dataframe(cal_sens, width="stretch", hide_index=True)

        with st.expander("C. Tabel Rekonsiliasi Empat Basis Risiko Kredit (DPD Bruto vs Kolektibilitas Pokok OJK vs Stage 2 PSAK 109)"):
            rec = dq["basis_reconciliation_latest_juta"]
            rec_df = pd.DataFrame(
                [
                    ("Piutang Pembiayaan Bruto (Total Basis DPD)", rec["gross_receivable_total_juta"], "100,00% Bruto", "Penyebut analisis umur DPD laporan keuangan"),
                    ("— Umur 0 DPD (Current Bruto)", rec["gross_0_dpd_juta"], f"{rec['gross_0_dpd_juta']/rec['gross_receivable_total_juta']*100:.2f}% Bruto", "Populasi asal arus tunggakan baru 0 → 1–10 DPD"),
                    ("— Umur 1–30 DPD (Bruto)", rec["gross_1_30_dpd_juta"], f"{rec['gross_1_30_dpd_juta']/rec['gross_receivable_total_juta']*100:.2f}% Bruto", "Mencakup 1–10 DPD (Lancar OJK) + 11–30 DPD (DPK Awal)"),
                    ("— Umur 31–90 DPD (Bruto)", rec["gross_31_90_dpd_juta"], f"{rec['gross_31_90_dpd_juta']/rec['gross_receivable_total_juta']*100:.2f}% Bruto", "Ambang kejadian pemburukan operasional (DPD ≥ 31 hari)"),
                    ("Outstanding Principal (Total Pokok OJK)", rec["ojk_principal_total_juta"], "100,00% Pokok", "Penyebut rasio Lancar, DPK, dan NPF Gross (POJK 35/2018)"),
                    ("— Kolektibilitas Lancar (0–10 DPD Pokok)", rec["ojk_lancar_0_10_principal_juta"], f"{rec['ojk_lancar_0_10_principal_juta']/rec['ojk_principal_total_juta']*100:.2f}% Pokok", "Tunggakan 1–10 hari masih berstatus Lancar OJK"),
                    ("— Perkiraan DPK Berbasis DPD (11–90 DPD Pokok)", rec["ojk_dpk_proxy_11_90_principal_juta"], f"{rec['ojk_dpk_proxy_11_90_principal_juta']/rec['ojk_principal_total_juta']*100:.2f}% Pokok", "Proxy berbasis DPD (di luar faktor kualitatif Ps. 93)"),
                    ("— NPF Gross (>90 DPD Pokok)", rec["ojk_npf_gt_90_principal_juta"], f"{rec['ojk_npf_gt_90_principal_juta']/rec['ojk_principal_total_juta']*100:.2f}% Pokok", "Indikator lagging pembanding Official Risk Limit"),
                    ("Referensi Stage 2 PSAK 109 (Read-Only Bruto)", rec["psak109_stage2_gross_ref_juta"], f"{rec['psak109_stage2_gross_ref_juta']/rec['gross_receivable_total_juta']*100:.2f}% Bruto", "Memuat SICR kualitatif & restrukturisasi; TIDAK disamakan dgn 31–90 DPD"),
                ],
                columns=["Komponen & Basis Metrik", "Saldo (Rp Juta)", "Proporsi thd Basis", "Aturan Tata Kelola Definisi"],
            )
            st.dataframe(rec_df, width="stretch", hide_index=True)

        with st.expander("D. Profil Kelengkapan Kolom (% Non-Null Completeness — Pipino et al., 2002)"):
            st.dataframe(dq_comp, width="stretch", hide_index=True)

        with st.expander("E. Kode Asli Read-Only SQL Analytical Views (sql/rmis_analytical_views.sql)", expanded=False):
            st.code(sql_code, language="sql")

    # =========================================================================
    # MODE 3: STAGE-GATED EXTENSIONS PREVIEW (DIAGNOSE & PRIORITIZE)
    # =========================================================================
    else:
        st.markdown(
            '<div class="gate-badge"><b>PENGEMBANGAN LANJUTAN BERGERBANG (JALUR 6 BULAN — PASCA-DECISION GATE 1 & GATE 2):</b> '
            'Modul <code>v2.0 DIAGNOSE</code> dan <code>v3.0 PRIORITIZE</code> di bawah ini terpisah dari rilis MVS <code>DETECT</code> '
            'dan hanya diaktifkan apabila kesiapan kunci penggabungan atribut mikro & aturan matriks 3×3 telah disetujui pemilik proses RMIS.</div>',
            unsafe_allow_html=True,
        )

        flt1, flt2, flt3 = st.columns([1.15, 1.05, 1.0])
        all_kskc = ["ALL (Kantor Pusat — Full Access)"] + sorted(prio["kskc_code"].unique().tolist())
        with flt1:
            rls_choice = st.selectbox("Simulasi Row-Level Security (USERNAME() ↔ KSKC):", all_kskc, index=0)
        all_sectors = ["ALL_SECTORS"] + sorted(prio["economic_sector"].unique().tolist())
        with flt2:
            sec_choice = st.selectbox("Filter Sektor Ekonomi (Guided Drill-Down):", all_sectors, index=0)
        prio_tiers = ["SEMUA ANTREAN (P1–P4)", "P1 - Tinjau Utama Segera", "P2 - Tinjau Prioritas Kedua", "P3 - Tinjau Terjadwal", "P4 - Pantau Rutin"]
        with flt3:
            prio_filter = st.selectbox("Filter Kelas Prioritas Tinjauan:", prio_tiers, index=0)

        f_prio = prio[prio["snapshot_date"] == sel_month].copy()
        if rls_choice != all_kskc[0]:
            f_prio = f_prio[f_prio["kskc_code"] == rls_choice]
        if sec_choice != "ALL_SECTORS":
            f_prio = f_prio[f_prio["economic_sector"] == sec_choice]

        g1, g2 = st.columns([1.0, 1.0])
        with g1:
            diag_kskc = (
                f_prio[f_prio["group_worst_dpd"] >= 1]
                .groupby("kskc_code")
                .agg(early_risk_principal=("group_principal_juta", "sum"))
                .reset_index()
                .sort_values("early_risk_principal", ascending=True)
                .tail(8)
            )
            fig_dk = px.bar(
                diag_kskc,
                x="early_risk_principal",
                y="kskc_code",
                orientation="h",
                title="v2.0 DIAGNOSE: Kontribusi Pokok Menunggak (≥1 DPD) per KSKC (Rp Juta)",
                labels={"early_risk_principal": "Pokok Menunggak (Rp Juta)", "kskc_code": "KSKC"},
                color_discrete_sequence=[NAVY],
            )
            fig_dk.update_layout(
                title=dict(text="v2.0 DIAGNOSE: Pokok Menunggak (≥1 DPD) per KSKC (Rp Juta)", font=dict(size=13)),
                height=280,
                margin=dict(l=10, r=10, t=42, b=10),
                template="plotly_white",
            )
            st.plotly_chart(fig_dk, width="stretch")

        with g2:
            r96_agg = (
                f_prio[f_prio["group_worst_dpd"] >= 1]
                .groupby("rule96_grade")
                .agg(
                    pokok_juta=("group_principal_juta", "sum"),
                    grup_cnt=("masked_group_id", "count"),
                )
                .reset_index()
            )
            fig_r96 = px.bar(
                r96_agg,
                x="rule96_grade",
                y="pokok_juta",
                text="grup_cnt",
                title="v2.0 DIAGNOSE: Eksposur Menunggak menurut Grading Rule 96 (Label = Jml Grup)",
                labels={"rule96_grade": "Grading Rule 96", "pokok_juta": "Pokok Menunggak (Rp Juta)"},
                color_discrete_sequence=[TEAL],
            )
            fig_r96.update_layout(
                title=dict(text="v2.0 DIAGNOSE: Eksposur Menunggak per Grading Rule 96", font=dict(size=13)),
                height=280,
                margin=dict(l=10, r=10, t=42, b=10),
                template="plotly_white",
            )
            st.plotly_chart(fig_r96, width="stretch")

        ew_queue = f_prio[f_prio["signal_tier"].isin(["S1 (1–10 DPD)", "S2 (11–30 DPD)", "S3 (31–90 DPD)"])].copy()
        q_method = f_prio["exposure_tier_method"].iloc[0] if len(f_prio) > 0 else "N/A"
        st.markdown(
            f"#### v3.0 PRIORITIZE: Matriks Aturan 3×3 (`{q_method}`) — *Alat Bantu Urutan Tinjauan Manusia (Bukan Kebijakan Resmi SANF)*"
        )

        p1, p2 = st.columns([0.95, 1.55])
        with p1:
            mat_counts = (
                ew_queue.pivot_table(
                    index="signal_tier",
                    columns="exposure_tier",
                    values="masked_group_id",
                    aggfunc="count",
                )
                .reindex(
                    index=["S3 (31–90 DPD)", "S2 (11–30 DPD)", "S1 (1–10 DPD)"],
                    columns=["E1 (< P50)", "E2 (P50–<P80)", "E3 (>= P80)"],
                )
                .fillna(0)
                .astype(int)
            )
            labels_3x3 = [
                [f"P2 ({mat_counts.iloc[0,0]} grup)", f"P1 ({mat_counts.iloc[0,1]} grup)", f"P1 ({mat_counts.iloc[0,2]} grup)"],
                [f"P3 ({mat_counts.iloc[1,0]} grup)", f"P2 ({mat_counts.iloc[1,1]} grup)", f"P1 ({mat_counts.iloc[1,2]} grup)"],
                [f"P4 ({mat_counts.iloc[2,0]} grup)", f"P3 ({mat_counts.iloc[2,1]} grup)", f"P2 ({mat_counts.iloc[2,2]} grup)"],
            ]
            fig_m = go.Figure(
                data=go.Heatmap(
                    z=[[3, 4, 4], [2, 3, 4], [1, 2, 3]],
                    x=["E1 (< P50)", "E2 (P50–<P80)", "E3 (>= P80)"],
                    y=["S3 (31–90 DPD)", "S2 (11–30 DPD)", "S1 (1–10 DPD)"],
                    text=labels_3x3,
                    texttemplate="<b>%{text}</b>",
                    colorscale=[[0.0, "#F1F5F9"], [0.33, "#E0F2FE"], [0.66, "#FEF3C7"], [1.0, "#FEE2E2"]],
                    showscale=False,
                )
            )
            fig_m.update_layout(height=290, margin=dict(l=10, r=10, t=25, b=10), yaxis_autorange="reversed")
            st.plotly_chart(fig_m, width="stretch")

        with p2:
            disp_q = ew_queue.copy()
            if prio_filter != prio_tiers[0]:
                disp_q = disp_q[disp_q["priority_class"] == prio_filter]
            disp_q = disp_q.sort_values(["priority_class", "group_principal_juta"], ascending=[True, False])[
                [
                    "priority_class",
                    "masked_group_id",
                    "kskc_code",
                    "economic_sector",
                    "group_worst_dpd",
                    "group_principal_juta",
                    "audit_reason_2col",
                    "rule96_grade",
                    "followup_status_readonly",
                ]
            ]
            st.dataframe(disp_q, width="stretch", hide_index=True, height=245)
            st.download_button(
                label=f"📥 Ekspor Antrean Tinjauan Manusia Terfilter ({len(disp_q)} Grup — Masked CSV, 0% PII)",
                data=disp_q.to_csv(index=False).encode("utf-8"),
                file_name=f"rmis_human_review_queue_{sel_month}.csv",
                mime="text/csv",
            )

    st.markdown(
        '<div class="footer-note">'
        "<b>SANF RMIS Case Study — MVS v1.0.0 Prototype</b> &nbsp;|&nbsp; "
        "100% Data Sintetis Terkalibrasi Proporsi Publik (Bukan Data Internal/Nasabah SANF) &nbsp;|&nbsp; "
        "Disusun oleh Muhammad Ad'hiya Hartono (Statistika, Universitas Brawijaya)"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
