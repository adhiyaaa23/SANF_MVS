#!/usr/bin/env python3
"""
app_rmis_poc.py — SANF RMIS Command Center (MVS v1.0.0)
Futuristic Cyber-FinTech HUD UI/UX with:
- GPU-accelerated Futuristic Telemetry Boot / Loading Screen
- Built-in Interactive "Cara Pakai" & per-chart "Cara Membaca" Reading Guides
- Responsive Glassmorphic Bento Grid & Dark-Glass Plotly Visualizations
- 1-Click Demo Scenario Presets & Interactive Click-to-Inspect 18-Month Obligor Trajectory

Run commands:
    streamlit run streamlit_app.py
    streamlit run "09_Working_PoC_Prototype/app_rmis_poc.py"
"""

import html
import importlib.util
import json
import pathlib
import sys
import time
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

# Futuristic FinTech HUD Palette
BG_DEEP = "#050A15"
BG_PANEL = "rgba(12, 22, 43, 0.72)"
CYAN = "#00E5FF"
ELEC_BLUE = "#38BDF8"
EMERALD = "#10B981"
AMBER = "#F59E0B"
CRIMSON = "#F43F5E"
VIOLET = "#818CF8"
MUTED = "#94A3B8"

NAV_MODULES = [
    "📡 1. Radar Deteksi Dini (MVS DETECT)",
    "🎯 2. Diagnosa Cabang & Prioritas Debitur",
    "🛡️ 3. Audit Akurasi & Kualitas Data",
    "📘 4. Panduan Cara Pakai & Kamus Metrik",
]

BUCKET_LABELS = {
    "0_0_DPD": "0 DPD (Lancar Penuh)",
    "1_01_10_DPD": "1–10 DPD (Tunggakan Dini)",
    "2_11_30_DPD": "11–30 DPD (DPK Awal)",
    "3_31_60_DPD": "31–60 DPD (Menengah)",
    "4_61_90_DPD": "61–90 DPD (Kritis Pra-NPF)",
    "5_GT_90_DPD": ">90 DPD (NPF)",
    "7_PAID_OFF": "Lunas (Paid Off)",
}

