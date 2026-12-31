#!/usr/bin/env python3
"""
app_rmis_poc.py — AURA RMIS (Actionable Unified Risk Analytics) — SANF Case Study MVS v1.0.0
Features:
1. Role-Based Futuristic Login Portal separating the 2 Core Personas:
   - EXECUTIVE VIEW (Direksi, Komite Manajemen Risiko, Kepala Divisi — Strategic Portfolio Radar)
   - OPERATIONAL VIEW (Analis RMIS, Credit Review & Kepala Cabang KSKC with Row-Level Security)
2. Live Data Ingestion Studio (Upload Real/Custom CSV or Excel .xlsx with Automatic PII Shield,
   Column Alias Mapper, Currency Scale Normalizer, and In-Memory Statistical Recalculation)
3. Futuristic Cyber-FinTech HUD Theme, Animated Telemetry Boot Screen, & Per-Chart Reading Guides
4. Hidden Default Streamlit Top Toolbar (preserving floating '>>' sidebar expand control)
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
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import live_data_adapter as lda  # noqa: E402

TAB_DIR = ROOT / "tableau_extracts"
MVS_DIR = ROOT / "mvs_v1_release"
SQL_PATH = ROOT / "sql" / "rmis_analytical_views.sql"
SUMMARY_JSON = ROOT / "data" / "backtest_kpi_summary.json"
DQ_JSON = ROOT / "data" / "data_quality_audit.json"
XLSX_PATH = MVS_DIR / "RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx"
TWBX_PATH = MVS_DIR / "RMIS_DETECT_Standalone_MVS_v1.0.twbx"

BG_DEEP = "#050A15"
CYAN = "#00E5FF"
ELEC_BLUE = "#38BDF8"
EMERALD = "#10B981"
AMBER = "#F59E0B"
CRIMSON = "#F43F5E"
VIOLET = "#818CF8"

ROLE_PROFILES = [
    "🏛️ EXECUTIVE VIEW — Direksi & Komite Manajemen Risiko",
    "🛠️ OPERATIONAL VIEW (Kantor Pusat) — Analis RMIS & Credit Review",
    "🔐 OPERATIONAL VIEW (Cabang / RLS) — Kepala KSKC Daerah",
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

SHORT_AXIS = {
    "0_0_DPD": "0 DPD",
    "1_01_10_DPD": "1–10d",
    "2_11_30_DPD": "11–30d",
    "3_31_60_DPD": "31–60d",
    "4_61_90_DPD": "61–90d",
    "5_GT_90_DPD": ">90d",
    "7_PAID_OFF": "Lunas",
}

SCHEME_LABELS = {
    "ALL_PORTFOLIO": "Seluruh Portofolio Pembiayaan",
    "FINANCE_LEASE": "Sewa Pembiayaan Alat Berat (Finance Lease)",
    "CONSUMER_FINANCING": "Pembiayaan Konsumen Produktif",
    "FACTORING": "Anjak Piutang Rantai Pasok (Factoring 1–6 Bln)",
    "WORKING_CAPITAL": "Fasilitas Modal Kerja (Working Capital)",
}


def _load_script_module(module_name: str, file_path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(module_name, str(file_path))
    mod = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def ensure_mvs_artifacts() -> None:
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
        _load_script_module("gen_dw", ROOT / "01_generate_synthetic_dw.py").build_synthetic_warehouse()
        _load_script_module("sql_bt", ROOT / "02_sql_views_and_backtest.py").run_pipeline()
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
                padding-top: 0.65rem !important;
                padding-bottom: 2.2rem;
                max-width: 1460px;
            }}
            section[data-testid="stSidebar"] {{
                background: linear-gradient(180deg, #070E1E 0%, #0A1428 100%);
                border-right: 1px solid rgba(0, 229, 255, 0.16);
            }}

            /* Hide ONLY right-side Streamlit Toolbar Actions/Menu while keeping '>>' Expand-Sidebar parent alive! */
            [data-testid="stToolbarActions"],
            [data-testid="stDecoration"],
            [data-testid="stStatusWidget"],
            [data-testid="stAppDeployButton"],
            .stAppDeployButton,
            #MainMenu,
            footer {{
                display: none !important;
                visibility: hidden !important;
            }}
            header[data-testid="stHeader"] {{
                background: transparent !important;
                border-bottom: none !important;
                box-shadow: none !important;
                height: 2.3rem !important;
            }}
            [data-testid="stToolbar"] {{
                background: transparent !important;
            }}
            [data-testid="stExpandSidebarButton"],
            [data-testid="collapsedControl"] {{
                pointer-events: auto !important;
                visibility: visible !important;
                display: inline-flex !important;
                background: rgba(12, 22, 43, 0.92) !important;
                border: 1px solid rgba(0, 229, 255, 0.45) !important;
                border-radius: 8px !important;
                color: {CYAN} !important;
                box-shadow: 0 0 12px rgba(0, 229, 255, 0.22) !important;
            }}

            /* Boot Overlay Animations */
            @keyframes bootOverlayFade {{
                0%, 74% {{ opacity: 1; visibility: visible; }}
                100% {{ opacity: 0; visibility: hidden; pointer-events: none; }}
            }}
            @keyframes radarSpin {{ 0% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(360deg); }} }}
            @keyframes radarSpinRev {{ 0% {{ transform: rotate(360deg); }} 100% {{ transform: rotate(0deg); }} }}
            @keyframes barFill {{ 0% {{ width: 5%; }} 45% {{ width: 58%; }} 82%, 100% {{ width: 100%; }} }}
            @keyframes stepAppear {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: translateY(0); }} }}
            @keyframes pulseGlow {{
                0%, 100% {{ opacity: 1; box-shadow: 0 0 8px {EMERALD}; }}
                50% {{ opacity: 0.45; box-shadow: 0 0 2px {EMERALD}; }}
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
                animation: bootOverlayFade 2.0s cubic-bezier(0.4, 0, 0.2, 1) forwards;
            }}
            .hud-radar-wrap {{
                position: relative; width: 92px; height: 92px; margin-bottom: 18px;
                display: flex; align-items: center; justify-content: center;
            }}
            .hud-ring-outer {{
                position: absolute; inset: 0; border-radius: 50%;
                border: 2px solid transparent; border-top-color: {CYAN}; border-right-color: rgba(0, 229, 255, 0.35);
                box-shadow: 0 0 22px rgba(0, 229, 255, 0.35); animation: radarSpin 1.1s linear infinite;
            }}
            .hud-ring-inner {{
                position: absolute; inset: 14px; border-radius: 50%;
                border: 2px dashed transparent; border-bottom-color: {EMERALD}; border-left-color: rgba(16, 185, 129, 0.45);
                animation: radarSpinRev 1.5s linear infinite;
            }}
            .hud-core-icon {{
                font-family: 'JetBrains Mono', monospace; font-size: 0.86rem; font-weight: 800;
                color: {CYAN}; letter-spacing: 1px; text-shadow: 0 0 12px rgba(0, 229, 255, 0.8);
            }}
            .hud-boot-title {{ font-size: 1.22rem; font-weight: 800; color: #FFFFFF; letter-spacing: 1.5px; text-transform: uppercase; }}
            .hud-boot-sub {{ font-family: 'JetBrains Mono', monospace; font-size: 0.74rem; color: {CYAN}; margin: 4px 0 16px 0; }}
            .hud-progress-track {{
                width: min(410px, 86vw); height: 6px; background: rgba(30, 41, 59, 0.9);
                border-radius: 999px; overflow: hidden; border: 1px solid rgba(0, 229, 255, 0.25); margin-bottom: 14px;
            }}
            .hud-progress-fill {{ height: 100%; background: linear-gradient(90deg, #2563EB, {CYAN}, {EMERALD}); animation: barFill 1.45s ease-out forwards; }}
            .hud-boot-logs {{
                width: min(410px, 86vw); font-family: 'JetBrains Mono', monospace; font-size: 0.71rem;
                color: #CBD5E1; background: rgba(9, 17, 34, 0.85); border: 1px solid rgba(56, 189, 248, 0.2);
                border-radius: 8px; padding: 10px 14px; line-height: 1.62;
            }}
            .boot-line-1 {{ opacity: 0; animation: stepAppear 0.22s ease 0.10s forwards; }}
            .boot-line-2 {{ opacity: 0; animation: stepAppear 0.22s ease 0.38s forwards; }}
            .boot-line-3 {{ opacity: 0; animation: stepAppear 0.22s ease 0.68s forwards; }}
            .boot-line-4 {{ opacity: 0; animation: stepAppear 0.22s ease 0.98s forwards; color: {EMERALD}; font-weight: 700; }}

            /* Login Gate Styling */
            .login-hero {{
                background: linear-gradient(125deg, rgba(12, 23, 46, 0.95) 0%, rgba(8, 38, 66, 0.90) 100%);
                border: 1px solid rgba(0, 229, 255, 0.34);
                border-radius: 16px;
                padding: 22px 26px;
                margin-bottom: 16px;
                box-shadow: 0 16px 40px rgba(0, 0, 0, 0.50);
                text-align: center;
            }}
            .persona-compare-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 14px;
                margin-bottom: 16px;
            }}
            .persona-box {{
                background: linear-gradient(155deg, rgba(15, 27, 52, 0.90), rgba(8, 15, 31, 0.95));
                border: 1px solid rgba(56, 189, 248, 0.24);
                border-top: 3px solid {CYAN};
                border-radius: 13px;
                padding: 15px 18px;
            }}
            .persona-box.ops {{ border-top-color: {EMERALD}; }}
            .persona-tag {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.70rem;
                font-weight: 800;
                color: {CYAN};
                letter-spacing: 0.6px;
                text-transform: uppercase;
            }}
            .persona-box.ops .persona-tag {{ color: {EMERALD}; }}
            .persona-title {{ font-size: 1.02rem; font-weight: 800; color: #FFFFFF; margin: 4px 0 6px 0; }}
            .persona-desc {{ font-size: 0.79rem; color: #CBD5E1; line-height: 1.5; }}

            /* Command Header & Cards */
            .cmd-header {{
                background: linear-gradient(115deg, rgba(12, 23, 46, 0.95) 0%, rgba(15, 34, 66, 0.88) 60%, rgba(8, 47, 73, 0.90) 100%);
                border: 1px solid rgba(0, 229, 255, 0.28);
                border-radius: 14px;
                padding: 14px 20px;
                margin-bottom: 12px;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
                display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
            }}
            .cmd-eyebrow {{
                display: inline-flex; align-items: center; gap: 8px;
                font-family: 'JetBrains Mono', monospace; font-size: 0.70rem; font-weight: 700;
                color: {CYAN}; letter-spacing: 0.8px; text-transform: uppercase; margin-bottom: 4px;
            }}
            .live-dot {{ width: 8px; height: 8px; border-radius: 50%; background: {EMERALD}; display: inline-block; animation: pulseGlow 1.8s infinite; }}
            .cmd-title {{ margin: 0; font-size: 1.20rem; font-weight: 800; color: #FFFFFF; }}
            .cmd-sub {{ margin: 3px 0 0 0; font-size: 0.79rem; color: #CBD5E1; }}
            .telemetry-cluster {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
            .tele-chip {{
                font-family: 'JetBrains Mono', monospace; font-size: 0.70rem; font-weight: 700;
                padding: 5px 11px; border-radius: 999px; background: rgba(5, 10, 21, 0.72);
                border: 1px solid rgba(56, 189, 248, 0.30); color: #E2E8F0; white-space: nowrap;
            }}
            .tele-chip.role-exec {{ border-color: {CYAN}; color: {CYAN}; background: rgba(0, 229, 255, 0.12); }}
            .tele-chip.role-ops {{ border-color: {EMERALD}; color: #6EE7B7; background: rgba(16, 185, 129, 0.14); }}
            .tele-chip.synth {{ border-color: rgba(245, 158, 11, 0.65); color: #FDE68A; background: rgba(120, 53, 15, 0.35); }}
            .tele-chip.custom-data {{ border-color: {EMERALD}; color: #6EE7B7; background: rgba(6, 78, 59, 0.55); }}

            .hud-kpi-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(172px, 1fr));
                gap: 10px;
                margin-top: 6px;
                margin-bottom: 12px;
            }}
            .hud-card {{
                background: linear-gradient(155deg, rgba(15, 27, 52, 0.88) 0%, rgba(8, 15, 31, 0.94) 100%);
                border: 1px solid rgba(148, 163, 184, 0.18);
                border-top: 3px solid {CYAN};
                border-radius: 12px;
                padding: 12px 14px;
                min-height: 126px;
                display: flex; flex-direction: column; justify-content: space-between;
                box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
                transition: transform 0.18s ease, border-color 0.18s ease;
            }}
            .hud-card:hover {{ transform: translateY(-2px); border-color: rgba(0, 229, 255, 0.55); }}
            .hud-card-top {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 6px; }}
            .hud-card-label {{ font-size: 0.74rem; font-weight: 700; color: #CBD5E1; line-height: 1.25; }}
            .hud-pill {{ font-family: 'JetBrains Mono', monospace; font-size: 0.64rem; font-weight: 800; padding: 2px 7px; border-radius: 999px; white-space: nowrap; }}
            .hud-card-val {{ font-family: 'JetBrains Mono', monospace; font-size: 1.42rem; font-weight: 800; color: #FFFFFF; margin: 6px 0 4px 0; font-variant-numeric: tabular-nums; }}
            .hud-card-sub {{ font-size: 0.73rem; color: #94A3B8; line-height: 1.35; }}

            div[data-testid="stRadio"] div[role="radiogroup"] {{ gap: 8px; }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label {{
                background: rgba(12, 22, 43, 0.82); border: 1px solid rgba(56, 189, 248, 0.24);
                border-radius: 10px; padding: 7px 13px !important; transition: all 0.16s ease;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label:hover {{ border-color: {CYAN}; background: rgba(0, 229, 255, 0.10); }}

            .briefing-bar {{
                background: linear-gradient(90deg, rgba(0, 229, 255, 0.10) 0%, rgba(15, 23, 42, 0.85) 100%);
                border: 1px solid rgba(0, 229, 255, 0.30); border-left: 4px solid {CYAN};
                border-radius: 10px; padding: 11px 15px; font-size: 0.81rem; color: #F1F5F9; line-height: 1.5; margin-bottom: 10px;
            }}
            .read-guide {{
                background: rgba(9, 17, 34, 0.78); border: 1px solid rgba(148, 163, 184, 0.18);
                border-left: 3px solid {ELEC_BLUE}; border-radius: 9px; padding: 9px 13px;
                font-size: 0.76rem; color: #CBD5E1; line-height: 1.48; margin-top: 4px; margin-bottom: 10px;
            }}
            .read-guide b {{ color: #FFFFFF; }}
            .gate-banner {{
                background: rgba(120, 53, 15, 0.24); border: 1px solid rgba(245, 158, 11, 0.45);
                border-left: 4px solid {AMBER}; border-radius: 10px; padding: 10px 14px;
                font-size: 0.80rem; color: #FDE68A; line-height: 1.45; margin-bottom: 12px;
            }}
            .rls-banner {{
                background: rgba(6, 78, 59, 0.32); border: 1px solid rgba(16, 185, 129, 0.50);
                border-left: 4px solid {EMERALD}; border-radius: 10px; padding: 10px 14px;
                font-size: 0.80rem; color: #A7F3D0; line-height: 1.45; margin-bottom: 12px;
            }}
            .obligor-hud {{
                background: linear-gradient(145deg, rgba(14, 26, 50, 0.92), rgba(7, 14, 28, 0.95));
                border: 1px solid rgba(0, 229, 255, 0.32); border-radius: 12px; padding: 15px 18px;
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.40);
            }}
            .hud-sql-box {{
                background: rgba(6, 12, 26, 0.92); border: 1px solid rgba(0, 229, 255, 0.26);
                border-radius: 10px; padding: 14px 16px; font-family: 'JetBrains Mono', monospace;
                font-size: 0.75rem; color: #E2E8F0; overflow-x: auto; max-height: 430px; overflow-y: auto; line-height: 1.55; white-space: pre;
            }}
            .howto-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; margin: 6px 0 10px 0; }}
            .howto-card {{ background: rgba(10, 19, 38, 0.82); border: 1px solid rgba(56, 189, 248, 0.22); border-radius: 11px; padding: 12px 15px; }}
            .howto-step {{ font-family: 'JetBrains Mono', monospace; font-size: 0.71rem; font-weight: 800; color: {CYAN}; text-transform: uppercase; margin-bottom: 5px; }}
            .howto-body {{ font-size: 0.79rem; color: #E2E8F0; line-height: 1.5; }}
            .hud-footer {{ margin-top: 28px; padding-top: 14px; border-top: 1px solid rgba(148, 163, 184, 0.15); font-size: 0.74rem; color: #64748B; text-align: center; }}

            @media (max-width: 900px) {{
                .block-container {{ padding-left: 0.75rem; padding-right: 0.75rem; }}
                .cmd-title {{ font-size: 1.04rem; }}
                .hud-kpi-grid {{ grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 9px; }}
                .hud-card-val {{ font-size: 1.20rem; }}
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_futuristic_boot_overlay(boot_token: str) -> None:
    st.markdown(
        f"""
        <div class="hud-boot-overlay" data-boot="{html.escape(boot_token)}">
            <div class="hud-radar-wrap">
                <div class="hud-ring-outer"></div>
                <div class="hud-ring-inner"></div>
                <div class="hud-core-icon">AURA</div>
            </div>
            <div class="hud-boot-title">AURA RMIS · COMMAND CENTER</div>
            <div class="hud-boot-sub">ACTIONABLE UNIFIED RISK ANALYTICS — SANF MVS v1.0.0</div>
            <div class="hud-progress-track"><div class="hud-progress-fill"></div></div>
            <div class="hud-boot-logs">
                <div class="boot-line-1">&gt; [01/04] Mounting Read-Only RMIS Data Warehouse &amp; BYOD Adapter... OK</div>
                <div class="boot-line-2">&gt; [02/04] Enforcing Role-Based Persona &amp; Row-Level Security Gate... PASS</div>
                <div class="boot-line-3">&gt; [03/04] Calibrating 3M-Pooled Roll-Rate &amp; 95% Confidence Intervals... OK</div>
                <div class="boot-line-4">&gt; [04/04] Privacy Shield Active (0% PII) — READY FOR AUTHENTICATION</div>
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
    b_margin = 58 if show_bottom_legend else 24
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
def load_default_synthetic_data():
    return {
        "bridge": pd.read_csv(TAB_DIR / "01_metric_basis_bridge.csv"),
        "rr": pd.read_csv(TAB_DIR / "02_detect_roll_rate.csv"),
        "vintage": pd.read_csv(TAB_DIR / "03_detect_conditional_vintage.csv"),
        "fact": pd.read_csv(TAB_DIR / "04_detect_factoring_aging.csv"),
        "prio": pd.read_csv(TAB_DIR / "05_prioritize_3x3_queue.csv"),
        "ew_series": pd.read_csv(TAB_DIR / "06_monthly_early_warning_series.csv"),
        "rr_ci": pd.read_csv(TAB_DIR / "07_mvs_rollrate_ci_1m_3m.csv"),
        "fb_kskc": pd.read_csv(TAB_DIR / "08_mvs_fallback_kskc_benchmark.csv"),
        "cal_sens": pd.read_csv(TAB_DIR / "09_mvs_threshold_calibration_sensitivity.csv"),
        "dq_comp": pd.read_csv(TAB_DIR / "10_mvs_data_quality_completeness.csv"),
        "meta": json.loads(SUMMARY_JSON.read_text(encoding="utf-8")),
        "dq": json.loads(DQ_JSON.read_text(encoding="utf-8")),
        "sql_code": SQL_PATH.read_text(encoding="utf-8"),
    }


def fmt_rp(val_juta: float) -> str:
    if abs(val_juta) >= 1_000_000:
        return f"Rp{val_juta / 1_000_000:,.2f} T".replace(",", "X").replace(".", ",").replace("X", ".")
    if abs(val_juta) >= 1_000:
        return f"Rp{val_juta / 1_000:,.1f} M".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"Rp{val_juta:,.0f} Jt".replace(",", "X").replace(".", ",").replace("X", ".")


def classify_signal(val: float, p75: float, p90: float) -> tuple[str, str, str, str]:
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


def render_login_portal(all_kskc_codes: list[str]) -> None:
    """Renders the Role-Based Access Portal separating Executive View vs Operational View."""
    _, center_col, _ = st.columns([0.45, 2.1, 0.45])
    with center_col:
        st.markdown(
            """
            <div class="login-hero">
                <div class="cmd-eyebrow" style="justify-content:center;">
                    <span class="live-dot"></span> AURA RMIS · ACTIONABLE UNIFIED RISK ANALYTICS · ROLE-BASED GATE
                </div>
                <h1 style="margin:4px 0 6px 0;font-size:1.48rem;font-weight:800;color:#FFFFFF;">
                    AURA RMIS — Operational Decision Command Center
                </h1>
                <p style="margin:0;font-size:0.83rem;color:#CBD5E1;line-height:1.5;">
                    Platform <b>AURA RMIS</b> (<i>Actionable Unified Risk Analytics</i>) untuk studi kasus PT Surya Artha Nusantara Finance (SANF)
                    memisahkan tampilan berdasarkan <b>kebutuhan keputusan pengguna</b> agar eksekutif fokus pada sinyal makro dan tim operasional fokus pada antrean tindak lanjut.
                </p>
            </div>

            <div class="persona-compare-grid">
                <div class="persona-box">
                    <div class="persona-tag">Persona 1 · Strategic Oversight</div>
                    <div class="persona-title">🏛️ Executive View</div>
                    <div class="persona-desc">
                        <b>Untuk:</b> Direksi, Komite Manajemen Risiko, &amp; Kepala Divisi.<br>
                        <b>Isi Tampilan:</b> Kesehatan portofolio nasional, 5 kartu jembatan metrik (DPD vs DPK vs NPF vs Stage 2),
                        tren peringatan dini <code>3M Pooled</code>, kurva kohort <i>Vintage</i>, konsentrasi cabang/sektor utama, &amp; kepastian rekonsiliasi data.
                    </div>
                </div>
                <div class="persona-box ops">
                    <div class="persona-tag">Persona 2 · Tactical &amp; Data Workbench</div>
                    <div class="persona-title">🛠️ Operational View (+ Cabang RLS)</div>
                    <div class="persona-desc">
                        <b>Untuk:</b> Analis RMIS, Credit Review Officer, &amp; Kepala Cabang/KSKC.<br>
                        <b>Isi Tampilan:</b> Penelusuran segmen/Rule 96, <b>Matriks Antrean Tinjauan Manusia 3×3 (P1–P4)</b>,
                        inspeksi grafik 18 bulan per grup debitur, <i>Row-Level Security</i> cabang, simulator kuantil, &amp; <b>Studio Unggah Data Asli (CSV/Excel)</b>.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            st.markdown("#### 🔐 Masuk ke AURA RMIS (Pilih Peran Tampilan)")
            sel_role = st.radio(
                "Pilih Peran Pengguna (*Role Persona*):",
                ROLE_PROFILES,
                index=0,
            )

            c_u1, c_u2 = st.columns([1.2, 1.0])
            with c_u1:
                if sel_role == ROLE_PROFILES[2]:
                    default_branch = "KSKC-Balikpapan" if "KSKC-Balikpapan" in all_kskc_codes else all_kskc_codes[0]
                    sel_rls_branch = st.selectbox(
                        "Pilih Wilayah Wewenang Cabang (Simulasi Row-Level Security):",
                        all_kskc_codes,
                        index=all_kskc_codes.index(default_branch),
                    )
                else:
                    sel_rls_branch = "ALL_NATIONAL"
                    default_uid = "exec_komite" if sel_role == ROLE_PROFILES[0] else "rmis_analyst_hq"
                    st.text_input("ID Pengguna Simulasi:", value=default_uid, disabled=True)

            with c_u2:
                pin_val = st.text_input(
                    "PIN Akses Demo (Terisi Otomatis: `2026`):",
                    value="2026",
                    type="password",
                    help="Gunakan kode PIN demo 2026 untuk masuk.",
                )

            with st.form("rmis_gate_submit_form", border=False):
                st.caption(
                    "💡 *Catatan Wawancara:* Setelah masuk, Anda juga dapat berpindah antar **Executive View**, **Operational View**, maupun **Unggah Data CSV/Excel** kapan saja melalui panel kiri tanpa perlu mengetik ulang PIN."
                )
                submitted = st.form_submit_button("⚡ MASUK KE AURA RMIS", width="stretch")
                if submitted:
                    if pin_val.strip() in ("2026", "sanf", "rmis", "1234", ""):
                        st.session_state["authenticated"] = True
                        st.session_state["user_role"] = sel_role
                        st.session_state["rls_branch"] = sel_rls_branch
                        st.rerun()
                    else:
                        st.error("PIN Demo tidak sesuai. Gunakan PIN standar `2026`.")


def render_data_upload_studio() -> None:
    """Renders the BYOD CSV/Excel Data Ingestion, PII Auto-Shield, and Template Download Studio."""
    st.markdown(
        """
        <div class="briefing-bar">
            📥 <b>STUDIO INTEGRASI &amp; UNGGAH DATA BARU (CSV / EXCEL .XLSX):</b>
            Gunakan modul ini untuk menghubungkan <b>ekstrak bulanan asli maupun file uji coba kustom</b> ke seluruh grafik Executive &amp; Operational View.
            Seluruh pemrosesan dilakukan <b>100% di memori sesi (<i>in-memory</i>, tidak disimpan ke disk/GitHub)</b> dan dilengkapi <b>Perisai Privasi Otomatis (<i>PII Auto-Shield</i>)</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="gate-banner"><b>🔒 Pagar Keamanan Data Perusahaan (UU PDP 27/2022 &amp; POJK 42/2024):</b> '
        'Apabila menguji dengan <b>data internal/rahasia perusahaan</b>, jalankan aplikasi ini secara lokal (<code>streamlit run streamlit_app.py</code> di komputer kantor), '
        'bukan di URL internet publik. Sistem otomatis membuang kolom Nama/NIK/NPWP/Alamat/Telepon dan menyamarkan nomor kontrak dengan <i>SHA-256 hashing</i>.</div>',
        unsafe_allow_html=True,
    )

    t_col1, t_col2 = st.columns([1.0, 1.25])
    with t_col1:
        with st.container(border=True):
            st.markdown("##### 📄 Langkah 1 — Unduh Template Standar")
            st.caption(
                "Belum punya file format snapshot? Unduh template kosong atau **contoh data uji 420 baris (12 bulan)** di bawah, ubah angkanya di Excel, lalu unggah di sebelah kanan:"
            )
            st.download_button(
                label="📊 Unduh Contoh Data Siap Uji 12 Bulan (.xlsx Excel)",
                data=lda.generate_template_xlsx_bytes(include_sample_rows=True),
                file_name="contoh_data_snapshot_rmis_12bulan.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch",
            )
            st.download_button(
                label="📥 Unduh Contoh Data Siap Uji 12 Bulan (.csv)",
                data=lda.generate_template_csv_bytes(include_sample_rows=True),
                file_name="contoh_data_snapshot_rmis_12bulan.csv",
                mime="text/csv",
                width="stretch",
            )
            st.download_button(
                label="📄 Unduh Template Kosong Standar (.csv)",
                data=lda.generate_template_csv_bytes(include_sample_rows=False),
                file_name="template_kosong_rmis_snapshot.csv",
                mime="text/csv",
                width="stretch",
            )
            st.markdown(
                """
                **4 Kolom Inti Minimal yang Wajib Ada:**
                - `snapshot_date` *(atau `tanggal_snapshot`, `periode` — YYYY-MM-DD)*
                - `contract_id` *(atau `no_kontrak`, `masked_contract_id`)*
                - `dpd_days` *(atau `dpd`, `hari_tunggakan`)*
                - `outstanding_principal_juta` *(atau `pokok`, `saldo_pokok`)*

                *(Kolom opsional seperti `group_id`, `product_scheme`, `economic_sector`, `kskc_code`, `rule96_grade`, `gross_receivable_juta`, `mob`, `payor_id` otomatis dikenali bila tersedia!)*
                """
            )

    with t_col2:
        with st.container(border=True):
            st.markdown("##### 🚀 Langkah 2 — Unggah File CSV atau Excel (`.xlsx`)")
            unit_choice = st.radio(
                "Satuan Angka Saldo pada File Anda:",
                ["JUTA (Angka sudah dalam Juta Rupiah, mis. 25000 = Rp25 M)", "RUPIAH_PENUH (Angka dalam Rupiah penuh, otomatis dibagi 1.000.000)"],
                horizontal=False,
            )
            mask_toggle = st.toggle(
                "🔒 Samarkan Otomatis Nomor Kontrak & ID Grup (SHA-256 Masking)",
                value=True,
                help="Direkomendasikan tetap AKTIF agar nomor kontrak asli disamarkan menjadi CTR-USR-XXXXXX.",
            )
            uploaded = st.file_uploader(
                "Pilih file ekstrak Data Warehouse (.csv atau .xlsx):",
                type=["csv", "xlsx", "xls"],
            )

            if uploaded is not None:
                file_bytes = uploaded.getvalue()
                upload_sig = f"{uploaded.name}:{len(file_bytes)}:{unit_choice[:4]}:{mask_toggle}"
                if st.session_state.get("last_upload_sig") != upload_sig:
                    try:
                        raw_df = lda.read_uploaded_file_to_df(file_bytes, uploaded.name)
                        unit_code = "RUPIAH_PENUH" if unit_choice.startswith("RUPIAH_PENUH") else "JUTA"
                        custom_bundle, audit_rep = lda.process_uploaded_rmis_dataframe(
                            raw_df, currency_unit=unit_code, auto_mask_ids=mask_toggle
                        )
                        st.session_state["custom_bundle"] = custom_bundle
                        st.session_state["custom_audit"] = audit_rep
                        st.session_state["custom_filename"] = uploaded.name
                        st.session_state["data_source_mode"] = "CUSTOM"
                        st.session_state["last_upload_sig"] = upload_sig
                        st.rerun()
                    except Exception as exc:  # noqa: BLE001
                        st.error(f"❌ Gagal memproses file: {exc}")
                elif "custom_audit" in st.session_state:
                    rep = st.session_state["custom_audit"]
                    st.success(
                        f"✅ Data aktif: **{uploaded.name}** ({rep['rows_accepted']:,} baris · "
                        f"{rep['months_detected']} bulan · {rep['contracts_detected']} kontrak · "
                        f"{rep['groups_detected']} grup). Seluruh grafik di atas kini menggunakan data unggahan Anda!"
                    )

            if st.session_state.get("custom_audit") is not None:
                rep = st.session_state["custom_audit"]
                pii_msg = ", ".join(rep["pii_columns_dropped"]) if rep["pii_columns_dropped"] else "Tidak ditemukan kolom PII mentah (Aman)"
                st.info(
                    f"**Laporan Audit Integrasi (`{st.session_state.get('custom_filename', 'Custom')}`):**  \n"
                    f"• Duplikasi `(tanggal, kontrak)` dibersihkan otomatis: **{rep['duplicates_auto_cleaned']} baris**  \n"
                    f"• Kolom PII pribadi yang otomatis dibuang: **{pii_msg}**  \n"
                    f"• Status penyamaran ID SHA-256: **{'AKTIF' if rep['ids_masked'] else 'NONAKTIF'}**"
                )