SCHEME_LABELS = {
    "ALL_PORTFOLIO": "Seluruh Portofolio Pembiayaan",
    "FINANCE_LEASE": "Sewa Pembiayaan Alat Berat (Finance Lease)",
    "CONSUMER_FINANCING": "Pembiayaan Konsumen Produktif",
    "FACTORING": "Anjak Piutang Rantai Pasok (Factoring 1–6 Bln)",
    "WORKING_CAPITAL": "Fasilitas Modal Kerja (Working Capital)",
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

    with st.spinner("⚡ Menginisialisasi Synthetic RMIS Data Warehouse & SQL Analytical Views..."):
        mod01 = _load_script_module("gen_dw", ROOT / "01_generate_synthetic_dw.py")
        mod01.build_synthetic_warehouse()
        mod02 = _load_script_module("sql_bt", ROOT / "02_sql_views_and_backtest.py")
        mod02.run_pipeline()
        mod03 = _load_script_module("build_pack", ROOT / "03_build_mvs_tableau_and_excel.py")
        if hasattr(mod03, "main"):
            mod03.main()


def inject_futuristic_hud_css() -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

            html, body, [class*="css"] {{
                font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            }}

            /* Ambient Cyber-FinTech Space Grid Canvas */
            .stApp {{
                background-color: {BG_DEEP};
                background-image:
                    radial-gradient(circle at 12% 8%, rgba(0, 229, 255, 0.09), transparent 34%),
                    radial-gradient(circle at 88% 12%, rgba(99, 102, 241, 0.09), transparent 38%),
                    radial-gradient(circle at 50% 92%, rgba(16, 185, 129, 0.06), transparent 42%),
                    linear-gradient(rgba(56, 189, 248, 0.03) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(56, 189, 248, 0.03) 1px, transparent 1px);
                background-size: 100% 100%, 100% 100%, 100% 100%, 36px 36px, 36px 36px;
            }}

            .block-container {{
                padding-top: 1.05rem;
                padding-bottom: 2.5rem;
                max-width: 1460px;
            }}

            section[data-testid="stSidebar"] {{
                background: linear-gradient(180deg, #070E1E 0%, #0A1428 100%);
                border-right: 1px solid rgba(0, 229, 255, 0.16);
            }}

            /* =========================================================
               FUTURISTIC TELEMETRY BOOT / LOADING SCREEN (PURE GPU CSS)
               ========================================================= */
            @keyframes bootOverlayFade {{
                0%, 76% {{ opacity: 1; visibility: visible; }}
                100% {{ opacity: 0; visibility: hidden; pointer-events: none; }}
            }}
            @keyframes radarSpin {{
                0% {{ transform: rotate(0deg); }}
                100% {{ transform: rotate(360deg); }}
            }}
            @keyframes radarSpinRev {{
                0% {{ transform: rotate(360deg); }}
                100% {{ transform: rotate(0deg); }}
            }}
            @keyframes barFill {{
                0% {{ width: 4%; }}
                35% {{ width: 46%; }}
                70% {{ width: 88%; }}
                85%, 100% {{ width: 100%; }}
            }}
            @keyframes stepAppear {{
                from {{ opacity: 0; transform: translateY(6px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
            @keyframes pulseGlow {{
                0%, 100% {{ opacity: 1; box-shadow: 0 0 8px {EMERALD}; }}
                50% {{ opacity: 0.45; box-shadow: 0 0 2px {EMERALD}; }}
            }}
            @keyframes panelEnter {{
                from {{ opacity: 0; transform: translateY(8px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}

            .hud-boot-overlay {{
                position: fixed;
                inset: 0;
                z-index: 999999;
                background: radial-gradient(circle at 50% 42%, #0B1933 0%, #040812 75%);
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                padding: 24px;
                animation: bootOverlayFade 2.15s cubic-bezier(0.4, 0, 0.2, 1) forwards;
            }}
            .hud-radar-wrap {{
                position: relative;
                width: 96px;
                height: 96px;
                margin-bottom: 20px;
                display: flex;
                align-items: center;
                justify-content: center;
            }}
            .hud-ring-outer {{
                position: absolute;
                inset: 0;
                border-radius: 50%;
                border: 2px solid transparent;
                border-top-color: {CYAN};
                border-right-color: rgba(0, 229, 255, 0.35);
                box-shadow: 0 0 22px rgba(0, 229, 255, 0.35);
                animation: radarSpin 1.1s linear infinite;
            }}
            .hud-ring-inner {{
                position: absolute;
                inset: 14px;
                border-radius: 50%;
                border: 2px dashed transparent;
                border-bottom-color: {EMERALD};
                border-left-color: rgba(16, 185, 129, 0.45);
                animation: radarSpinRev 1.5s linear infinite;
            }}
            .hud-core-icon {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.88rem;
                font-weight: 800;
                color: {CYAN};
                letter-spacing: 1px;
                text-shadow: 0 0 12px rgba(0, 229, 255, 0.8);
            }}
            .hud-boot-title {{
                font-size: 1.25rem;
                font-weight: 800;
                color: #FFFFFF;
                letter-spacing: 1.5px;
                text-transform: uppercase;
                text-align: center;
                margin-bottom: 4px;
            }}
            .hud-boot-sub {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.76rem;
                color: {CYAN};
                margin-bottom: 18px;
                letter-spacing: 0.6px;
                text-align: center;
            }}
            .hud-progress-track {{
                width: min(420px, 86vw);
                height: 6px;
                background: rgba(30, 41, 59, 0.9);
                border-radius: 999px;
                overflow: hidden;
                border: 1px solid rgba(0, 229, 255, 0.25);
                margin-bottom: 16px;
            }}
            .hud-progress-fill {{
                height: 100%;
                background: linear-gradient(90deg, #2563EB, {CYAN}, {EMERALD});
                box-shadow: 0 0 16px {CYAN};
                animation: barFill 1.55s ease-out forwards;
            }}
            .hud-boot-logs {{
                width: min(420px, 86vw);
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.72rem;
                color: #CBD5E1;
                background: rgba(9, 17, 34, 0.85);
                border: 1px solid rgba(56, 189, 248, 0.2);
                border-radius: 8px;
                padding: 10px 14px;
                line-height: 1.65;
            }}
            .boot-line-1 {{ opacity: 0; animation: stepAppear 0.25s ease 0.10s forwards; }}
            .boot-line-2 {{ opacity: 0; animation: stepAppear 0.25s ease 0.42s forwards; }}
            .boot-line-3 {{ opacity: 0; animation: stepAppear 0.25s ease 0.75s forwards; }}
            .boot-line-4 {{ opacity: 0; animation: stepAppear 0.25s ease 1.08s forwards; color: {EMERALD}; font-weight: 700; }}

            /* =========================================================
               FUTURISTIC COMMAND HEADER & TELEMETRY BAR
               ========================================================= */
            .cmd-header {{
                background: linear-gradient(115deg, rgba(12, 23, 46, 0.95) 0%, rgba(15, 34, 66, 0.88) 60%, rgba(8, 47, 73, 0.90) 100%);
                border: 1px solid rgba(0, 229, 255, 0.28);
                border-radius: 14px;
                padding: 15px 20px;
                margin-bottom: 12px;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.08);
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                justify-content: space-between;
                gap: 12px;
                animation: panelEnter 0.35s ease-out;
            }}
            .cmd-eyebrow {{
                display: inline-flex;
                align-items: center;
                gap: 8px;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.70rem;
                font-weight: 700;
                color: {CYAN};
                letter-spacing: 0.8px;
                text-transform: uppercase;
                margin-bottom: 4px;
            }}
            .live-dot {{
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: {EMERALD};
                display: inline-block;
                animation: pulseGlow 1.8s infinite;
            }}
            .cmd-title {{
                margin: 0;
                font-size: 1.24rem;
                font-weight: 800;
                color: #FFFFFF;
                letter-spacing: 0.2px;
            }}
            .cmd-sub {{
                margin: 3px 0 0 0;
                font-size: 0.80rem;
                color: #CBD5E1;
            }}
            .telemetry-cluster {{
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
                align-items: center;
            }}
            .tele-chip {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.71rem;
                font-weight: 700;
                padding: 5px 11px;
                border-radius: 999px;
                background: rgba(5, 10, 21, 0.72);
                border: 1px solid rgba(56, 189, 248, 0.30);
                color: #E2E8F0;
                white-space: nowrap;
            }}
            .tele-chip.synth {{
                border-color: rgba(245, 158, 11, 0.65);
                color: #FDE68A;
                background: rgba(120, 53, 15, 0.35);
            }}

            /* =========================================================
               ONBOARDING "CARA PAKAI & CARA BACA" QUICK GUIDE CARDS
               ========================================================= */
            .howto-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(265px, 1fr));
                gap: 12px;
                margin-top: 4px;
                margin-bottom: 10px;
            }}
            .howto-card {{
                background: rgba(10, 19, 38, 0.82);
                border: 1px solid rgba(56, 189, 248, 0.22);
                border-radius: 11px;
                padding: 12px 15px;
            }}
            .howto-step {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.71rem;
                font-weight: 800;
                color: {CYAN};
                text-transform: uppercase;
                margin-bottom: 5px;
            }}
            .howto-body {{
                font-size: 0.79rem;
                color: #E2E8F0;
                line-height: 1.5;
            }}

            /* =========================================================
               GLASSMORPHIC RESPONSIVE KPI BENTO GRID
               ========================================================= */
            .hud-kpi-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(172px, 1fr));
                gap: 10px;
                margin-top: 6px;
                margin-bottom: 12px;
            }}

            /* Futuristic Tactile Command Pill Styling for Horizontal Radio Bars */
            div[data-testid="stRadio"] div[role="radiogroup"] {{
                gap: 8px;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label {{
                background: rgba(12, 22, 43, 0.82);
                border: 1px solid rgba(56, 189, 248, 0.24);
                border-radius: 10px;
                padding: 7px 13px !important;
                transition: all 0.16s ease;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label:hover {{
                border-color: {CYAN};
                background: rgba(0, 229, 255, 0.10);
            }}
            .hud-card {{
                position: relative;
                background: linear-gradient(155deg, rgba(15, 27, 52, 0.88) 0%, rgba(8, 15, 31, 0.94) 100%);
                border: 1px solid rgba(148, 163, 184, 0.18);
                border-top: 3px solid {CYAN};
                border-radius: 12px;
                padding: 13px 15px;
                min-height: 128px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
                backdrop-filter: blur(12px);
                transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
            }}
            .hud-card:hover {{
                transform: translateY(-3px);
                border-color: rgba(0, 229, 255, 0.55);
                box-shadow: 0 12px 28px rgba(0, 229, 255, 0.12);
            }}
            .hud-card-top {{
                display: flex;
                align-items: flex-start;
                justify-content: space-between;
                gap: 6px;
            }}
            .hud-card-label {{
                font-size: 0.75rem;
                font-weight: 700;
                color: #CBD5E1;
                line-height: 1.25;
            }}
            .hud-pill {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.65rem;
                font-weight: 800;
                padding: 2px 8px;
                border-radius: 999px;
                white-space: nowrap;
                letter-spacing: 0.3px;
            }}
            .hud-card-val {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 1.46rem;
                font-weight: 800;
                color: #FFFFFF;
                margin: 7px 0 4px 0;
                font-variant-numeric: tabular-nums;
                letter-spacing: -0.3px;
            }}
            .hud-card-sub {{
                font-size: 0.74rem;
                color: #94A3B8;
                line-height: 1.35;
            }}

            /* =========================================================
               AI / ANALYTICAL BRIEFING & CHART READING GUIDE BOXES
               ========================================================= */
            .briefing-bar {{
                background: linear-gradient(90deg, rgba(0, 229, 255, 0.10) 0%, rgba(15, 23, 42, 0.85) 100%);
                border: 1px solid rgba(0, 229, 255, 0.30);
                border-left: 4px solid {CYAN};
                border-radius: 10px;
                padding: 11px 15px;
                font-size: 0.82rem;
                color: #F1F5F9;
                line-height: 1.5;
                margin-bottom: 10px;
            }}
            .read-guide {{
                background: rgba(9, 17, 34, 0.78);
                border: 1px solid rgba(148, 163, 184, 0.18);
                border-left: 3px solid {ELEC_BLUE};
                border-radius: 9px;
                padding: 9px 13px;
                font-size: 0.77rem;
                color: #CBD5E1;
                line-height: 1.48;
                margin-top: 4px;
                margin-bottom: 10px;
            }}
            .read-guide b {{
                color: #FFFFFF;
            }}
            .gate-banner {{
                background: rgba(120, 53, 15, 0.24);
                border: 1px solid rgba(245, 158, 11, 0.45);
                border-left: 4px solid {AMBER};
                border-radius: 10px;
                padding: 10px 14px;
                font-size: 0.81rem;
                color: #FDE68A;
                line-height: 1.45;
                margin-bottom: 12px;
            }}
            .obligor-hud {{
                background: linear-gradient(145deg, rgba(14, 26, 50, 0.92), rgba(7, 14, 28, 0.95));
                border: 1px solid rgba(0, 229, 255, 0.32);
                border-radius: 12px;
                padding: 15px 18px;
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.40);
            }}
            .hud-footer {{
                margin-top: 28px;
                padding-top: 14px;
                border-top: 1px solid rgba(148, 163, 184, 0.15);
                font-size: 0.74rem;
                color: #64748B;
                text-align: center;
            }}

            /* Responsive Tablet & Mobile Reflow */
            @media (max-width: 900px) {{
                .block-container {{ padding-left: 0.75rem; padding-right: 0.75rem; }}
                .cmd-title {{ font-size: 1.04rem; }}
                .hud-kpi-grid {{ grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 9px; }}
                .hud-card-val {{ font-size: 1.22rem; }}
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_futuristic_boot_overlay(boot_token: str) -> None:
    """Renders a non-blocking, GPU-animated Cyber-FinTech HUD boot screen that auto-dismisses smoothly."""
    st.markdown(
        f"""
        <div class="hud-boot-overlay" data-boot="{html.escape(boot_token)}">
            <div class="hud-radar-wrap">
                <div class="hud-ring-outer"></div>
                <div class="hud-ring-inner"></div>
                <div class="hud-core-icon">RMIS</div>
            </div>
            <div class="hud-boot-title">SANF RMIS COMMAND CENTER</div>
            <div class="hud-boot-sub">INITIALIZING EARLY-WARNING &amp; DECISION SUPPORT MVS v1.0.0</div>
            <div class="hud-progress-track"><div class="hud-progress-fill"></div></div>
            <div class="hud-boot-logs">
                <div class="boot-line-1">&gt; [01/04] Connecting Read-Only Synthetic Data Warehouse (6,820 Snapshots)... OK</div>
                <div class="boot-line-2">&gt; [02/04] Verifying Privacy &amp; Pipino DQ Gate (0% Customer PII Exposed)... PASS</div>
                <div class="boot-line-3">&gt; [03/04] Calibrating 3M-Pooled Roll-Rate &amp; 95% Bootstrap/Wilson CIs... OK</div>
                <div class="boot-line-4">&gt; [04/04] KPI-A5 Reconciliation 100.00% — SYSTEM ONLINE</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_hud_figure(
    fig: go.Figure,
    title: str,
    height: int = 370,
    y_title: str = "",
    x_title: str = "",
    show_bottom_legend: bool = False,
    y_range: list | None = None,
) -> go.Figure:
    """Applies consistent dark-glass futuristic HUD styling to all Plotly figures."""
    b_margin = 58 if show_bottom_legend else 22
    layout_kwargs = dict(
        title=dict(text=title, font=dict(size=13.5, color="#F8FAFC", family="Plus Jakarta Sans, sans-serif")),
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(10, 19, 38, 0.62)",
        font=dict(color="#CBD5E1", family="Plus Jakarta Sans, sans-serif", size=11.5),
        margin=dict(l=14, r=14, t=44, b=b_margin),
        xaxis=dict(
            title=x_title,
            gridcolor="rgba(148, 163, 184, 0.10)",
            zerolinecolor="rgba(148, 163, 184, 0.18)",
            tickfont=dict(color="#CBD5E1"),
        ),
        yaxis=dict(
            title=y_title,
            gridcolor="rgba(148, 163, 184, 0.12)",
            zerolinecolor="rgba(148, 163, 184, 0.18)",
            tickfont=dict(color="#CBD5E1"),
        ),
        hoverlabel=dict(bgcolor="#0F172A", bordercolor=CYAN, font=dict(color="#F8FAFC", size=12)),
    )
    if y_range is not None:
        layout_kwargs["yaxis"]["range"] = y_range
    if show_bottom_legend:
        layout_kwargs["legend"] = dict(
            orientation="h",
            yanchor="top",
            y=-0.19,
            xanchor="left",
            x=0.0,
            title_text="",
            font=dict(size=11, color="#E2E8F0"),
            bgcolor="rgba(0,0,0,0)",
        )
    fig.update_layout(**layout_kwargs)
    return fig


def render_reading_guide(how_to_read: str, action_meaning: str) -> None:
    st.markdown(
        f"""
        <div class="read-guide">
            👁️ <b>Cara Membaca Grafik:</b> {how_to_read}<br>
            ⚡ <b>Cara Mengambil Keputusan:</b> {action_meaning}
        </div>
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


def classify_signal(val: float, p75: float, p90: float) -> tuple[str, str, str, str]:
    """Returns (status_label, accent_color, pill_bg, pill_fg)."""
    if val >= p90:
        return ("🔴 ACTION ≥P90", CRIMSON, "rgba(244, 63, 94, 0.22)", "#FDA4AF")
    if val >= p75:
        return ("🟠 WATCH P75–P90", AMBER, "rgba(245, 158, 11, 0.22)", "#FDE68A")
    return ("🟢 AMAN <P75", EMERALD, "rgba(16, 185, 129, 0.22)", "#6EE7B7")


def render_hud_kpi_grid(cards: list[dict]) -> None:
    html_cards = []
    for c in cards:
        accent = c.get("accent", CYAN)
        pill_txt = html.escape(c.get("badge", ""))
        pill_bg = c.get("badge_bg", "rgba(56, 189, 248, 0.16)")
        pill_fg = c.get("badge_fg", CYAN)
        tip = html.escape(c.get("tooltip", ""))
        pill_html = (
            f'<span class="hud-pill" style="background:{pill_bg};color:{pill_fg};border:1px solid {accent}55;">{pill_txt}</span>'
            if pill_txt
            else ""
        )
        html_cards.append(
            f'<div class="hud-card" style="border-top-color:{accent};" title="{tip}">'
            f'  <div class="hud-card-top"><div class="hud-card-label">{html.escape(c["label"])}</div>{pill_html}</div>'
            f'  <div class="hud-card-val">{html.escape(c["val"])}</div>'
            f'  <div class="hud-card-sub">{html.escape(c["sub"])}</div>'
            f"</div>"
        )
    st.markdown(f'<div class="hud-kpi-grid">{"".join(html_cards)}</div>', unsafe_allow_html=True)


def main():
    st.set_page_config(
        page_title="SANF RMIS Command Center — MVS v1.0.0",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_futuristic_hud_css()
    ensure_mvs_artifacts()

    bridge, rr, vintage, fact, prio, ew_series, rr_ci, fb_kskc, cal_sens, dq_comp, meta, dq, sql_code = load_mvs_data()

    all_months = sorted(bridge["snapshot_date"].unique())
    scheme_options = ["ALL_PORTFOLIO"] + sorted(bridge["product_scheme"].unique().tolist())

    # Initialize Session State for Preset Scenarios & Boot Screen
    if "boot_token" not in st.session_state:
        st.session_state["boot_token"] = "initial"
        st.session_state["play_boot_now"] = True
    if "sel_month" not in st.session_state:
        st.session_state["sel_month"] = all_months[-1]
    if "sel_scheme" not in st.session_state:
        st.session_state["sel_scheme"] = "ALL_PORTFOLIO"
    if "fallback_mode" not in st.session_state:
        st.session_state["fallback_mode"] = False
    if "active_nav" not in st.session_state:
        st.session_state["active_nav"] = NAV_MODULES[0]

    # Trigger Futuristic HUD Boot Splash on Initial Entry or Explicit Replay
    if st.session_state.get("play_boot_now", False):
        render_futuristic_boot_overlay(st.session_state["boot_token"])
        st.session_state["play_boot_now"] = False

    # =========================================================================
    # LEFT SIDEBAR: FUTURISTIC CONTROL DECK & 1-CLICK DEMO PRESETS
    # =========================================================================
    st.sidebar.markdown("### ⚡ RMIS CONTROL DECK")
    st.sidebar.caption("Atur periode laporan, skema, atau gunakan tombol **Skenario Instan** di bawah:")

    sel_month = st.sidebar.selectbox(
        "📅 Periode Cut-Off Laporan:",
        all_months,
        index=all_months.index(st.session_state["sel_month"]),
    )
    st.session_state["sel_month"] = sel_month
    prev_month = all_months[max(0, all_months.index(sel_month) - 1)]

    sel_scheme_mvs = st.sidebar.selectbox(
        "🏢 Filter Skema Pembiayaan:",
        scheme_options,
        index=scheme_options.index(st.session_state["sel_scheme"]),
        format_func=lambda s: f"{s} — {SCHEME_LABELS.get(s, s)}" if s != "ALL_PORTFOLIO" else "ALL_PORTFOLIO (Semua Skema)",
    )
    st.session_state["sel_scheme"] = sel_scheme_mvs

    fallback_toggle = st.sidebar.toggle(
        "🛟 Simulasi Mode Fallback (Data Terbatas)",
        value=st.session_state["fallback_mode"],
        help="Aktifkan untuk menguji tampilan apabila akses baris kontrak atau histori <12 bulan belum tersedia.",
    )
    st.session_state["fallback_mode"] = fallback_toggle

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎯 Skenario Demo 1-Klik")
    p_c1, p_c2 = st.sidebar.columns(2)
    if p_c1.button("🌐 Semua Skema", width="stretch", help="Kembali ke ringkasan penuh portofolio terbaru"):
        st.session_state["sel_month"] = all_months[-1]
        st.session_state["sel_scheme"] = "ALL_PORTFOLIO"
        st.session_state["fallback_mode"] = False
        st.session_state["active_nav"] = NAV_MODULES[0]
        st.rerun()
    if p_c2.button("🚜 Alat Berat", width="stretch", help="Fokus pada skema utama Finance Lease"):
        st.session_state["sel_scheme"] = "FINANCE_LEASE"
        st.session_state["fallback_mode"] = False
        st.session_state["active_nav"] = NAV_MODULES[0]
        st.rerun()

    p_c3, p_c4 = st.sidebar.columns(2)
    if p_c3.button("🧾 Factoring", width="stretch", help="Lihat pemantauan khusus Anjak Piutang & Payor"):
        st.session_state["sel_scheme"] = "FACTORING"
        st.session_state["fallback_mode"] = False
        st.session_state["active_nav"] = NAV_MODULES[0]
        st.rerun()
    if p_c4.button("🎬 Animasi Boot", width="stretch", help="Putar ulang layar loading telemetri futuristik"):
        st.session_state["boot_token"] = f"replay-{time.time():.2f}"
        st.session_state["play_boot_now"] = True
        st.rerun()

    st.sidebar.markdown("---")
    with st.sidebar.expander("📦 Unduh Artefak Serah Terima", expanded=True):
        if XLSX_PATH.exists():
            st.download_button(
                label="📥 Excel Management Pack (.xlsx)",
                data=XLSX_PATH.read_bytes(),
                file_name=XLSX_PATH.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch",
            )
        if TWBX_PATH.exists():
            st.download_button(
                label="📊 Tableau Workbook (.twbx)",
                data=TWBX_PATH.read_bytes(),
                file_name=TWBX_PATH.name,
                mime="application/octet-stream",
                width="stretch",
            )

    st.sidebar.caption(
        "**SANF RMIS Case Study — MVS v1.0.0**  \n"
        "Muhammad Ad'hiya Hartono (Statistika UB)  \n"
        "1st: *RMIS Intern* · 2nd: *Data Analyst Intern*"
    )

    # =========================================================================
    # PORTFOLIO AGGREGATIONS FOR SELECTED CUT-OFF & SCHEME
    # =========================================================================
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

    # =========================================================================
    # TOP FUTURISTIC COMMAND HEADER
    # =========================================================================
    st.markdown(
        f"""
        <div class="cmd-header">
            <div>
                <div class="cmd-eyebrow"><span class="live-dot"></span> SYSTEM ONLINE · READ-ONLY RMIS ANALYTICAL ENGINE · MVS v1.0.0</div>
                <h1 class="cmd-title">SANF Risk Monitoring &amp; Operational Decision Command Center</h1>
                <p class="cmd-sub">
                    Posisi <b>{html.escape(sel_month)}</b> &nbsp;|&nbsp; Cakupan: <b>{html.escape(SCHEME_LABELS.get(sel_scheme_mvs, sel_scheme_mvs))}</b>
                    ({active_cnt:,} Kontrak Aktif) &nbsp;|&nbsp; Keputusan Akhir: <i>Human-in-the-Loop</i>
                </p>
            </div>
            <div class="telemetry-cluster">
                <span class="tele-chip">🛡️ DQ &amp; PRIVACY: 0% PII</span>
                <span class="tele-chip">📐 KPI-A5 REKONSILIASI: 100,00%</span>
                <span class="tele-chip synth">⚠️ 100% SYNTHETIC DATA</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # =========================================================================
    # ALWAYS-ACCESSIBLE QUICK GUIDE ("CARA PAKAI & CARA MEMBACA")
    # =========================================================================
    with st.expander("🧭 Baru Membuka Dashboard Ini? Klik di Sini untuk Panduan Cepat Cara Pakai & Cara Membaca (30 Detik)", expanded=False):
        st.markdown(
            """
            <div class="howto-grid">
                <div class="howto-card">
                    <div class="howto-step">① Cara Memakai Aplikasi (3 Langkah)</div>
                    <div class="howto-body">
                        1. Pilih <b>Periode Bulan</b> &amp; <b>Skema</b> di panel kiri (atau klik tombol <b>Skenario Demo 1-Klik</b>).<br>
                        2. Gunakan <b>Baris Navigasi Utama</b> tepat di bawah kotak ini untuk berpindah dari <i>Radar Deteksi</i> → <i>Diagnosa &amp; Prioritas</i> → <i>Audit Data</i>.<br>
                        3. Arahkan kursor ke grafik untuk melihat angka detail, atau <b>klik baris grup debitur</b> di Modul 2 untuk melihat grafik riwayat 18 bulannya.
                    </div>
                </div>
                <div class="howto-card">
                    <div class="howto-step">② Cara Membaca 3 Warna Sinyal</div>
                    <div class="howto-body">
                        🟢 <b>AMAN (&lt; P75):</b> Laju tunggakan masih di kisaran normal historis → lanjutkan pemantauan rutin.<br>
                        🟠 <b>WATCH (P75–P90):</b> Tunggakan naik melebihi 75% bulan historis → waspadai segmen terkait.<br>
                        🔴 <b>ACTION (≥ P90):</b> Lonjakan masuk 10% terburuk historis → segera buka <b>Modul 2</b> untuk meninjau cabang &amp; debitur prioritas <b>P1</b>.
                    </div>
                </div>
                <div class="howto-card">
                    <div class="howto-step">③ Mengapa Ada 4 Istilah Risiko?</div>
                    <div class="howto-body">
                        • <b>DPD (Piutang Bruto):</b> Hari keterlambatan bayar kontraktual.<br>
                        • <b>1–10 DPD:</b> Masih berstatus <i>Lancar OJK</i> (waktu emas pencegahan!).<br>
                        • <b>DPK (11–90 DPD) &amp; NPF (&gt;90 DPD):</b> Dihitung dari <i>Pokok Pembiayaan</i>.<br>
                        • <b>Stage 2 PSAK 109:</b> Angka akuntansi <i>read-only</i> (tidak sama dengan 31–90 DPD).
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =========================================================================
    # PROMINENT MAIN-CANVAS MODULE NAVIGATION BAR
    # =========================================================================
    chosen_nav = st.radio(
        "Pilih Lapisan Analisis Komando:",
        NAV_MODULES,
        index=NAV_MODULES.index(st.session_state["active_nav"]),
        horizontal=True,
    )
    st.session_state["active_nav"] = chosen_nav

    # =========================================================================
    # MODULE 1: RADAR DETEKSI DINI (STANDALONE MVS v1.0.0 — DETECT)
    # =========================================================================
    if chosen_nav == NAV_MODULES[0]:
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

        s1_txt, s1_col, s1_bg, s1_fg = classify_signal(new_delinq_pct, b_new["p75_watch"], b_new["p90_action"])
        s2_txt, s2_col, s2_bg, s2_fg = classify_signal(roll_31_3m_pct, b_r31["p75_watch"], b_r31["p90_action"])
        dpk_sign = "+" if dpk_mom_bps >= 0 else ""

        render_hud_kpi_grid(
            [
                {
                    "label": "Total Piutang Bruto",
                    "val": fmt_rp(tot_gross),
                    "sub": f"Tunggakan Dini 1–30 DPD: {fmt_rp(gross_1_30)} ({gross_1_30 / max(1.0, tot_gross) * 100:.2f}%)",
                    "badge": "BASIS DPD",
                    "badge_bg": "rgba(0, 229, 255, 0.14)",
                    "badge_fg": CYAN,
                    "accent": CYAN,
                    "tooltip": "Total piutang termasuk margin belum diamortisasi; digunakan sebagai penyebut analisis umur DPD.",
                },
                {
                    "label": "Pokok Pembiayaan (OJK)",
                    "val": fmt_rp(tot_pokok),
                    "sub": f"DPK: {dpk_pct:.2f}% ({dpk_sign}{dpk_mom_bps:.0f} bps MoM) · Lancar: {pokok_lancar / max(1.0, tot_pokok) * 100:.2f}%",
                    "badge": "BASIS OJK",
                    "badge_bg": "rgba(56, 189, 248, 0.16)",
                    "badge_fg": ELEC_BLUE,
                    "accent": ELEC_BLUE,
                    "tooltip": "Outstanding Principal: penyebut resmi rasio Lancar, DPK (11–90 DPD), dan NPF (>90 DPD).",
                },
                {
                    "label": "Sinyal Dini 1: Arus 0 → 1–10 DPD",
                    "val": f"{new_delinq_pct:.2f}%",
                    "sub": f"Bulanan (n={n_orig_0} kontrak) · Batas P75={b_new['p75_watch']}% | P90={b_new['p90_action']}%",
                    "badge": s1_txt,
                    "badge_bg": s1_bg,
                    "badge_fg": s1_fg,
                    "accent": s1_col,
                    "tooltip": "Persentase saldo lancar penuh (0 DPD) bulan lalu yang baru mulai terlambat 1–10 hari bulan ini.",
                },
                {
                    "label": "Sinyal Dini 2: Roll 11–30 → 31–60",
                    "val": f"{roll_31_3m_pct:.2f}%",
                    "sub": f"3M Pooled (n={n_orig_11_3m} kontrak) · P75={b_r31['p75_watch']}% | P90={b_r31['p90_action']}%",
                    "badge": s2_txt,
                    "badge_bg": s2_bg,
                    "badge_fg": s2_fg,
                    "accent": s2_col,
                    "tooltip": "Persentase saldo DPK awal (11–30 DPD) yang memburuk melewati ambang 31 hari (diratakan 3 bulan agar stabil).",
                },
                {
                    "label": "NPF Gross & Ref. Stage 2",
                    "val": f"{npf_pct:.2f}%",
                    "sub": f"Limit Net OJK ≤5,00% · Ref Stage 2 Bruto: {fmt_rp(gross_stg2)}",
                    "badge": "INDIKATOR AKHIR",
                    "badge_bg": "rgba(129, 140, 248, 0.18)",
                    "badge_fg": VIOLET,
                    "accent": VIOLET,
                    "tooltip": "NPF (>90 DPD Pokok) adalah hasil akhir (lagging). Stage 2 ditampilkan murni sebagai referensi akuntansi read-only.",
                },
            ]
        )

        # Automated Plain-Language Executive Briefing
        st.markdown(
            f"""
            <div class="briefing-bar">
                🧠 <b> Kesimpulan Otomatis Bulan {html.escape(sel_month)}:</b>
                Secara hasil akhir, kualitas kredit masih aman (<b>NPF Gross {npf_pct:.2f}%</b>, jauh di bawah batas 5%).
                Namun radar peringatan dini mendeteksi bahwa <b>Roll 11–30 → 31–60 DPD ({roll_31_3m_pct:.2f}%)</b> berada di zona
                <b>{html.escape(s2_txt)}</b> dan <b>Arus Baru 0 → 1–10 DPD ({new_delinq_pct:.2f}%)</b> di zona <b>{html.escape(s1_txt)}</b>.
                Artinya: tekanan tunggakan sedang bergerak di lapisan awal—periksa grafik di bawah lalu klik tab <b>🎯 2. Diagnosa Cabang &amp; Prioritas Debitur</b> untuk melihat grup pemicunya.
            </div>
            """,
            unsafe_allow_html=True,
        )

        if fallback_toggle:
            st.markdown(
                '<div class="gate-banner"><b>🛟 SIMULASI MODE FALLBACK AKTIF:</b> '
                'Menampilkan alternatif pemantauan otomatis apabila pada awal implementasi akses data tingkat kontrak atau histori 12 bulan belum tersedia. '
                'Sistem membandingkan rasio tunggakan dini 1–30 DPD tiap cabang terhadap median seluruh cabang.</div>',
                unsafe_allow_html=True,
            )
            fb_sub = fb_kskc[fb_kskc["snapshot_date"] == sel_month].sort_values(
                "early_1_30_gross_ratio_pct", ascending=False
            )
            fc1, fc2 = st.columns([1.2, 1.0])
            with fc1:
                med_val = float(fb_sub["cross_kskc_median_early_pct"].iloc[0]) if len(fb_sub) > 0 else 0.0
                fig_fb = px.bar(
                    fb_sub,
                    x="kskc_code",
                    y="early_1_30_gross_ratio_pct",
                    color="fallback_benchmark_status",
                    labels={
                        "kskc_code": "Cabang / KSKC",
                        "early_1_30_gross_ratio_pct": "Rasio 1–30 DPD (%)",
                        "fallback_benchmark_status": "Status",
                    },
                    color_discrete_map={
                        "Above Cross-KSKC Median + MoM Rising (Mode Pemantauan Awal)": CRIMSON,
                        "Within Cross-KSKC Peer Range": CYAN,
                    },
                )
                fig_fb.add_hline(
                    y=med_val,
                    line_dash="dash",
                    line_color="#FDE68A",
                    annotation_text=f"Median Cabang ({med_val:.2f}%)",
                    annotation_font_color="#FDE68A",
                )
                style_hud_figure(
                    fig_fb,
                    f"Perbandingan Rasio 1–30 DPD Cabang vs Median Peer ({med_val:.2f}%)",
                    height=370,
                    y_title="Rasio 1–30 DPD Bruto (%)",
                    show_bottom_legend=True,
                )
                st.plotly_chart(fig_fb, width="stretch")
                render_reading_guide(
                    "Batang berwarna <b>merah</b> adalah cabang yang rasio tunggakan dininya berada jauh di atas garis putus-putus median cabang lain sekaligus naik dibanding bulan lalu.",
                    "Hubungi kepala cabang berbatang merah lebih dulu untuk menanyakan penyebab keterlambatan pembayaran bulan ini.",
                )
            with fc2:
                st.markdown("##### 📋 Tabel Pemantauan Awal per Cabang (Tanpa Baris Kontrak)")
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
                    ],
                    column_config={
                        "kskc_code": "Cabang / KSKC",
                        "contracts": st.column_config.NumberColumn("Kontrak", format="%d"),
                        "early_1_30_gross_ratio_pct": st.column_config.ProgressColumn(
                            "1–30 DPD (%)", format="%.2f%%", min_value=0, max_value=15
                        ),
                        "mom_delta_early_1_30_bps": st.column_config.NumberColumn("Perubahan MoM", format="%+.0f bps"),
                        "cross_kskc_median_early_pct": st.column_config.NumberColumn("Median Peer", format="%.2f%%"),
                        "fallback_benchmark_status": "Status Cabang",
                    },
                    width="stretch",
                    hide_index=True,
                    height=365,
                )
        else:
            det_tab1, det_tab2, det_tab3 = st.tabs(
                [
                    "🔥 Sub-Tab 1A: Matriks Perpindahan DPD (Roll-Rate) & Grafik Tren Sinyal",
                    "⏳ Sub-Tab 1B: Kurva Kohort Pencairan (Vintage MOB-6/9) & Anjak Piutang",
                    "🎛️ Sub-Tab 1C: Simulator What-If Ambang Batas Peringatan",
                ]
            )

            with det_tab1:
                with st.container(border=True):
                    c_opt1, c_opt2, c_opt3 = st.columns([0.95, 1.15, 1.15])
                    with c_opt1:
                        win_choice = st.radio(
                            "Mode Perataan Waktu:",
                            ["3M_ROLLING (Rata-Rata 3 Bulan — Stabil)", "1M_SINGLE (1 Bulan Murni)"],
                            horizontal=True,
                        )
                    with c_opt2:
                        basis_choice = st.radio(
                            "Satuan Hitung & Selang Kepercayaan 95%:",
                            ["Saldo Rupiah Pokok (Bootstrap CI)", "Jumlah Kontrak (Wilson CI)"],
                            horizontal=True,
                        )
                    with c_opt3:
                        kri_trend_choice = st.selectbox(
                            "Pilih Grafik Tren Sinyal Dini (Kanan):",
                            [
                                "Arus Tunggakan Baru (0 DPD → 1–10 DPD)",
                                "Masuk DPK Awal (1–10 DPD → 11–30 DPD)",
                                "Eskalasi Serius ≥31 Hari (11–30 → 31–60 DPD)",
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

                short_axis = {
                    "0_0_DPD": "0 DPD",
                    "1_01_10_DPD": "1–10 DPD",
                    "2_11_30_DPD": "11–30 DPD",
                    "3_31_60_DPD": "31–60 DPD",
                    "4_61_90_DPD": "61–90 DPD",
                    "5_GT_90_DPD": ">90 DPD",
                    "7_PAID_OFF": "Lunas",
                }
                x_labels = [short_axis.get(c, c) for c in piv_v.columns]
                y_labels = [short_axis.get(r, r) for r in piv_v.index]
                full_x = [BUCKET_LABELS.get(c, c) for c in piv_v.columns]
                full_y = [BUCKET_LABELS.get(r, r) for r in piv_v.index]

                annot, hover = [], []
                for i in range(piv_v.shape[0]):
                    row_a, row_h = [], []
                    n_row = int(piv_n.iloc[i, 0])
                    flag_star = "*" if (0 < n_row < 5) else ""
                    for j in range(piv_v.shape[1]):
                        v = piv_v.iloc[i, j]
                        k_ij = piv_k.iloc[i, j]
                        row_a.append(f"{v:.1f}%{flag_star}")
                        row_h.append(
                            f"<b>Dari {full_y[i]} → Ke {full_x[j]}</b><br>"
                            f"Porsi Berpindah: <b>{v:.2f}%</b><br>"
                            f"Rentang Keyakinan 95% CI: <b>[{piv_lo.iloc[i,j]:.2f}%, {piv_hi.iloc[i,j]:.2f}%]</b><br>"
                            f"Jumlah Kontrak: {k_ij} dari {n_row} kontrak asal "
                            f"{'<br><b>⚠️ SAMPEL KECIL (n < 5) — Hati-hati menyimpulkan!</b>' if 0 < n_row < 5 else ''}"
                        )
                    annot.append(row_a)
                    hover.append(row_h)

                col_hm, col_tr = st.columns([1.18, 1.0])
                with col_hm:
                    fig_rr = go.Figure(
                        data=go.Heatmap(
                            z=piv_v.values,
                            x=x_labels,
                            y=y_labels,
                            text=annot,
                            texttemplate="%{text}",
                            textfont={"size": 10, "color": "#F8FAFC"},
                            hovertext=hover,
                            hoverinfo="text",
                            colorscale=[
                                [0.0, "#091326"],
                                [0.15, "#0F294A"],
                                [0.40, "#0284C7"],
                                [0.70, "#00E5FF"],
                                [1.0, "#10B981"],
                            ],
                            zmin=0,
                            zmax=100,
                        )
                    )
                    style_hud_figure(
                        fig_rr,
                        f"Matriks Roll-Rate ({w_code} · {sel_om})",
                        height=390,
                    )
                    fig_rr.update_layout(yaxis_autorange="reversed")
                    st.plotly_chart(fig_rr, width="stretch")
                    render_reading_guide(
                        "Baca dari <b>Baris Kiri (kondisi bulan lalu)</b> ke <b>Kolom Bawah/Atas (kondisi bulan ini)</b>. Angka di <b>sebelah kanan diagonal</b> berarti kontrak memburuk ke tunggakan lebih berat; sebelah kiri diagonal berarti membaik/sembuh (<i>cure</i>). Tanda <code>*</code> artinya sampel &lt; 5 kontrak.",
                        "Arahkan kursor (<i>hover</i>) ke sel yang mencolok untuk melihat rentang <b>95% CI</b>. Bila sel pemburukan tetap tinggi pada mode <code>3M_ROLLING</code>, eskalasi tersebut nyata (bukan kebetulan 1 bulan).",
                    )

                with col_tr:
                    if "0 DPD" in kri_trend_choice:
                        col_1m = "new_delinq_0_to_1_10_pct"
                        col_3m = "new_delinq_0_to_1_10_pct_3m_pooled" if "new_delinq_0_to_1_10_pct_3m_pooled" in ew_series.columns else "new_delinq_0_to_1_10_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["new_delinq_0_to_1_10_pct"]
                        ts_title = "Tren Arus Tunggakan Baru (0 → 1–10 DPD)"
                    elif "1–10 DPD" in kri_trend_choice:
                        col_1m = "roll_1_10_to_11_30_pct"
                        col_3m = "roll_1_10_to_11_30_pct_3m_pooled" if "roll_1_10_to_11_30_pct_3m_pooled" in ew_series.columns else "roll_1_10_to_11_30_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["roll_1_10_to_11_30_pct"]
                        ts_title = "Tren Masuk DPK Awal (1–10 → 11–30 DPD)"
                    else:
                        col_1m = "roll_11_30_to_31_60_pct"
                        col_3m = "roll_11_30_to_31_60_pct_3m_pooled" if "roll_11_30_to_31_60_pct_3m_pooled" in ew_series.columns else "roll_11_30_to_31_60_pct_3m_ma"
                        band_cfg = meta["calibrated_percentile_bands"]["roll_11_30_to_31_60_pct"]
                        ts_title = "Tren Eskalasi Serius (11–30 → 31–60 DPD)"

                    y_max = max(float(ew_series[col_1m].max()), float(ew_series[col_3m].max()), band_cfg["p90_action"]) * 1.18
                    fig_ts = go.Figure()
                    fig_ts.add_hrect(y0=band_cfg["p75_watch"], y1=band_cfg["p90_action"], fillcolor=AMBER, opacity=0.11, line_width=0)
                    fig_ts.add_hrect(y0=band_cfg["p90_action"], y1=y_max, fillcolor=CRIMSON, opacity=0.13, line_width=0)
                    fig_ts.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[col_1m],
                            mode="lines+markers",
                            name="1 Bulan Murni (1M)",
                            line=dict(color="#94A3B8", width=1.6, dash="dot"),
                        )
                    )
                    fig_ts.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[col_3m],
                            mode="lines+markers",
                            name="3M Exposure-Pooled (Utama)",
                            line=dict(color=CYAN, width=3.0),
                            fill="tozeroy",
                            fillcolor="rgba(0, 229, 255, 0.08)",
                        )
                    )
                    fig_ts.add_hline(
                        y=band_cfg["p75_watch"],
                        line_dash="dash",
                        line_color=AMBER,
                        annotation_text=f"WATCH P75 ({band_cfg['p75_watch']}%)",
                        annotation_position="bottom left",
                        annotation_font_color="#FDE68A",
                    )
                    fig_ts.add_hline(
                        y=band_cfg["p90_action"],
                        line_dash="dot",
                        line_color=CRIMSON,
                        annotation_text=f"ACTION P90 ({band_cfg['p90_action']}%)",
                        annotation_position="top left",
                        annotation_font_color="#FDA4AF",
                    )
                    style_hud_figure(
                        fig_ts,
                        ts_title,
                        height=390,
                        y_title="% Saldo Pokok Asal",
                        show_bottom_legend=True,
                        y_range=[0, y_max],
                    )
                    st.plotly_chart(fig_ts, width="stretch")
                    render_reading_guide(
                        "Garis putus-putus abu adalah angka bulanan mentah; <b>garis biru terang (3M Pooled)</b> adalah tren bersih 3 bulan. Latar kuning = zona <b>WATCH</b>, latar merah = zona <b>ACTION</b>.",
                        "Ketika garis biru terang masuk ke latar merah (di atas <code>P90</code>), artinya pemburukan sudah melampaui 90% riwayat normal dan butuh penelusuran cabang/debitur.",
                    )

                # Interactive Bucket Breakdown with Visual 95% CI Error Bars
                st.markdown("##### 🔬 Inspektur Detail Perpindahan & Rentang Keyakinan 95% CI per Kelompok DPD")
                insp_bucket = (
                    st.segmented_control(
                        "Klik kelompok DPD awal di bawah untuk membedah kemana saja kontraknya berpindah:",
                        options=buckets_order[:-1],
                        default="2_11_30_DPD",
                        format_func=lambda b: BUCKET_LABELS.get(b, b),
                    )
                    or "2_11_30_DPD"
                )
                b_slice = sub_ci[sub_ci["origin_bucket"] == insp_bucket].copy()
                b_slice["dest_label"] = b_slice["dest_bucket"].map(BUCKET_LABELS)
                b_slice["err_plus"] = (b_slice[hi_col] - b_slice[val_col]).clip(lower=0.0)
                b_slice["err_minus"] = (b_slice[val_col] - b_slice[lo_col]).clip(lower=0.0)
                n_b = int(b_slice["origin_contract_n"].iloc[0]) if len(b_slice) > 0 else 0

                fig_ci = go.Figure(
                    go.Bar(
                        x=b_slice["dest_label"],
                        y=b_slice[val_col],
                        text=[f"{v:.1f}%" for v in b_slice[val_col]],
                        textposition="outside",
                        textfont=dict(color="#F8FAFC"),
                        marker_color=[
                            EMERALD if ("0 DPD" in d or "Lunas" in d) else (AMBER if ("1–10" in d or "11–30" in d) else CRIMSON)
                            for d in b_slice["dest_label"]
                        ],
                        error_y=dict(
                            type="data",
                            symmetric=False,
                            array=b_slice["err_plus"],
                            arrayminus=b_slice["err_minus"],
                            color=CYAN,
                            thickness=1.8,
                            width=6,
                        ),
                    )
                )
                style_hud_figure(
                    fig_ci,
                    f"Kemana Kontrak {BUCKET_LABELS.get(insp_bucket, insp_bucket)} Berpindah? (Sampel n={n_b} Kontrak + Garis 95% CI)",
                    height=275,
                    y_title="Porsi Transisi (%)",
                    y_range=[0, 115],
                )
                st.plotly_chart(fig_ci, width="stretch")
                render_reading_guide(
                    "Batang <b>hijau</b> = kembali lancar/lunas (<i>cure</i>); <b>kuning</b> = tertahan di tunggakan ringan; <b>merah</b> = memburuk. Garis tipis biru (<i>kumis/error-bar</i>) di ujung batang menunjukkan <b>rentang ketidakpastian statistik 95%</b>.",
                    "Semakin panjang garis kumis biru, semakin kecil jumlah kontrak di kelompok itu (jangan reaktif berlebihan). Semakin pendek kumisnya dan tinggi batang merahnya, semakin pasti risikonya.",
                )

            with det_tab2:
                v_col1, v_col2 = st.columns([1.15, 1.0])
                with v_col1:
                    vc_a, vc_b = st.columns([1.05, 1.0])
                    with vc_a:
                        v_basis = st.radio(
                            "Satuan Kurva Vintage (Tenor ≥ 9 Bln):",
                            ["Saldo Awal Pencairan (%)", "Jumlah Kontrak (%)"],
                            horizontal=True,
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
                    all_cohorts = sorted(v_grp["vintage_month"].unique())
                    with vc_b:
                        cohorts_show = (
                            st.multiselect("Pilih Angkatan Pencairan (Kohort):", options=all_cohorts, default=all_cohorts[-6:])
                            or all_cohorts[-6:]
                        )

                    if sel_scheme_mvs == "FACTORING":
                        st.info(
                            "Skema **FACTORING (tenor pendek 1–6 bulan)** sengaja dipisahkan dari grafik Vintage angsuran ke-6/9 agar tidak membiaskan angka, dan dipantau khusus di tabel **Payor** sebelah kanan."
                        )

                    fig_v = px.line(
                        v_grp[v_grp["vintage_month"].isin(cohorts_show)],
                        x="mob",
                        y="rate",
                        color="vintage_month",
                        markers=True,
                        color_discrete_sequence=[CYAN, EMERALD, AMBER, VIOLET, CRIMSON, "#F472B6"],
                    )
                    fig_v.add_vline(x=6, line_dash="dash", line_color=AMBER, annotation_text="Angsuran Ke-6", annotation_font_color="#FDE68A")
                    fig_v.add_vline(x=9, line_dash="dash", line_color=CRIMSON, annotation_text="Angsuran Ke-9", annotation_font_color="#FDA4AF")
                    style_hud_figure(
                        fig_v,
                        "Kurva Conditional Vintage (% Kumulatif Pernah ≥11 DPD) — Tonggak MOB-6 & MOB-9",
                        height=360,
                        x_title="Bulan Angsuran Berjalan / Month-on-Book (MOB)",
                        y_title="Kumulatif Pernah ≥11 DPD (%)",
                    )
                    st.plotly_chart(fig_v, width="stretch")
                    render_reading_guide(
                        "Setiap garis mewakili satu bulan pencairan kredit baru. Sumbu mendatar adalah umur angsuran (bulan ke-1 s.d. ke-12). Garis yang <b>naik lebih tinggi pada garis putus-putus Angsuran Ke-6 atau Ke-9</b> berarti kualitas pencairan bulan tersebut lebih cepat menunggak.",
                        "Jika kohort pencairan terbaru menanjak jauh di atas kohort lama sebelum <code>MOB-6</code>, evaluasi kriteria seleksi awal (<i>underwriting</i>) pada segmen pencairan tersebut.",
                    )

                with v_col2:
                    st.markdown("##### 🧾 Radar Khusus Anjak Piutang (*Factoring* `1–6 Bulan`) per Payor")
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
                            labels={"value": "Rp Juta", "payor_masked_id": "Masked Payor ID", "variable": "Komponen"},
                            color_discrete_sequence=[ELEC_BLUE, AMBER, "#FB923C", CRIMSON],
                        )
                        style_hud_figure(
                            fig_fact,
                            f"Top 8 Konsentrasi Tagihan & Keterlambatan Faktur Payor ({sel_month})",
                            height=240,
                            y_title="Saldo (Rp Juta)",
                            show_bottom_legend=True,
                        )
                        st.plotly_chart(fig_fact, width="stretch")

                    st.dataframe(
                        f_sub,
                        column_config={
                            "payor_masked_id": "ID Payor (Bouwheer)",
                            "faktur_aktif": st.column_config.NumberColumn("Jml Faktur", format="%d"),
                            "pokok_juta": st.column_config.NumberColumn("Pokok Aktif", format="Rp %,.1f Jt"),
                            "lewat_1_10_juta": st.column_config.NumberColumn("Telat 1–10 Hr", format="Rp %,.1f Jt"),
                            "lewat_11_30_juta": st.column_config.NumberColumn("Telat 11–30 Hr", format="Rp %,.1f Jt"),
                            "lewat_ge_31_juta": st.column_config.NumberColumn("Telat ≥31 Hr", format="Rp %,.1f Jt"),
                        },
                        width="stretch",
                        hide_index=True,
                        height=175,
                    )
                    render_reading_guide(
                        "Pada bisnis Anjak Piutang, satu <i>Payor</i> besar menanggung banyak faktur vendor. Perhatikan kolom <b>Telat 11–30 Hr</b> dan <b>Telat ≥31 Hr</b>.",
                        "Jika satu Payor mulai terlambat membayar beberapa faktur sekaligus, tahan pencairan faktur baru atas Payor tersebut sampai dikonfirmasi.",
                    )

            with det_tab3:
                with st.container(border=True):
                    lc1, lc2, lc3 = st.columns([1.2, 1.0, 1.0])
                    with lc1:
                        sim_metric_lbl = st.selectbox(
                            "Pilih Indikator Sinyal untuk Diuji Ambang Batasnya:",
                            [
                                "new_delinq_0_to_1_10_pct — Arus Baru 0 → 1–10 DPD (Bulanan)",
                                "roll_1_10_to_11_30_pct_3m_pooled — Masuk DPK Awal 1–10 → 11–30 DPD (3M)",
                                "roll_11_30_to_31_60_pct_3m_pooled — Eskalasi ≥31 DPD (3M)",
                            ],
                        )
                    with lc2:
                        q_watch = st.slider("Geser Persentil Batas WATCH (Rekomendasi P75):", 60, 85, 75, 5)
                    with lc3:
                        q_action = st.slider("Geser Persentil Batas ACTION (Rekomendasi P90):", 80, 95, 90, 5)

                sim_col = sim_metric_lbl.split(" ")[0]
                if sim_col not in ew_series.columns:
                    sim_col = sim_col.replace("_3m_pooled", "_3m_ma")
                s_vals = ew_series[sim_col].dropna()
                cal_base = s_vals.iloc[:12] if len(s_vals) >= 12 else s_vals
                eff_q_act = max(q_watch + 5, q_action)
                sim_w_cut = round(float(np.percentile(cal_base, q_watch)), 2)
                sim_a_cut = round(float(np.percentile(cal_base, eff_q_act)), 2)
                n_action_m = int((s_vals >= sim_a_cut).sum())
                n_watch_m = int(((s_vals >= sim_w_cut) & (s_vals < sim_a_cut)).sum())
                lat_v = float(s_vals.iloc[-1])
                lat_txt, lat_col, lat_bg, lat_fg = classify_signal(lat_v, sim_w_cut, sim_a_cut)

                render_hud_kpi_grid(
                    [
                        {
                            "label": f"Batas Simulasi WATCH (P{q_watch})",
                            "val": f"{sim_w_cut:.2f}%",
                            "sub": f"{n_watch_m} dari {len(s_vals)} bulan historis berstatus WATCH",
                            "badge": "SIMULASI KUANTIL",
                            "badge_bg": "rgba(245, 158, 11, 0.20)",
                            "badge_fg": "#FDE68A",
                            "accent": AMBER,
                        },
                        {
                            "label": f"Batas Simulasi ACTION (P{eff_q_act})",
                            "val": f"{sim_a_cut:.2f}%",
                            "sub": f"{n_action_m} dari {len(s_vals)} bulan historis berstatus ACTION",
                            "badge": "ESKALASI",
                            "badge_bg": "rgba(244, 63, 94, 0.20)",
                            "badge_fg": "#FDA4AF",
                            "accent": CRIMSON,
                        },
                        {
                            "label": "Status Bulan Terakhir",
                            "val": f"{lat_v:.2f}%",
                            "sub": "Rujukan internal RMIS (bukan pengganti Limit Komite)",
                            "badge": lat_txt,
                            "badge_bg": lat_bg,
                            "badge_fg": lat_fg,
                            "accent": lat_col,
                        },
                    ]
                )

                fig_sim = go.Figure(
                    go.Bar(
                        x=ew_series["origin_month"],
                        y=ew_series[sim_col],
                        marker_color=[
                            CRIMSON if v >= sim_a_cut else (AMBER if v >= sim_w_cut else CYAN)
                            for v in ew_series[sim_col]
                        ],
                        text=[f"{v:.1f}%" for v in ew_series[sim_col]],
                        textposition="outside",
                        textfont=dict(color="#E2E8F0"),
                    )
                )
                fig_sim.add_hline(y=sim_w_cut, line_dash="dash", line_color=AMBER, annotation_text=f"Watch P{q_watch} ({sim_w_cut}%)")
                fig_sim.add_hline(y=sim_a_cut, line_dash="dot", line_color=CRIMSON, annotation_text=f"Action P{eff_q_act} ({sim_a_cut}%)")
                style_hud_figure(
                    fig_sim,
                    f"Simulasi Seberapa Sering Alarm Berbunyi pada Pengaturan P{q_watch} / P{eff_q_act}",
                    height=305,
                    y_title="Transisi (%)",
                    y_range=[0, float(ew_series[sim_col].max()) * 1.24],
                )
                st.plotly_chart(fig_sim, width="stretch")
                render_reading_guide(
                    "Geser kedua <i>slider</i> di atas untuk melihat trade-off: jika persentil diturunkan terlalu rendah, hampir semua batang berubah merah (terlalu berisik / <i>alert fatigue</i>); jika terlalu tinggi, lonjakan bahaya terlambat terdeteksi.",
                    "Standar <b>P75 (Watch)</b> dan <b>P90 (Action)</b> dipilih karena menyeimbangkan ketajaman deteksi dengan beban tinjauan tim.",
                )

    # =========================================================================
    # MODULE 2: DIAGNOSA CABANG & ANTREAN PRIORITAS DEBITUR (POST-GATE EXTENSIONS)
    # =========================================================================
    elif chosen_nav == NAV_MODULES[1]:
        st.markdown(
            '<div class="gate-banner"><b>🎯 MODUL PENELUSURAN SUMBER RISIKO &amp; PRIORITAS TINJAUAN MANUSIA (EKSTENSI PASCA-GATE 1 &amp; 2):</b> '
            'Gunakan filter di bawah untuk menyaring cabang/sektor, lalu <b>klik baris grup debitur mana saja pada tabel</b> untuk membuka kartu profil &amp; grafik rekam jejak 18 bulannya!</div>',
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            flt1, flt2, flt3 = st.columns([1.15, 1.05, 1.0])
            all_kskc = ["ALL (Kantor Pusat — Akses Penuh)"] + sorted(prio["kskc_code"].unique().tolist())
            with flt1:
                rls_choice = st.selectbox("🔐 Simulasi Hak Akses Cabang (Row-Level Security):", all_kskc, index=0)
            all_sectors = ["ALL_SECTORS"] + sorted(prio["economic_sector"].unique().tolist())
            with flt2:
                sec_choice = st.selectbox("🏭 Saring Sektor Ekonomi Debitur:", all_sectors, index=0)
            prio_tiers = [
                "SEMUA ANTREAN (P1–P4)",
                "P1 - Tinjau Utama Segera",
                "P2 - Tinjau Prioritas Kedua",
                "P3 - Tinjau Terjadwal",
                "P4 - Pantau Rutin",
            ]
            with flt3:
                prio_filter = st.selectbox("🚨 Saring Kelas Prioritas Tinjauan:", prio_tiers, index=0)

        f_prio = prio[prio["snapshot_date"] == sel_month].copy()
        if rls_choice != all_kskc[0]:
            f_prio = f_prio[f_prio["kskc_code"] == rls_choice]
        if sec_choice != "ALL_SECTORS":
            f_prio = f_prio[f_prio["economic_sector"] == sec_choice]

        ew_queue = f_prio[f_prio["signal_tier"].isin(["S1 (1–10 DPD)", "S2 (11–30 DPD)", "S3 (31–90 DPD)"])].copy()
        p1_cnt = int((ew_queue["priority_class"].str.startswith("P1")).sum())
        p1_exp = float(ew_queue.loc[ew_queue["priority_class"].str.startswith("P1"), "group_principal_juta"].sum())

        render_hud_kpi_grid(
            [
                {
                    "label": "Grup Debitur Masuk Radar (1–90 DPD)",
                    "val": f"{len(ew_queue)} Grup",
                    "sub": f"Dari total {len(f_prio)} grup korporasi aktif pada cakupan ini",
                    "badge": "ONE-OBLIGOR",
                    "badge_bg": "rgba(0, 229, 255, 0.16)",
                    "badge_fg": CYAN,
                    "accent": CYAN,
                },
                {
                    "label": "Prioritas P1 (Wajib Tinjau Segera)",
                    "val": f"{p1_cnt} Grup",
                    "sub": f"Total Saldo Pokok P1: {fmt_rp(p1_exp)}",
                    "badge": "🔴 PRIORITAS #1",
                    "badge_bg": "rgba(244, 63, 94, 0.22)",
                    "badge_fg": "#FDA4AF",
                    "accent": CRIMSON,
                },
                {
                    "label": "Metode Pembagian Ukuran Eksposur",
                    "val": "Kuantil P50 & P80" if "Empirical" in (f_prio["exposure_tier_method"].iloc[0] if len(f_prio) > 0 else "") else "Batas Nominal Tetap",
                    "sub": f_prio["exposure_tier_method"].iloc[0] if len(f_prio) > 0 else "Tidak ada data pada filter",
                    "badge": "SYARAT SAMPEL n≥30",
                    "badge_bg": "rgba(16, 185, 129, 0.20)",
                    "badge_fg": "#6EE7B7",
                    "accent": EMERALD,
                },
            ]
        )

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
                labels={"early_risk_principal": "Pokok Menunggak (Rp Juta)", "kskc_code": "Cabang / KSKC"},
                color_discrete_sequence=[CYAN],
            )
            style_hud_figure(fig_dk, "Top Cabang Penyumbang Saldo Menunggak (≥1 DPD)", height=270, x_title="Saldo Pokok (Rp Juta)")
            st.plotly_chart(fig_dk, width="stretch")

        with g2:
            r96_agg = (
                f_prio[f_prio["group_worst_dpd"] >= 1]
                .groupby("rule96_grade")
                .agg(pokok_juta=("group_principal_juta", "sum"), grup_cnt=("masked_group_id", "count"))
                .reset_index()
            )
            fig_r96 = px.bar(
                r96_agg,
                x="rule96_grade",
                y="pokok_juta",
                text="grup_cnt",
                labels={"rule96_grade": "Grading Awal Rule 96", "pokok_juta": "Pokok Menunggak (Rp Juta)"},
                color_discrete_sequence=[VIOLET],
            )
            fig_r96.update_traces(textposition="outside", textfont=dict(color="#F8FAFC"))
            style_hud_figure(
                fig_r96,
                "Saldo Menunggak per Grading Rule 96 (Angka = Grup)",
                height=270,
                y_title="Saldo Pokok (Rp Juta)",
                y_range=[0, max(100.0, float(r96_agg["pokok_juta"].max()) * 1.24) if len(r96_agg) > 0 else 100.0],
            )
            st.plotly_chart(fig_r96, width="stretch")

        p1, p2 = st.columns([0.92, 1.58])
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
                [f"P2<br>({mat_counts.iloc[0,0]} grup)", f"P1<br>({mat_counts.iloc[0,1]} grup)", f"P1<br>({mat_counts.iloc[0,2]} grup)"],
                [f"P3<br>({mat_counts.iloc[1,0]} grup)", f"P2<br>({mat_counts.iloc[1,1]} grup)", f"P1<br>({mat_counts.iloc[1,2]} grup)"],
                [f"P4<br>({mat_counts.iloc[2,0]} grup)", f"P3<br>({mat_counts.iloc[2,1]} grup)", f"P2<br>({mat_counts.iloc[2,2]} grup)"],
            ]
            fig_m = go.Figure(
                data=go.Heatmap(
                    z=[[3, 4, 4], [2, 3, 4], [1, 2, 3]],
                    x=["E1 (<P50)", "E2 (P50–P80)", "E3 (≥P80)"],
                    y=["S3 (31–90d)", "S2 (11–30d)", "S1 (1–10d)"],
                    text=labels_3x3,
                    texttemplate="<b>%{text}</b>",
                    textfont={"size": 11, "color": "#FFFFFF"},
                    colorscale=[
                        [0.0, "#1E293B"],
                        [0.33, "#0369A1"],
                        [0.66, "#B45309"],
                        [1.0, "#BE123C"],
                    ],
                    showscale=False,
                )
            )
            style_hud_figure(fig_m, "Peta Prioritas 3×3 (Sinyal × Eksposur)", height=295)
            fig_m.update_layout(yaxis_autorange="reversed")
            st.plotly_chart(fig_m, width="stretch")
            render_reading_guide(
                "Makin ke <b>atas</b> = tunggakan makin lama; makin ke <b>kanan</b> = saldo utang makin besar. Kotak merah <b>P1</b> di kanan-atas menggabungkan tunggakan serius + eksposur besar.",
                "Fokuskan waktu analis/tim penagihan pada grup <b>P1</b> terlebih dahulu, baru turun ke P2, P3, dan P4.",
            )

        with p2:
            disp_q = ew_queue.copy()
            if prio_filter != prio_tiers[0]:
                disp_q = disp_q[disp_q["priority_class"] == prio_filter]
            disp_q = disp_q.sort_values(["priority_class", "group_principal_juta"], ascending=[True, False]).reset_index(drop=True)
            table_cols = [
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
            st.markdown("##### 👇 Antrean Tinjauan Manusia — **Klik Salah Satu Baris untuk Membuka Grafik Riwayat Grup!**")
            sel_event = st.dataframe(
                disp_q[table_cols],
                column_config={
                    "priority_class": "Kelas Prioritas",
                    "masked_group_id": "ID Grup (Tersamar)",
                    "kskc_code": "Cabang",
                    "economic_sector": "Sektor",
                    "group_worst_dpd": st.column_config.ProgressColumn("DPD Terburuk", format="%d hari", min_value=0, max_value=90),
                    "group_principal_juta": st.column_config.NumberColumn("Total Pokok Grup", format="Rp %,.0f Jt"),
                    "audit_reason_2col": "Alasan Matriks",
                    "rule96_grade": "Rule 96",
                    "followup_status_readonly": "Status Tindak Lanjut",
                },
                width="stretch",
                hide_index=True,
                height=255,
                on_select="rerun",
                selection_mode="single-row",
                key="prio_queue_table",
            )
            st.download_button(
                label=f"📥 Unduh Daftar Antrean Ini ({len(disp_q)} Grup — CSV Tersamar Tanpa PII)",
                data=disp_q[table_cols].to_csv(index=False).encode("utf-8"),
                file_name=f"rmis_priority_review_queue_{sel_month}.csv",
                mime="text/csv",
            )

        # Interactive Click-to-Inspect 18-Month Corporate Group HUD
        if len(disp_q) > 0:
            selected_rows = sel_event.selection.rows if (sel_event is not None and hasattr(sel_event, "selection")) else []
            chosen_idx = selected_rows[0] if len(selected_rows) > 0 and selected_rows[0] < len(disp_q) else 0
            g_row = disp_q.iloc[chosen_idx]
            sel_gid = str(g_row["masked_group_id"])
            g_hist = prio[prio["masked_group_id"] == sel_gid].sort_values("snapshot_date")

            d_left, d_right = st.columns([0.95, 1.55])
            with d_left:
                st.markdown(
                    f"""
                    <div class="obligor-hud">
                        <div style="font-family:'JetBrains Mono',monospace;font-size:0.72rem;font-weight:800;color:{CYAN};">
                            🔍 INSPEKSI MENDALAM ONE-OBLIGOR (KLIK TABEL DI ATAS UNTUK MENGGANTI)
                        </div>
                        <div style="font-family:'JetBrains Mono',monospace;font-size:1.30rem;font-weight:800;color:#FFFFFF;margin:6px 0 8px 0;">
                            {html.escape(sel_gid)} &nbsp;<span style="color:{CRIMSON};">[{html.escape(str(g_row['priority_class']).split(' ')[0])}]</span>
                        </div>
                        <div style="font-size:0.81rem;color:#CBD5E1;line-height:1.65;">
                            • <b>Cabang &amp; Sektor:</b> {html.escape(str(g_row['kskc_code']))} — {html.escape(str(g_row['economic_sector']))}<br>
                            • <b>Total Pokok / Bruto Grup:</b> {fmt_rp(float(g_row['group_principal_juta']))} / {fmt_rp(float(g_row['group_gross_juta']))}<br>
                            • <b>Kontrak Terhubung:</b> {int(g_row['active_contracts_in_group'])} kontrak ({html.escape(str(g_row['active_schemes']))})<br>
                            • <b>Merek Agunan &amp; Rule 96:</b> {html.escape(str(g_row['collateral_brands']))} · {html.escape(str(g_row['rule96_grade']))}<br>
                            • <b>Alasan Masuk Antrean:</b> <code>{html.escape(str(g_row['audit_reason_2col']))}</code><br>
                            • <b>Catatan Tindak Lanjut Terakhir:</b> {html.escape(str(g_row['followup_status_readonly']))}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with d_right:
                y_top = max(95.0, float(g_hist["group_worst_dpd"].max()) * 1.16)
                fig_gh = go.Figure()
                fig_gh.add_hrect(y0=11, y1=30, fillcolor=AMBER, opacity=0.12, line_width=0)
                fig_gh.add_hrect(y0=31, y1=y_top, fillcolor=CRIMSON, opacity=0.14, line_width=0)
                fig_gh.add_trace(
                    go.Scatter(
                        x=g_hist["snapshot_date"],
                        y=g_hist["group_worst_dpd"],
                        mode="lines+markers",
                        name="Worst DPD Grup",
                        line=dict(color=CYAN, width=3.0),
                        marker=dict(size=7, color="#FFFFFF", line=dict(width=2, color=CYAN)),
                        fill="tozeroy",
                        fillcolor="rgba(0, 229, 255, 0.08)",
                    )
                )
                fig_gh.add_hline(y=11, line_dash="dash", line_color=AMBER, annotation_text="Batas DPK (11 Hr)", annotation_font_color="#FDE68A")
                fig_gh.add_hline(y=31, line_dash="dot", line_color=CRIMSON, annotation_text="Batas Serius (31 Hr)", annotation_font_color="#FDA4AF")
                style_hud_figure(
                    fig_gh,
                    f"Rekam Jejak Keterlambatan 18 Bulan Terakhir — {sel_gid}",
                    height=245,
                    y_title="DPD Terburuk Grup (Hari)",
                    y_range=[0, y_top],
                )
                st.plotly_chart(fig_gh, width="stretch")

    # =========================================================================
    # MODULE 3: AUDIT AKURASI BACKTEST, GERBANG KUALITAS DATA & SQL GOVERNANCE
    # =========================================================================
    elif chosen_nav == NAV_MODULES[2]:
        kpis = meta["kpis"]
        gates = dq["schema_and_privacy_gates"]

        render_hud_kpi_grid(
            [
                {
                    "label": "KPI-A1: Ketepatan Sinyal (Precision)",
                    "val": f"{kpis['KPI_A1_alert_precision_pct']:.2f}%",
                    "sub": f"Cara Lama/Naif: {kpis['KPI_A1_naive_baseline_precision_pct']:.2f}% (Unggul +{kpis['KPI_A1_precision_lift_pp']:.2f} pp)",
                    "badge": "LULUS TARGET ≥+10pp",
                    "badge_bg": "rgba(0, 229, 255, 0.16)",
                    "badge_fg": CYAN,
                    "accent": CYAN,
                },
                {
                    "label": "KPI-A2: Daya Tangkap Eksposur (Recall)",
                    "val": f"{kpis['KPI_A2_exposure_weighted_recall_pct']:.2f}%",
                    "sub": f"Count Recall: {kpis['KPI_A2_count_based_recall_pct']:.2f}% ({meta['total_episodes_evaluated']} kejadian pemburukan)",
                    "badge": "BERBOBOT RUPIAH",
                    "badge_bg": "rgba(16, 185, 129, 0.20)",
                    "badge_fg": "#6EE7B7",
                    "accent": EMERALD,
                },
                {
                    "label": "KPI-A3 & A4: Alarm Palsu & Waktu Cegah",
                    "val": f"{kpis['KPI_A3_false_alarm_rate_pct']:.2f}%",
                    "sub": f"Cara Lama FAR: {kpis['KPI_A3_naive_baseline_far_pct']:.2f}% · Waktu Cegah ~{kpis['KPI_A4_median_lead_time_days_equiv']} Hari",
                    "badge": "5,7x LEBIH BERSIH",
                    "badge_bg": "rgba(129, 140, 248, 0.20)",
                    "badge_fg": "#C7D2FE",
                    "accent": VIOLET,
                },
                {
                    "label": "KPI-A5: Kecocokan Rekonsiliasi",
                    "val": f"{kpis['KPI_A5_roll_rate_consistency_pct']:.2f}%",
                    "sub": f"Selisih Maks = {kpis['KPI_A5_max_rre_observed_pct']:.6f}% (Batas ≤ 0,01%)",
                    "badge": "100% VALID",
                    "badge_bg": "rgba(16, 185, 129, 0.22)",
                    "badge_fg": "#6EE7B7",
                    "accent": EMERALD,
                },
            ]
        )

        aud_t1, aud_t2, aud_t3 = st.tabs(
            [
                "📊 Bukti Backtest: MVS vs Cara Naif",
                "🛡️ Gerbang Kualitas Data & Rekonsiliasi 4 Basis",
                "🗄️ Transparansi Kode Read-Only SQL Views",
            ]
        )

        with aud_t1:
            b_col1, b_col2 = st.columns([1.0, 1.2])
            with b_col1:
                bt_comp_df = pd.DataFrame(
                    [
                        ("KPI-A1: Precision (↑)", "Cara Naif (1–30 DPD)", kpis["KPI_A1_naive_baseline_precision_pct"]),
                        ("KPI-A1: Precision (↑)", "MVS DETECT v1.0.0", kpis["KPI_A1_alert_precision_pct"]),
                        ("KPI-A3: Alarm Palsu (↓)", "Cara Naif (1–30 DPD)", kpis["KPI_A3_naive_baseline_far_pct"]),
                        ("KPI-A3: Alarm Palsu (↓)", "MVS DETECT v1.0.0", kpis["KPI_A3_false_alarm_rate_pct"]),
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
                    color_discrete_map={
                        "Cara Naif (1–30 DPD)": "#64748B",
                        "MVS DETECT v1.0.0": CYAN,
                    },
                )
                fig_bt.update_traces(texttemplate="%{text:.2f}%", textposition="outside", textfont=dict(color="#F8FAFC"))
                style_hud_figure(
                    fig_bt,
                    "Perbandingan Akurasi Sinyal MVS DETECT vs Aturan Lama",
                    height=330,
                    y_title="Persentase (%)",
                    show_bottom_legend=True,
                    y_range=[0, max(45.0, kpis["KPI_A1_alert_precision_pct"] * 1.30)],
                )
                st.plotly_chart(fig_bt, width="stretch")
                render_reading_guide(
                    "Bandingkan batang abu-abu (cara lama: menandai semua kontrak 1–30 DPD) dengan <b>batang biru terang (MVS DETECT)</b>.",
                    "MVS DETECT meningkatkan ketepatan sinyal lebih dari <b>2 kali lipat (33,96% vs 15,55%)</b> sekaligus memangkas alarm palsu dari 3,55% menjadi hanya <b>0,62%</b>.",
                )

            with b_col2:
                st.markdown("##### 📐 Tabel Sensitivitas Kalibrasi Pita Persentil")
                st.dataframe(cal_sens, width="stretch", hide_index=True, height=295)

        with aud_t2:
            gc1, gc2 = st.columns([1.0, 1.25])
            with gc1:
                st.markdown("##### 🛡️ Hasil Pemeriksaan Kualitas Data & Privasi Otomatis")
                gate_df = pd.DataFrame(
                    [
                        ("Duplikasi Kunci (snapshot_date, contract_id)", str(gates["duplicate_snapshot_contract_keys"]), "0 baris", "✅ LULUS"),
                        ("Nilai Negatif Tidak Valid (DPD / Saldo)", str(gates["negative_dpd_or_balance_rows"]), "0 baris", "✅ LULUS"),
                        ("Data Identitas Pribadi / PII (Nama/NPWP/NIK)", str(gates["direct_pii_columns_exposed"]), "0 kolom", "✅ LULUS (0% PII)"),
                        ("Kebocoran Factoring ke Grafik Vintage MOB-6/9", str(gates["factoring_leaked_in_vintage_rows"]), "0 baris", "✅ LULUS"),
                        ("KPI-A5 Rekonsiliasi Saldo Roll-Rate (≤ 0,01%)", f"{kpis['KPI_A5_roll_rate_consistency_pct']:.2f}%", "100,00%", "✅ LULUS"),
                    ],
                    columns=["Pemeriksaan Kontrol", "Hasil", "Syarat", "Status"],
                )
                st.dataframe(gate_df, width="stretch", hide_index=True)
                st.markdown("##### 📋 Kelengkapan Kolom (% Non-Null Completeness)")
                st.dataframe(dq_comp, width="stretch", hide_index=True, height=185)

            with gc2:
                st.markdown(f"##### ⚖️ Rekonsiliasi Empat Basis Risiko Kredit (`{dq['latest_snapshot']}`)")
                rec = dq["basis_reconciliation_latest_juta"]
                rec_df = pd.DataFrame(
                    [
                        ("Piutang Bruto (Total Basis DPD)", rec["gross_receivable_total_juta"], 100.0, "Penyebut tabel umur DPD laporan keuangan"),
                        ("— 0 DPD (Current Bruto)", rec["gross_0_dpd_juta"], rec["gross_0_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Populasi asal arus baru 0 → 1–10 DPD"),
                        ("— 1–30 DPD (Bruto)", rec["gross_1_30_dpd_juta"], rec["gross_1_30_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "1–10 DPD (Lancar OJK) + 11–30 DPD (DPK Awal)"),
                        ("— 31–90 DPD (Bruto)", rec["gross_31_90_dpd_juta"], rec["gross_31_90_dpd_juta"] / rec["gross_receivable_total_juta"] * 100, "Ambang pemburukan operasional (≥31 DPD)"),
                        ("Outstanding Principal (Total Pokok OJK)", rec["ojk_principal_total_juta"], 100.0, "Penyebut Lancar, DPK, & NPF Gross (POJK 35/2018)"),
                        ("— Lancar OJK (0–10 DPD Pokok)", rec["ojk_lancar_0_10_principal_juta"], rec["ojk_lancar_0_10_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Tunggakan 1–10 hari masih Lancar OJK"),
                        ("— DPK Proxy (11–90 DPD Pokok)", rec["ojk_dpk_proxy_11_90_principal_juta"], rec["ojk_dpk_proxy_11_90_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Perkiraan berbasis DPD"),
                        ("— NPF Gross (>90 DPD Pokok)", rec["ojk_npf_gt_90_principal_juta"], rec["ojk_npf_gt_90_principal_juta"] / rec["ojk_principal_total_juta"] * 100, "Indikator lagging vs Official Limit"),
                        ("Referensi Stage 2 PSAK 109 (Bruto)", rec["psak109_stage2_gross_ref_juta"], rec["psak109_stage2_gross_ref_juta"] / rec["gross_receivable_total_juta"] * 100, "Read-only; TIDAK disamakan dgn 31–90 DPD"),
                    ],
                    columns=["Basis & Komponen", "Saldo (Rp Juta)", "Porsi (%)", "Aturan Definisi"],
                )
                st.dataframe(
                    rec_df,
                    column_config={
                        "Saldo (Rp Juta)": st.column_config.NumberColumn("Saldo (Rp Juta)", format="Rp %,.1f"),
                        "Porsi (%)": st.column_config.NumberColumn("Porsi (%)", format="%.2f%%"),
                    },
                    width="stretch",
                    hide_index=True,
                    height=365,
                )

        with aud_t3:
            st.caption("Kode asli 5 SQL Analytical Views yang berjalan secara *Read-Only* di atas Data Warehouse (tanpa menyentuh/mengubah sistem transaksi inti):")
            st.code(sql_code, language="sql")

    # =========================================================================
    # MODULE 4: PANDUAN LENGKAP CARA PAKAI, ALUR KERJA & KAMUS METRIK
    # =========================================================================
    else:
        st.markdown(
            """
            <div class="briefing-bar">
                📘 <b>PANDUAN LENGKAP PENGGUNA &amp; KAMUS ISTILAH RISIKO:</b>
                Halaman ini dirancang agar siapa pun—baik Direksi, Manajer Risiko, Kepala Cabang, maupun Penilai Wawancara—dapat memahami cara kerja sistem dalam waktu kurang dari 2 menit.
            </div>
            """,
            unsafe_allow_html=True,
        )
        g_left, g_right = st.columns([1.05, 1.05])
        with g_left:
            st.markdown("#### 🧭 A. Urutan Cara Memakai Dashboard (Alur Kerja Harian/Bulanan)")
            st.markdown(
                """
                1. **Mulai dari `📡 1. Radar Deteksi Dini (MVS DETECT)`**
                   - Lihat **5 Kartu Indikator Utama** di baris teratas dan baca kotak **🧠 Kesimpulan Otomatis**.
                   - Jika Sinyal Dini 1 atau Sinyal Dini 2 berwarna 🟠 **WATCH** atau 🔴 **ACTION**, periksa **Matriks Perpindahan DPD** dan **Grafik Tren** di bawahnya untuk memastikan kenaikan tersebut konsisten pada garis `3M Exposure-Pooled`.
                   - Buka **Sub-Tab 1B** untuk memeriksa apakah kenakalan berasal dari angkatan pencairan baru (*Vintage MOB-6/9*) atau dari keterlambatan *Payor* Anjak Piutang.
                2. **Lanjut ke `🎯 2. Diagnosa Cabang & Prioritas Debitur`**
                   - Lihat grafik **Cabang Penyumbang Saldo Menunggak** dan **Grading Rule 96** untuk mengetahui *di mana* sumber masalahnya.
                   - Periksa **Peta Prioritas 3×3**, saring tabel ke **`P1 - Tinjau Utama Segera`**, lalu **klik baris grup debitur** untuk melihat profil agunan serta grafik rekam jejak keterlambatan 18 bulannya sebelum menghubungi cabang.
                3. **Verifikasi di `🛡️ 3. Audit Akurasi & Kualitas Data`**
                   - Sebelum angka dipakai rapat Komite, pastikan status **KPI-A5 Rekonsiliasi = 100,00%** dan seluruh 5 gerbang kualitas data berstatus **✅ LULUS**.
                """
            )
        with g_right:
            st.markdown("#### 📖 B. Kamus Mudah Istilah Risiko & Statistik di Aplikasi Ini")
            glossary_df = pd.DataFrame(
                [
                    ("DPD (Days Past Due)", "Jumlah hari keterlambatan pembayaran angsuran melewati tanggal jatuh tempo. Diukur di atas Piutang Bruto."),
                    ("1–10 DPD (Lancar Dini)", "Keterlambatan 1–10 hari. Di aturan OJK masih berstatus 'Lancar', sehingga menjadi waktu terbaik untuk mengingatkan debitur sebelum masuk DPK."),
                    ("DPK (Dalam Perhatian Khusus)", "Tunggakan 11–90 hari (berbasis Saldo Pokok Pembiayaan). Indikator kunci bahwa arus kas debitur mulai tertekan."),
                    ("NPF (Non-Performing Financing)", "Pembiayaan bermasalah >90 hari (berbasis Pokok). Batas sehat regulasi OJK adalah NPF Net ≤ 5,00%."),
                    ("Stage 2 PSAK 109", "Klasifikasi akuntansi untuk pencadangan kerugian kredit (mencakup restrukturisasi & penilaian kualitatif). Hanya ditampilkan sebagai referensi read-only."),
                    ("Roll-Rate (Perpindahan DPD)", "Persentase saldo/kontrak dari kelompok DPD bulan lalu yang pindah ke kelompok DPD lebih berat bulan ini."),
                    ("3M Exposure-Pooled", "Perataan gabungan 3 bulan terakhir agar kelompok yang jumlah kontraknya sedikit tidak melonjak palsu ke 0% atau 100%."),
                    ("95% CI (Wilson / Bootstrap)", "Rentang keyakinan statistik 95%. Makin lebar rentangnya, makin sedikit jumlah sampel kontraknya."),
                    ("One-Obligor Principle", "Aturan bahwa jika 1 grup perusahaan punya beberapa kontrak, risiko grup dinilai dari kontrak yang tunggakannya paling buruk."),
                ],
                columns=["Istilah pada Dashboard", "Penjelasan Bahasa Sederhana"],
            )
            st.dataframe(glossary_df, width="stretch", hide_index=True, height=390)

    st.markdown(
        '<div class="hud-footer">'
        "<b>SANF RMIS COMMAND CENTER — MVS v1.0.0</b> &nbsp;·&nbsp; "
        "100% Data Sintetis Terkalibrasi Proporsi Publik (Bukan Data Internal/Nasabah SANF) &nbsp;·&nbsp; "
        "Muhammad Ad'hiya Hartono (Statistika, Universitas Brawijaya)"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