def main():
    st.set_page_config(
        page_title="AURA RMIS — Actionable Unified Risk Analytics (SANF MVS v1.0.0)",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_futuristic_hud_css()
    ensure_mvs_artifacts()

    synth_bundle = load_default_synthetic_data()
    all_kskc_codes = sorted(synth_bundle["prio"]["kskc_code"].unique().tolist())

    # Session defaults
    if "boot_token" not in st.session_state:
        st.session_state["boot_token"] = "initial"
        st.session_state["play_boot_now"] = True
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if "user_role" not in st.session_state:
        st.session_state["user_role"] = ROLE_PROFILES[0]
    if "rls_branch" not in st.session_state:
        st.session_state["rls_branch"] = "ALL_NATIONAL"
    if "data_source_mode" not in st.session_state:
        st.session_state["data_source_mode"] = "SYNTHETIC"

    if st.session_state.get("play_boot_now", False):
        render_futuristic_boot_overlay(st.session_state["boot_token"])
        st.session_state["play_boot_now"] = False

    # =========================================================================
    # GATE 1: ROLE-BASED LOGIN PORTAL (SEPARATING EXECUTIVE VS OPERATIONAL)
    # =========================================================================
    if not st.session_state["authenticated"]:
        st.sidebar.markdown("### 🔐 GERBANG AURA RMIS")
        st.sidebar.caption(
            "**AURA RMIS** (*Actionable Unified Risk Analytics*)\n\n"
            "Silakan pilih peran tampilan pada kartu login utama:\n\n"
            "• **🏛️ Executive View:** Fokus keputusan makro Direksi & Komite.\n"
            "• **🛠️ Operational View:** Fokus penelusuran cabang, antrean `P1–P4`, *Row-Level Security*, & unggah data asli CSV/Excel."
        )
        render_login_portal(all_kskc_codes)
        return

    # =========================================================================
    # SELECT ACTIVE DATASET (DEFAULT SYNTHETIC VS UPLOADED REAL/CUSTOM DATA)
    # =========================================================================
    using_custom = (st.session_state.get("data_source_mode") == "CUSTOM") and ("custom_bundle" in st.session_state)
    active_bundle = st.session_state["custom_bundle"] if using_custom else synth_bundle
    bridge = active_bundle["bridge"]
    vintage = active_bundle["vintage"]
    fact = active_bundle["fact"]
    prio = active_bundle["prio"]
    ew_series = active_bundle["ew_series"]
    rr_ci = active_bundle["rr_ci"]
    fb_kskc = active_bundle["fb_kskc"]
    cal_sens = active_bundle["cal_sens"]
    dq_comp = active_bundle["dq_comp"]
    meta = active_bundle["meta"]
    dq = active_bundle["dq"]
    sql_code = synth_bundle["sql_code"]

    # =========================================================================
    # SIDEBAR: SESSION IDENTITY, INSTANT ROLE SWITCHER, DATA SOURCE & FILTERS
    # =========================================================================
    st.sidebar.markdown("### 👤 SESI & PERAN AKTIF")
    active_role = st.sidebar.selectbox(
        "Peran Tampilan (*Ganti Instan*):",
        ROLE_PROFILES,
        index=ROLE_PROFILES.index(st.session_state["user_role"]),
    )
    st.session_state["user_role"] = active_role
    is_exec = active_role == ROLE_PROFILES[0]
    is_branch_rls = active_role == ROLE_PROFILES[2]

    avail_kskc = sorted(prio["kskc_code"].unique().tolist())
    if is_branch_rls:
        cur_b = st.session_state.get("rls_branch", avail_kskc[0])
        if cur_b not in avail_kskc:
            cur_b = avail_kskc[0]
        locked_branch = st.sidebar.selectbox(
            "🔐 Wilayah Cabang RLS Terkunci:",
            avail_kskc,
            index=avail_kskc.index(cur_b),
        )
        st.session_state["rls_branch"] = locked_branch
    else:
        locked_branch = None

    # Data Source Switcher (Synthetic vs Custom Upload)
    if "custom_bundle" in st.session_state:
        ds_choice = st.sidebar.radio(
            "🗄️ Sumber Data Aktif:",
            [
                f"🟢 File Unggahan ({st.session_state.get('custom_filename', 'Custom')})",
                "🔵 Data Sintetis Bawaan (6.820 Baris)",
            ],
            index=0 if using_custom else 1,
        )
        new_mode = "CUSTOM" if ds_choice.startswith("🟢") else "SYNTHETIC"
        if new_mode != st.session_state["data_source_mode"]:
            st.session_state["data_source_mode"] = new_mode
            st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("### ⚡ FILTER PORTOFOLIO")
    all_months = sorted(bridge["snapshot_date"].unique())
    sel_month = st.sidebar.selectbox("📅 Periode Cut-Off Laporan:", all_months, index=len(all_months) - 1)
    prev_month = all_months[max(0, all_months.index(sel_month) - 1)]

    scheme_options = ["ALL_PORTFOLIO"] + sorted(bridge["product_scheme"].unique().tolist())
    sel_scheme_mvs = st.sidebar.selectbox(
        "🏢 Skema Pembiayaan:",
        scheme_options,
        index=0,
        format_func=lambda s: f"{s} — {SCHEME_LABELS.get(s, s)}" if s != "ALL_PORTFOLIO" else "ALL_PORTFOLIO (Semua Skema)",
    )

    fallback_toggle = st.sidebar.toggle(
        "🛟 Simulasi Mode Fallback",
        value=False,
        help="Uji tampilan apabila akses baris kontrak atau histori <12 bulan belum tersedia.",
    )
    replay_boot = st.sidebar.toggle("🎬 Putar Animasi Boot Radar", value=False)
    if replay_boot:
        render_futuristic_boot_overlay(f"replay-{sel_month}-{active_role[:6]}")

    logout_toggle = st.sidebar.toggle("🚪 Keluar ke Layar Login Utama", value=False)
    if logout_toggle:
        st.session_state["authenticated"] = False
        st.rerun()

    st.sidebar.markdown("---")
    with st.sidebar.expander("📦 Unduh Artefak MVS v1.0.0", expanded=False):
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

    # =========================================================================
    # FILTER BRIDGE METRICS (RESPECTING BRANCH RLS IF LOGGED IN AS CABANG!)
    # =========================================================================
    f_bridge = bridge[bridge["snapshot_date"] == sel_month].copy()
    f_bridge_prev = bridge[bridge["snapshot_date"] == prev_month].copy()
    if sel_scheme_mvs != "ALL_PORTFOLIO":
        f_bridge = f_bridge[f_bridge["product_scheme"] == sel_scheme_mvs]
        f_bridge_prev = f_bridge_prev[f_bridge_prev["product_scheme"] == sel_scheme_mvs]
    if is_branch_rls and locked_branch:
        f_bridge = f_bridge[f_bridge["kskc_code"] == locked_branch]
        f_bridge_prev = f_bridge_prev[f_bridge_prev["kskc_code"] == locked_branch]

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
    dpk_sign = "+" if dpk_mom_bps >= 0 else ""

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
        return (float(sub["roll_rate_bal_pct"].iloc[0]), int(sub["origin_contract_n"].iloc[0])) if len(sub) > 0 else (0.0, 0)

    new_delinq_pct, n_orig_0 = lookup_rr_metric("1M_SINGLE", "0_0_DPD", "1_01_10_DPD")
    roll_31_3m_pct, n_orig_11_3m = lookup_rr_metric("3M_ROLLING", "2_11_30_DPD", "3_31_60_DPD")
    b_new = meta["calibrated_percentile_bands"]["new_delinq_0_to_1_10_pct"]
    b_r31 = meta["calibrated_percentile_bands"]["roll_11_30_to_31_60_pct"]
    s1_txt, s1_col, s1_bg, s1_fg = classify_signal(new_delinq_pct, b_new["p75_watch"], b_new["p90_action"])
    s2_txt, s2_col, s2_bg, s2_fg = classify_signal(roll_31_3m_pct, b_r31["p75_watch"], b_r31["p90_action"])

    # =========================================================================
    # ROLE-AWARE TOP COMMAND HEADER
    # =========================================================================
    role_badge_cls = "role-exec" if is_exec else "role-ops"
    role_short = "🏛️ EXECUTIVE VIEW" if is_exec else (f"🔐 OPERATIONAL RLS: {locked_branch}" if is_branch_rls else "🛠️ OPERATIONAL VIEW (PUSAT)")
    ds_chip_cls = "custom-data" if using_custom else "synth"
    ds_chip_txt = f"🟢 DATA UNGGAHAN: {st.session_state.get('custom_filename', 'Custom')}" if using_custom else "⚠️ 100% SYNTHETIC DATA"
    scope_lbl = locked_branch if (is_branch_rls and locked_branch) else "Nasional (Seluruh Cabang)"

    st.markdown(
        f"""
        <div class="cmd-header">
            <div>
                <div class="cmd-eyebrow"><span class="live-dot"></span> AURA RMIS ONLINE · ACTIONABLE UNIFIED RISK ANALYTICS · {html.escape(role_short)}</div>
                <h1 class="cmd-title">AURA RMIS — {"Strategic Portfolio Radar (Executive)" if is_exec else "Operational Risk & Action Workbench"}</h1>
                <p class="cmd-sub">
                    Cut-Off <b>{html.escape(sel_month)}</b> &nbsp;|&nbsp; Wilayah: <b>{html.escape(scope_lbl)}</b> &nbsp;|&nbsp;
                    Skema: <b>{html.escape(SCHEME_LABELS.get(sel_scheme_mvs, sel_scheme_mvs))}</b> ({active_cnt:,} Kontrak Aktif)
                </p>
            </div>
            <div class="telemetry-cluster">
                <span class="tele-chip {role_badge_cls}">{html.escape(role_short)}</span>
                <span class="tele-chip">🛡️ 0% PII</span>
                <span class="tele-chip {ds_chip_cls}">{html.escape(ds_chip_txt)}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Always-Accessible Quick Onboarding Guide ("Cara Pakai & Cara Membaca") for Both Personas
    with st.expander("🧭 Baru Membuka Dashboard Ini? Klik untuk Panduan Cepat Cara Pakai & Kamus 4 Istilah Risiko (30 Detik)", expanded=False):
        st.markdown(
            """
            <div class="howto-grid">
                <div class="howto-card">
                    <div class="howto-step">① Cara Memakai Aplikasi (Sesuai Peran)</div>
                    <div class="howto-body">
                        • <b>🏛️ Executive View:</b> Pantau ringkasan makro portofolio nasional, tren <code>3M Pooled</code> vs ambang, &amp; bukti audit.<br>
                        • <b>🛠️ Operational View:</b> Telusuri cabang/sektor, urutkan antrean <b>P1–P4</b>, <b>klik baris grup debitur</b> untuk melihat riwayat 18 bulan, atau <b>unggah data asli CSV/Excel</b>.<br>
                        • Ganti peran, periode bulan, atau skema kapan saja lewat panel kontrol di sebelah kiri.
                    </div>
                </div>
                <div class="howto-card">
                    <div class="howto-step">② Arti 3 Warna Sinyal Peringatan Dini</div>
                    <div class="howto-body">
                        🟢 <b>AMAN (&lt; P75):</b> Laju tunggakan masih di kisaran normal historis → pemantauan rutin.<br>
                        🟠 <b>WATCH (P75–P90):</b> Tunggakan melampaui 75% bulan historis → waspadai segmen terkait.<br>
                        🔴 <b>ACTION (≥ P90):</b> Lonjakan masuk 10% terburuk historis → segera tinjau cabang &amp; grup prioritas <b>P1</b>.
                    </div>
                </div>
                <div class="howto-card">
                    <div class="howto-step">③ Mengapa 4 Basis Risiko Dipisahkan?</div>
                    <div class="howto-body">
                        • <b>DPD (Piutang Bruto):</b> Hari keterlambatan bayar kontraktual.<br>
                        • <b>1–10 DPD:</b> Masih <i>Lancar OJK</i> (jendela emas pencegahan dini!).<br>
                        • <b>DPK (11–90 DPD) &amp; NPF (&gt;90 DPD):</b> Berbasis <i>Pokok Pembiayaan OJK</i>.<br>
                        • <b>Stage 2 PSAK 109:</b> Klasifikasi akuntansi <i>read-only</i> (tidak sama dgn 31–90 DPD).
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    nat_ref_tag = " [Ref. Nasional]" if is_branch_rls else ""
    # Top 5 Shared Metric-Basis & Signal Cards
    render_hud_kpi_grid(
        [
            {
                "label": f"Piutang Bruto ({locked_branch})" if is_branch_rls and locked_branch else "Total Piutang Bruto",
                "val": fmt_rp(tot_gross),
                "sub": f"Tunggakan Dini 1–30 DPD: {fmt_rp(gross_1_30)} ({gross_1_30 / max(1.0, tot_gross) * 100:.2f}%)",
                "badge": "BASIS DPD",
                "badge_bg": "rgba(0, 229, 255, 0.14)",
                "badge_fg": CYAN,
                "accent": CYAN,
            },
            {
                "label": f"Pokok OJK ({locked_branch})" if is_branch_rls and locked_branch else "Pokok Pembiayaan (OJK)",
                "val": fmt_rp(tot_pokok),
                "sub": f"DPK: {dpk_pct:.2f}% ({dpk_sign}{dpk_mom_bps:.0f} bps MoM) · Lancar: {pokok_lancar / max(1.0, tot_pokok) * 100:.2f}%",
                "badge": "BASIS OJK",
                "badge_bg": "rgba(56, 189, 248, 0.16)",
                "badge_fg": ELEC_BLUE,
                "accent": ELEC_BLUE,
            },
            {
                "label": f"Sinyal Dini 1: 0 → 1–10d{nat_ref_tag}",
                "val": f"{new_delinq_pct:.2f}%",
                "sub": f"1M Nasional (n={n_orig_0}) · P75={b_new['p75_watch']}% | P90={b_new['p90_action']}%",
                "badge": s1_txt,
                "badge_bg": s1_bg,
                "badge_fg": s1_fg,
                "accent": s1_col,
            },
            {
                "label": f"Sinyal Dini 2: 11–30 → 31–60d{nat_ref_tag}",
                "val": f"{roll_31_3m_pct:.2f}%",
                "sub": f"3M Nasional (n={n_orig_11_3m}) · P75={b_r31['p75_watch']}% | P90={b_r31['p90_action']}%",
                "badge": s2_txt,
                "badge_bg": s2_bg,
                "badge_fg": s2_fg,
                "accent": s2_col,
            },
            {
                "label": f"NPF & Stage 2 ({locked_branch})" if is_branch_rls and locked_branch else "NPF Gross & Ref. Stage 2",
                "val": f"{npf_pct:.2f}%",
                "sub": f"Limit Net OJK ≤5,00% · Ref Stage 2: {fmt_rp(gross_stg2)}",
                "badge": "LAGGING & REF",
                "badge_bg": "rgba(129, 140, 248, 0.18)",
                "badge_fg": VIOLET,
                "accent": VIOLET,
            },
        ]
    )

    # =========================================================================
    # PERSONA A: EXECUTIVE VIEW (DIREKSI, KOMITE, & KEPALA DIVISI)
    # =========================================================================
    if is_exec:
        st.markdown(
            f"""
            <div class="briefing-bar">
                🏛️ <b>Ringkasan Eksekutif Komite ({html.escape(sel_month)}):</b>
                Kualitas kredit akhir terkendali (<b>NPF Gross {npf_pct:.2f}%</b>, jauh di bawah batas 5%).
                Namun indikator pendahulu <b>Roll 11–30 → 31–60 DPD ({roll_31_3m_pct:.2f}%)</b> berada di zona <b>{html.escape(s2_txt)}</b>
                dan <b>Arus Baru 0 → 1–10 DPD ({new_delinq_pct:.2f}%)</b> di zona <b>{html.escape(s1_txt)}</b>.
                <i>(Tampilan Eksekutif ini menyaring kerumitan tabel operasional tingkat akun; untuk melihat daftar grup P1–P4 atau mengunggah data CSV/Excel, ubah peran ke <b>Operational View</b> di panel kiri).</i>
            </div>
            """,
            unsafe_allow_html=True,
        )

        exec_nav = st.radio(
            "Navigasi Tampilan Eksekutif:",
            [
                "📡 1. Radar Strategis Portofolio & Konsentrasi (DETECT)",
                "⏳ 2. Kualitas Angkatan Pencairan (Vintage MOB-6/9) & Factoring",
                "🛡️ 3. Jaminan Kualitas Data, Bukti Backtest & Kamus Eksekutif",
                "📥 4. Integrasi / Unggah Data Baru (CSV / Excel)",
            ],
            horizontal=True,
        )

        if exec_nav.startswith("📡"):
            if fallback_toggle:
                fb_sub = fb_kskc[fb_kskc["snapshot_date"] == sel_month].sort_values("early_1_30_gross_ratio_pct", ascending=False)
                med_val = float(fb_sub["cross_kskc_median_early_pct"].iloc[0]) if len(fb_sub) > 0 else 0.0
                fig_fb = px.bar(
                    fb_sub,
                    x="kskc_code",
                    y="early_1_30_gross_ratio_pct",
                    color="fallback_benchmark_status",
                    color_discrete_map={
                        "Above Cross-KSKC Median + MoM Rising (Mode Pemantauan Awal)": CRIMSON,
                        "Within Cross-KSKC Peer Range": CYAN,
                    },
                )
                fig_fb.add_hline(y=med_val, line_dash="dash", line_color="#FDE68A", annotation_text=f"Median Peer ({med_val:.2f}%)")
                style_hud_figure(fig_fb, f"Mode Fallback Eksekutif: Rasio 1–30 DPD Cabang vs Median ({med_val:.2f}%)", height=360, show_bottom_legend=True)
                st.plotly_chart(fig_fb, width="stretch")
            else:
                ec1, ec2 = st.columns([1.05, 1.15])
                with ec1:
                    kri_exec = st.selectbox(
                        "Indikator Tren Peringatan Dini Komite:",
                        [
                            "Eskalasi Serius ≥31 Hari (11–30 → 31–60 DPD)",
                            "Arus Tunggakan Baru (0 DPD → 1–10 DPD)",
                            "Masuk DPK Awal (1–10 DPD → 11–30 DPD)",
                        ],
                    )
                    if "0 DPD" in kri_exec:
                        c1m, c3m, bcfg = "new_delinq_0_to_1_10_pct", "new_delinq_0_to_1_10_pct_3m_pooled", b_new
                    elif "1–10 DPD" in kri_exec:
                        c1m, c3m, bcfg = "roll_1_10_to_11_30_pct", "roll_1_10_to_11_30_pct_3m_pooled", meta["calibrated_percentile_bands"]["roll_1_10_to_11_30_pct"]
                    else:
                        c1m, c3m, bcfg = "roll_11_30_to_31_60_pct", "roll_11_30_to_31_60_pct_3m_pooled", b_r31
                    if c3m not in ew_series.columns:
                        c3m = c1m

                    ymax = max(float(ew_series[c1m].max()), float(ew_series[c3m].max()), bcfg["p90_action"]) * 1.18
                    fig_ets = go.Figure()
                    fig_ets.add_hrect(y0=bcfg["p75_watch"], y1=bcfg["p90_action"], fillcolor=AMBER, opacity=0.11, line_width=0)
                    fig_ets.add_hrect(y0=bcfg["p90_action"], y1=ymax, fillcolor=CRIMSON, opacity=0.13, line_width=0)
                    fig_ets.add_trace(go.Scatter(x=ew_series["origin_month"], y=ew_series[c1m], mode="lines+markers", name="1 Bulan (1M)", line=dict(color="#94A3B8", width=1.5, dash="dot")))
                    fig_ets.add_trace(go.Scatter(x=ew_series["origin_month"], y=ew_series[c3m], mode="lines+markers", name="3 Bulan (3M Pooled)", line=dict(color=CYAN, width=3.0), fill="tozeroy", fillcolor="rgba(0,229,255,0.08)"))
                    fig_ets.add_hline(y=bcfg["p75_watch"], line_dash="dash", line_color=AMBER, annotation_text=f"WATCH P75 ({bcfg['p75_watch']}%)", annotation_position="bottom left", annotation_font_color="#FDE68A")
                    fig_ets.add_hline(y=bcfg["p90_action"], line_dash="dot", line_color=CRIMSON, annotation_text=f"ACTION P90 ({bcfg['p90_action']}%)", annotation_position="top left", annotation_font_color="#FDA4AF")
                    style_hud_figure(fig_ets, f"Tren Portofolio vs Ambang Historis — {kri_exec.split('(')[0].strip()}", height=365, y_title="% Saldo Pokok Asal", show_bottom_legend=True, y_range=[0, ymax])
                    st.plotly_chart(fig_ets, width="stretch")
                    render_reading_guide(
                        "Garis biru terang (<b>3M Pooled</b>) menyaring fluktuasi sesaat. Latar kuning = zona <b>WATCH</b>, latar merah = zona <b>ACTION</b>.",
                        "Jika garis biru terang menembus zona merah, minta tim Operasional melaporkan 5 cabang &amp; grup debitur P1 pemicunya.",
                    )

                with ec2:
                    buckets_order = ["0_0_DPD", "1_01_10_DPD", "2_11_30_DPD", "3_31_60_DPD", "4_61_90_DPD", "5_GT_90_DPD", "7_PAID_OFF"]
                    sub_3m = rr_ci[(rr_ci["window_mode"] == "3M_ROLLING") & (rr_ci["origin_month"] == sel_om) & (rr_ci["product_scheme"] == sel_scheme_mvs)]
                    piv_e = sub_3m.pivot(index="origin_bucket", columns="dest_bucket", values="roll_rate_bal_pct").reindex(index=buckets_order[:-1], columns=buckets_order).fillna(0.0)
                    piv_en = sub_3m.pivot(index="origin_bucket", columns="dest_bucket", values="origin_contract_n").reindex(index=buckets_order[:-1], columns=buckets_order).fillna(0).astype(int)
                    ann_e = [[f"{piv_e.iloc[i,j]:.1f}%{'*' if 0 < int(piv_en.iloc[i,0]) < 5 else ''}" for j in range(piv_e.shape[1])] for i in range(piv_e.shape[0])]
                    fig_ehm = go.Figure(go.Heatmap(
                        z=piv_e.values,
                        x=[SHORT_AXIS[c] for c in piv_e.columns],
                        y=[SHORT_AXIS[r] for r in piv_e.index],
                        text=ann_e,
                        texttemplate="%{text}",
                        textfont={"size": 10, "color": "#F8FAFC"},
                        colorscale=[[0.0, "#091326"], [0.2, "#0F294A"], [0.5, "#0284C7"], [0.8, "#00E5FF"], [1.0, "#10B981"]],
                        zmin=0, zmax=100,
                    ))
                    style_hud_figure(fig_ehm, f"Peta Perpindahan Saldo 3M Pooled (Asal {sel_om})", height=405)
                    fig_ehm.update_layout(yaxis_autorange="reversed", xaxis=dict(tickangle=0), margin=dict(l=14, r=14, t=44, b=36))
                    st.plotly_chart(fig_ehm, width="stretch")
                    render_reading_guide(
                        "Baris = posisi DPD bulan lalu; Kolom = posisi bulan ini. Angka di kanan diagonal menunjukkan porsi saldo yang memburuk.",
                        "Fokuskan perhatian Komite pada baris <code>11–30d</code> yang bergeser ke <code>31–60d</code> karena menjadi pintu masuk pemburukan kredit.",
                    )

                # High-Level Sector & Top Branch Macro Summary for Executives
                es1, es2 = st.columns(2)
                with es1:
                    sec_agg = f_bridge.groupby("economic_sector").agg(
                        pokok=("total_principal_ojk_juta", "sum"),
                        dpk=("principal_dpk_proxy_11_90_juta", "sum"),
                    ).reset_index().sort_values("pokok", ascending=True)
                    fig_sec = px.bar(sec_agg, x="pokok", y="economic_sector", orientation="h", color_discrete_sequence=[ELEC_BLUE])
                    style_hud_figure(fig_sec, "Konsentrasi Pokok Pembiayaan per Sektor Ekonomi (Rp Juta)", height=260)
                    st.plotly_chart(fig_sec, width="stretch")
                with es2:
                    br_dpk = f_bridge.groupby("kskc_code").agg(dpk=("principal_dpk_proxy_11_90_juta", "sum")).reset_index().sort_values("dpk", ascending=True).tail(7)
                    fig_br = px.bar(br_dpk, x="dpk", y="kskc_code", orientation="h", color_discrete_sequence=[AMBER])
                    style_hud_figure(fig_br, "Top 7 Cabang dengan Saldo DPK (11–90 DPD) Terbesar (Rp Juta)", height=260)
                    st.plotly_chart(fig_br, width="stretch")

        elif exec_nav.startswith("⏳"):
            vc1, vc2 = st.columns([1.2, 1.0])
            with vc1:
                if len(vintage) > 0:
                    v_sub = vintage if sel_scheme_mvs in ("ALL_PORTFOLIO", "FACTORING") else vintage[vintage["product_scheme"] == sel_scheme_mvs]
                    v_grp = v_sub.groupby(["vintage_month", "mob"]).agg(init_p=("observed_initial_principal_juta", "sum"), ev11_p=("ever_11dpd_init_principal_juta", "sum")).reset_index()
                    v_grp["rate"] = v_grp["ev11_p"] / v_grp["init_p"].replace(0, np.nan) * 100.0
                    c_show = sorted(v_grp["vintage_month"].unique())[-6:]
                    fig_v = px.line(v_grp[v_grp["vintage_month"].isin(c_show)], x="mob", y="rate", color="vintage_month", markers=True, color_discrete_sequence=[CYAN, EMERALD, AMBER, VIOLET, CRIMSON, "#F472B6"])
                    fig_v.add_vline(x=6, line_dash="dash", line_color=AMBER, annotation_text="MOB-6")
                    fig_v.add_vline(x=9, line_dash="dash", line_color=CRIMSON, annotation_text="MOB-9")
                    style_hud_figure(fig_v, "Kualitas 6 Kohort Pencairan Terakhir (% Pernah ≥11 DPD)", height=350, x_title="Bulan Angsuran (MOB)", y_title="Kumulatif ≥11 DPD (%)")
                    st.plotly_chart(fig_v, width="stretch")
                else:
                    st.info("Tidak ada kontrak non-Factoring bertenor ≥9 bulan pada dataset ini.")
            with vc2:
                f_sub = fact[fact["snapshot_date"] == sel_month].sort_values("factoring_principal_juta", ascending=False)
                st.markdown("##### 🧾 Ringkasan Eksposur Payor Anjak Piutang (*Factoring*)")
                st.dataframe(f_sub, width="stretch", hide_index=True, height=320)

        elif exec_nav.startswith("🛡️"):
            kpis = meta["kpis"]
            c_a, c_b = st.columns([1.0, 1.2])
            with c_a:
                bt_df = pd.DataFrame([
                    ("KPI-A1: Precision (↑)", "Cara Naif (1–30 DPD)", kpis["KPI_A1_naive_baseline_precision_pct"]),
                    ("KPI-A1: Precision (↑)", "MVS DETECT v1.0.0", kpis["KPI_A1_alert_precision_pct"]),
                    ("KPI-A3: Alarm Palsu (↓)", "Cara Naif (1–30 DPD)", kpis["KPI_A3_naive_baseline_far_pct"]),
                    ("KPI-A3: Alarm Palsu (↓)", "MVS DETECT v1.0.0", kpis["KPI_A3_false_alarm_rate_pct"]),
                ], columns=["Metrik", "Pendekatan", "Persentase (%)"])
                fig_bt = px.bar(bt_df, x="Metrik", y="Persentase (%)", color="Pendekatan", barmode="group", text="Persentase (%)", color_discrete_map={"Cara Naif (1–30 DPD)": "#64748B", "MVS DETECT v1.0.0": CYAN})
                fig_bt.update_traces(texttemplate="%{text:.2f}%", textposition="outside", textfont=dict(color="#F8FAFC"))
                style_hud_figure(fig_bt, "Keunggulan Ketepatan Sinyal MVS vs Cara Lama", height=320, show_bottom_legend=True, y_range=[0, max(45.0, kpis["KPI_A1_alert_precision_pct"] * 1.3)])
                st.plotly_chart(fig_bt, width="stretch")
            with c_b:
                rec = dq["basis_reconciliation_latest_juta"]
                rec_df = pd.DataFrame([
                    ("Piutang Bruto (Basis DPD)", rec["gross_receivable_total_juta"], "Penyebut umur DPD laporan keuangan"),
                    ("— Umur 1–30 DPD (Bruto)", rec["gross_1_30_dpd_juta"], "1–10 DPD (Lancar OJK) + 11–30 DPD (DPK Awal)"),
                    ("— Umur 31–90 DPD (Bruto)", rec["gross_31_90_dpd_juta"], "Ambang pemburukan operasional"),
                    ("Pokok Pembiayaan (Basis OJK)", rec["ojk_principal_total_juta"], "Penyebut Lancar, DPK, & NPF Gross"),
                    ("— DPK Proxy (11–90 DPD Pokok)", rec["ojk_dpk_proxy_11_90_principal_juta"], "Perkiraan DPK berbasis DPD"),
                    ("— NPF Gross (>90 DPD Pokok)", rec["ojk_npf_gt_90_principal_juta"], "Pembiayaan bermasalah vs limit ≤5%"),
                    ("Ref. Stage 2 PSAK 109 (Bruto)", rec["psak109_stage2_gross_ref_juta"], "Referensi akuntansi read-only"),
                ], columns=["Basis Metrik", "Saldo (Rp Juta)", "Keterangan Tata Kelola"])
                st.dataframe(rec_df, width="stretch", hide_index=True, height=315)
        else:
            render_data_upload_studio()

    # =========================================================================
    # PERSONA B: OPERATIONAL VIEW (ANALIS RMIS, CREDIT REVIEW & CABANG RLS)
    # =========================================================================
    else:
        if is_branch_rls and locked_branch:
            st.markdown(
                f'<div class="rls-banner">🔐 <b>ROW-LEVEL SECURITY (RLS) AKTIF — WILAYAH {html.escape(locked_branch)}:</b> '
                f'Sesuai tata kelola akses data (<code>USERNAME() ↔ KSKC</code>), tampilan operasional ini otomatis mengunci seluruh tabel dan grafik '
                f'<b>hanya pada grup debitur di cabang {html.escape(locked_branch)}</b>.</div>',
                unsafe_allow_html=True,
            )

        ops_nav = st.radio(
            "Navigasi Meja Kerja Operasional:",
            [
                "🎯 1. Diagnosa Segmen & Antrean Prioritas 3×3 (P1–P4)",
                "🔬 2. Inspektur Roll-Rate (95% CI), Payor & Simulator Kuantil",
                "📥 3. Tambah / Unggah Data Asli (CSV / Excel Studio)",
                "🗄️ 4. Kode Read-Only SQL Views & Kamus Teknis",
            ],
            horizontal=True,
        )

        if ops_nav.startswith("🎯"):
            with st.container(border=True):
                flt1, flt2, flt3 = st.columns([1.15, 1.05, 1.0])
                with flt1:
                    if is_branch_rls and locked_branch:
                        st.text_input("🔐 Filter Cabang (Terkunci oleh RLS):", value=locked_branch, disabled=True)
                        rls_choice = locked_branch
                    else:
                        all_k = ["ALL (Kantor Pusat — Semua Cabang)"] + avail_kskc
                        rls_choice = st.selectbox("🏢 Saring Cabang / KSKC:", all_k, index=0)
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
            if is_branch_rls and locked_branch:
                f_prio = f_prio[f_prio["kskc_code"] == locked_branch]
            elif not str(rls_choice).startswith("ALL "):
                f_prio = f_prio[f_prio["kskc_code"] == rls_choice]
            if sec_choice != "ALL_SECTORS":
                f_prio = f_prio[f_prio["economic_sector"] == sec_choice]

            ew_queue = f_prio[f_prio["signal_tier"].isin(["S1 (1–10 DPD)", "S2 (11–30 DPD)", "S3 (31–90 DPD)"])].copy()
            p1_cnt = int((ew_queue["priority_class"].str.startswith("P1")).sum())
            p1_exp = float(ew_queue.loc[ew_queue["priority_class"].str.startswith("P1"), "group_principal_juta"].sum())
            fb_now = fb_kskc[fb_kskc["snapshot_date"] == sel_month]
            peer_med = float(fb_now["cross_kskc_median_early_pct"].iloc[0]) if len(fb_now) > 0 else 0.0
            cur_early_pct = gross_1_30 / max(1.0, tot_gross) * 100.0

            render_hud_kpi_grid(
                [
                    {
                        "label": "Grup Debitur Masuk Radar (1–90 DPD)",
                        "val": f"{len(ew_queue)} Grup",
                        "sub": f"Dari {len(f_prio)} grup korporasi aktif pada filter ini",
                        "badge": "ONE-OBLIGOR",
                        "badge_bg": "rgba(0, 229, 255, 0.16)",
                        "badge_fg": CYAN,
                        "accent": CYAN,
                    },
                    {
                        "label": "Prioritas Utama P1 (Tinjau Segera)",
                        "val": f"{p1_cnt} Grup",
                        "sub": f"Total Eksposur Pokok P1: {fmt_rp(p1_exp)}",
                        "badge": "🔴 PRIORITAS #1",
                        "badge_bg": "rgba(244, 63, 94, 0.22)",
                        "badge_fg": "#FDA4AF",
                        "accent": CRIMSON,
                    },
                    {
                        "label": "Rasio Dini 1–30 DPD vs Median Cabang",
                        "val": f"{cur_early_pct:.2f}%",
                        "sub": f"Median Peer Nasional: {peer_med:.2f}% ({'Di Atas Median' if cur_early_pct > peer_med else 'Terjaga ≤ Median'})",
                        "badge": "BENCHMARK PEER",
                        "badge_bg": "rgba(16, 185, 129, 0.20)",
                        "badge_fg": "#6EE7B7",
                        "accent": AMBER if cur_early_pct > peer_med else EMERALD,
                    },
                ]
            )

            g1, g2 = st.columns(2)
            with g1:
                diag_k = f_prio[f_prio["group_worst_dpd"] >= 1].groupby("kskc_code").agg(early_risk_principal=("group_principal_juta", "sum")).reset_index().sort_values("early_risk_principal", ascending=True).tail(8)
                fig_dk = px.bar(diag_k, x="early_risk_principal", y="kskc_code", orientation="h", color_discrete_sequence=[CYAN])
                style_hud_figure(fig_dk, "Top Cabang Penyumbang Saldo Menunggak (≥1 DPD)", height=255, x_title="Pokok (Rp Juta)")
                st.plotly_chart(fig_dk, width="stretch")
            with g2:
                r96_agg = f_prio[f_prio["group_worst_dpd"] >= 1].groupby("rule96_grade").agg(pokok_juta=("group_principal_juta", "sum"), grup_cnt=("masked_group_id", "count")).reset_index()
                fig_r96 = px.bar(r96_agg, x="rule96_grade", y="pokok_juta", text="grup_cnt", color_discrete_sequence=[VIOLET])
                fig_r96.update_traces(textposition="outside", textfont=dict(color="#F8FAFC"))
                style_hud_figure(fig_r96, "Saldo Menunggak per Grading Rule 96 (Angka = Grup)", height=255, y_range=[0, max(100.0, float(r96_agg["pokok_juta"].max()) * 1.25) if len(r96_agg) > 0 else 100.0])
                st.plotly_chart(fig_r96, width="stretch")

            p1, p2 = st.columns([0.92, 1.58])
            with p1:
                mat_counts = ew_queue.pivot_table(index="signal_tier", columns="exposure_tier", values="masked_group_id", aggfunc="count").reindex(
                    index=["S3 (31–90 DPD)", "S2 (11–30 DPD)", "S1 (1–10 DPD)"],
                    columns=["E1 (< P50)", "E2 (P50–<P80)", "E3 (>= P80)"],
                ).fillna(0).astype(int)
                labels_3x3 = [
                    [f"P2<br>({mat_counts.iloc[0,0]} grup)", f"P1<br>({mat_counts.iloc[0,1]} grup)", f"P1<br>({mat_counts.iloc[0,2]} grup)"],
                    [f"P3<br>({mat_counts.iloc[1,0]} grup)", f"P2<br>({mat_counts.iloc[1,1]} grup)", f"P1<br>({mat_counts.iloc[1,2]} grup)"],
                    [f"P4<br>({mat_counts.iloc[2,0]} grup)", f"P3<br>({mat_counts.iloc[2,1]} grup)", f"P2<br>({mat_counts.iloc[2,2]} grup)"],
                ]
                fig_m = go.Figure(go.Heatmap(
                    z=[[3, 4, 4], [2, 3, 4], [1, 2, 3]],
                    x=["E1 (<P50)", "E2 (P50–P80)", "E3 (≥P80)"],
                    y=["S3 (31–90d)", "S2 (11–30d)", "S1 (1–10d)"],
                    text=labels_3x3,
                    texttemplate="<b>%{text}</b>",
                    textfont={"size": 11, "color": "#FFFFFF"},
                    colorscale=[[0.0, "#1E293B"], [0.33, "#0369A1"], [0.66, "#B45309"], [1.0, "#BE123C"]],
                    showscale=False,
                ))
                style_hud_figure(fig_m, "Peta Prioritas 3×3 (Sinyal × Eksposur)", height=285)
                fig_m.update_layout(yaxis_autorange="reversed")
                st.plotly_chart(fig_m, width="stretch")
                render_reading_guide(
                    "Kotak merah <b>P1</b> di kanan-atas berisi grup bersaldo besar dengan tunggakan mulai serius.",
                    "Hubungi &amp; tinjau grup <b>P1</b> paling awal; klik baris grup di tabel kanan untuk memeriksa riwayat 18 bulannya.",
                )

            with p2:
                disp_q = ew_queue.copy()
                if prio_filter != prio_tiers[0]:
                    disp_q = disp_q[disp_q["priority_class"] == prio_filter]
                disp_q = disp_q.sort_values(["priority_class", "group_principal_juta"], ascending=[True, False]).reset_index(drop=True)
                table_cols = [
                    "priority_class", "masked_group_id", "kskc_code", "economic_sector",
                    "group_worst_dpd", "group_principal_juta", "audit_reason_2col",
                    "rule96_grade", "followup_status_readonly",
                ]
                st.markdown("##### 👇 Daftar Antrean Tinjauan Manusia — **Klik Baris Grup untuk Inspeksi 18 Bulan!**")
                sel_event = st.dataframe(
                    disp_q[table_cols],
                    column_config={
                        "priority_class": "Prioritas",
                        "masked_group_id": "ID Grup",
                        "kskc_code": "Cabang",
                        "economic_sector": "Sektor",
                        "group_worst_dpd": st.column_config.ProgressColumn("DPD Terburuk", format="%d hr", min_value=0, max_value=90),
                        "group_principal_juta": st.column_config.NumberColumn("Pokok Grup", format="Rp %,.0f Jt"),
                        "audit_reason_2col": "Alasan Matriks",
                        "rule96_grade": "Rule 96",
                        "followup_status_readonly": "Tindak Lanjut",
                    },
                    width="stretch",
                    hide_index=True,
                    height=250,
                    on_select="rerun",
                    selection_mode="single-row",
                    key="prio_queue_table",
                )
                st.download_button(
                    label=f"📥 Unduh Antrean Kerja Ini ({len(disp_q)} Grup — Masked CSV, 0% PII)",
                    data=disp_q[table_cols].to_csv(index=False).encode("utf-8"),
                    file_name=f"antrean_prioritas_rmis_{sel_month}.csv",
                    mime="text/csv",
                )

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
                            <div style="font-family:'JetBrains Mono',monospace;font-size:0.71rem;font-weight:800;color:{CYAN};">
                                🔍 PROFIL ONE-OBLIGOR GRUP TERPILIH
                            </div>
                            <div style="font-family:'JetBrains Mono',monospace;font-size:1.26rem;font-weight:800;color:#FFFFFF;margin:5px 0 7px 0;">
                                {html.escape(sel_gid)} &nbsp;<span style="color:{CRIMSON};">[{html.escape(str(g_row['priority_class']).split(' ')[0])}]</span>
                            </div>
                            <div style="font-size:0.80rem;color:#CBD5E1;line-height:1.62;">
                                • <b>Cabang &amp; Sektor:</b> {html.escape(str(g_row['kskc_code']))} — {html.escape(str(g_row['economic_sector']))}<br>
                                • <b>Pokok / Bruto Grup:</b> {fmt_rp(float(g_row['group_principal_juta']))} / {fmt_rp(float(g_row['group_gross_juta']))}<br>
                                • <b>Kontrak Aktif:</b> {int(g_row['active_contracts_in_group'])} kontrak ({html.escape(str(g_row['active_schemes']))})<br>
                                • <b>Agunan &amp; Rule 96:</b> {html.escape(str(g_row['collateral_brands']))} · {html.escape(str(g_row['rule96_grade']))}<br>
                                • <b>Dasar Prioritas:</b> <code>{html.escape(str(g_row['audit_reason_2col']))}</code><br>
                                • <b>Status Tindak Lanjut:</b> {html.escape(str(g_row['followup_status_readonly']))}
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
                    fig_gh.add_trace(go.Scatter(x=g_hist["snapshot_date"], y=g_hist["group_worst_dpd"], mode="lines+markers", line=dict(color=CYAN, width=3.0), fill="tozeroy", fillcolor="rgba(0,229,255,0.08)"))
                    fig_gh.add_hline(y=11, line_dash="dash", line_color=AMBER, annotation_text="DPK (11 Hr)")
                    fig_gh.add_hline(y=31, line_dash="dot", line_color=CRIMSON, annotation_text="Serius (31 Hr)")
                    style_hud_figure(fig_gh, f"Rekam Jejak Keterlambatan Grup — {sel_gid}", height=240, y_title="Worst DPD (Hari)", y_range=[0, y_top])
                    st.plotly_chart(fig_gh, width="stretch")

        elif ops_nav.startswith("🔬"):
            with st.container(border=True):
                oc1, oc2 = st.columns(2)
                with oc1:
                    win_choice = st.radio("Mode Jendela Roll-Rate:", ["3M_ROLLING (3 Bulan Bergulir)", "1M_SINGLE (Bulanan Murni)"], horizontal=True)
                with oc2:
                    basis_choice = st.radio("Basis & 95% CI:", ["Saldo Pokok (Bootstrap CI)", "Jumlah Kontrak (Wilson CI)"], horizontal=True)

            w_code = "1M_SINGLE" if "1M_SINGLE" in win_choice else "3M_ROLLING"
            is_bal = "Saldo" in basis_choice
            val_col = "roll_rate_bal_pct" if is_bal else "roll_rate_cnt_pct"
            lo_col = "bootstrap_bal_ci95_low" if is_bal else "wilson_cnt_ci95_low"
            hi_col = "bootstrap_bal_ci95_high" if is_bal else "wilson_cnt_ci95_high"
            buckets_order = ["0_0_DPD", "1_01_10_DPD", "2_11_30_DPD", "3_31_60_DPD", "4_61_90_DPD", "5_GT_90_DPD", "7_PAID_OFF"]

            sub_ci = rr_ci[(rr_ci["window_mode"] == w_code) & (rr_ci["origin_month"] == sel_om) & (rr_ci["product_scheme"] == sel_scheme_mvs)].copy()
            insp_bucket = st.radio(
                "Pilih Kelompok DPD Asal untuk Memeriksa Distribusi Tujuan & Kumis 95% CI:",
                options=buckets_order[:-1],
                index=2,
                horizontal=True,
                format_func=lambda b: BUCKET_LABELS.get(b, b),
            )
            b_slice = sub_ci[sub_ci["origin_bucket"] == insp_bucket].copy()
            b_slice["dest_label"] = b_slice["dest_bucket"].map(BUCKET_LABELS)
            b_slice["err_plus"] = (b_slice[hi_col] - b_slice[val_col]).clip(lower=0.0)
            b_slice["err_minus"] = (b_slice[val_col] - b_slice[lo_col]).clip(lower=0.0)
            n_b = int(b_slice["origin_contract_n"].iloc[0]) if len(b_slice) > 0 else 0

            fig_ci = go.Figure(go.Bar(
                x=b_slice["dest_label"],
                y=b_slice[val_col],
                text=[f"{v:.1f}%" for v in b_slice[val_col]],
                textposition="outside",
                textfont=dict(color="#F8FAFC"),
                marker_color=[EMERALD if ("0 DPD" in d or "Lunas" in d) else (AMBER if ("1–10" in d or "11–30" in d) else CRIMSON) for d in b_slice["dest_label"]],
                error_y=dict(type="data", symmetric=False, array=b_slice["err_plus"], arrayminus=b_slice["err_minus"], color=CYAN, thickness=1.8, width=6),
            ))
            style_hud_figure(fig_ci, f"Distribusi Tujuan dari {BUCKET_LABELS[insp_bucket]} (n={n_b} Kontrak + 95% CI)", height=275, y_title="Transisi (%)", y_range=[0, 115])
            st.plotly_chart(fig_ci, width="stretch")

            st.markdown("##### 🎛️ Simulator Kalibrasi Kuantil Peringatan (*What-If Lab Analis RMIS*)")
            sc1, sc2, sc3 = st.columns([1.2, 1.0, 1.0])
            with sc1:
                sim_lbl = st.selectbox("Indikator KRI:", [
                    "new_delinq_0_to_1_10_pct — Arus Baru 0 → 1–10 DPD",
                    "roll_1_10_to_11_30_pct_3m_pooled — Masuk DPK Awal 1–10 → 11–30 DPD",
                    "roll_11_30_to_31_60_pct_3m_pooled — Eskalasi ≥31 DPD",
                ])
            with sc2:
                qw = st.slider("Kuantil WATCH:", 60, 85, 75, 5)
            with sc3:
                qa = st.slider("Kuantil ACTION:", 80, 95, 90, 5)
            scol = sim_lbl.split(" ")[0]
            if scol not in ew_series.columns:
                scol = scol.replace("_3m_pooled", "")
            svals = ew_series[scol].dropna()
            w_cut = round(float(np.percentile(svals, qw)), 2) if len(svals) > 0 else 3.0
            a_cut = round(float(np.percentile(svals, max(qw + 5, qa))), 2) if len(svals) > 0 else 5.0
            fig_sim = go.Figure(go.Bar(
                x=ew_series["origin_month"], y=ew_series[scol],
                marker_color=[CRIMSON if v >= a_cut else (AMBER if v >= w_cut else CYAN) for v in ew_series[scol]],
            ))
            fig_sim.add_hline(y=w_cut, line_dash="dash", line_color=AMBER, annotation_text=f"Watch P{qw} ({w_cut}%)")
            fig_sim.add_hline(y=a_cut, line_dash="dot", line_color=CRIMSON, annotation_text=f"Action P{max(qw+5, qa)} ({a_cut}%)")
            style_hud_figure(fig_sim, f"Simulasi Frekuensi Sinyal Bulanan pada P{qw} / P{max(qw+5, qa)}", height=275)
            st.plotly_chart(fig_sim, width="stretch")

        elif ops_nav.startswith("📥"):
            render_data_upload_studio()

        else:
            st.markdown("##### 🗄️ Transparansi Kode Read-Only SQL Analytical Views (`sql/rmis_analytical_views.sql`)")
            st.markdown(f'<div class="hud-sql-box">{html.escape(sql_code)}</div>', unsafe_allow_html=True)
            st.markdown("##### 📋 Profil Kelengkapan Kolom Data Aktif (% Non-Null)")
            st.dataframe(dq_comp, width="stretch", hide_index=True)

    st.markdown(
        '<div class="hud-footer">'
        "<b>AURA RMIS (Actionable Unified Risk Analytics) — SANF Case Study MVS v1.0.0</b> &nbsp;·&nbsp; "
        "Executive &amp; Operational Views + In-Memory CSV/Excel BYOD Adapter (0% PII) &nbsp;·&nbsp; "
        "Muhammad Ad'hiya Hartono (Statistika, Universitas Brawijaya)"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
