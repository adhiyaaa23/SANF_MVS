#!/usr/bin/env python3
"""
app_rmis_poc.py — AURA RMIS (Actionable Unified Risk Analytics) — SANF Case Study MVS v1.0.0

Refined, minimalist dark FinTech UI/UX:
- Calm obsidian-slate surface hierarchy with 1px hairline borders & zero emoji clutter
- Subtle precision boot loader (1.35s non-blocking CSS)
- Role-Based Access Gate separating Executive View vs Operational View (+ Branch RLS)
- Live In-Memory BYOD CSV/Excel Data Ingestion with PII Auto-Shield & Dynamic Backtesting
- Clear, understated inline usage & chart-reading micro-captions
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

# Minimalist FinTech Palette (restrained neutral slate + semantic signal accents only)
BG_CANVAS = "#080C14"
BG_SURFACE = "#0E1524"
BG_ELEVATED = "#131C2E"
ACCENT = "#22D3EE"
SLATE_LINE = "#64748B"
EMERALD = "#10B981"
AMBER = "#F59E0B"
ROSE = "#F43F5E"
BLUE_MUTED = "#38BDF8"

ROLE_PROFILES = [
    "Executive View — Direksi & Komite Manajemen Risiko",
    "Operational View (Kantor Pusat) — Analis RMIS & Credit Review",
    "Operational View (Cabang / RLS) — Kepala KSKC Daerah",
]

EXEC_TABS = [
    "Overview & Radar",
    "Vintage & Factoring",
    "Audit & Rekonsiliasi",
    "Integrasi Data",
]

OPS_TABS = [
    "Prioritas & Diagnosa",
    "Analitik Roll-Rate",
    "Integrasi Data",
    "SQL & Kamus",
]

BUCKET_LABELS = {
    "0_0_DPD": "0 DPD (Lancar)",
    "1_01_10_DPD": "1–10 DPD (Dini)",
    "2_11_30_DPD": "11–30 DPD (DPK Awal)",
    "3_31_60_DPD": "31–60 DPD",
    "4_61_90_DPD": "61–90 DPD",
    "5_GT_90_DPD": ">90 DPD (NPF)",
    "7_PAID_OFF": "Lunas",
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
    "ALL_PORTFOLIO": "Seluruh Portofolio",
    "FINANCE_LEASE": "Sewa Pembiayaan (Finance Lease)",
    "CONSUMER_FINANCING": "Pembiayaan Konsumen Produktif",
    "FACTORING": "Anjak Piutang (Factoring 1–6 Bln)",
    "WORKING_CAPITAL": "Modal Kerja (Working Capital)",
}

AURA_SVG_MARK = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'xmlns="http://www.w3.org/2000/svg" style="flex-shrink:0;">'
    '<circle cx="12" cy="12" r="9" stroke="#22D3EE" stroke-width="1.6" stroke-opacity="0.55"/>'
    '<circle cx="12" cy="12" r="5" stroke="#22D3EE" stroke-width="1.6"/>'
    '<circle cx="12" cy="12" r="1.8" fill="#22D3EE"/>'
    "</svg>"
)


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
    with st.spinner("Menyiapkan data analitik AURA RMIS..."):
        _load_script_module("gen_dw", ROOT / "01_generate_synthetic_dw.py").build_synthetic_warehouse()
        _load_script_module("sql_bt", ROOT / "02_sql_views_and_backtest.py").run_pipeline()
        mod03 = _load_script_module("build_pack", ROOT / "03_build_mvs_tableau_and_excel.py")
        if hasattr(mod03, "main"):
            mod03.main()


def inject_minimalist_css() -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

            html, body, [class*="css"] {{
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                -webkit-font-smoothing: antialiased;
            }}
            .stApp {{
                background-color: {BG_CANVAS};
                background-image: radial-gradient(ellipse 80% 45% at 50% -15%, rgba(34, 211, 238, 0.055), transparent);
            }}
            .block-container {{
                padding-top: 0.75rem !important;
                padding-bottom: 2.5rem;
                max-width: 1380px;
            }}
            section[data-testid="stSidebar"] {{
                background-color: #0A0F1A;
                border-right: 1px solid rgba(255, 255, 255, 0.06);
            }}

            /* Cleanly hide right-side Streamlit chrome while preserving sidebar toggle */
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
                height: 2.1rem !important;
            }}
            [data-testid="stToolbar"] {{
                background: transparent !important;
            }}
            [data-testid="stExpandSidebarButton"],
            [data-testid="collapsedControl"] {{
                pointer-events: auto !important;
                visibility: visible !important;
                display: inline-flex !important;
                background: {BG_SURFACE} !important;
                border: 1px solid rgba(255, 255, 255, 0.12) !important;
                border-radius: 6px !important;
                color: #CBD5E1 !important;
            }}
            [data-testid="stExpandSidebarButton"]:hover {{
                border-color: rgba(34, 211, 238, 0.45) !important;
                color: #FFFFFF !important;
            }}

            /* =========================================================
               MINIMALIST PRECISION BOOT LOADER (1.35s NON-BLOCKING)
               ========================================================= */
            @keyframes bootFade {{
                0%, 70% {{ opacity: 1; visibility: visible; }}
                100% {{ opacity: 0; visibility: hidden; pointer-events: none; }}
            }}
            @keyframes ringRotate {{
                0% {{ transform: rotate(0deg); }}
                100% {{ transform: rotate(360deg); }}
            }}
            @keyframes lineProgress {{
                0% {{ width: 0%; }}
                75%, 100% {{ width: 100%; }}
            }}
            .aura-boot {{
                position: fixed;
                inset: 0;
                z-index: 999999;
                background: {BG_CANVAS};
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                animation: bootFade 1.45s cubic-bezier(0.4, 0, 0.2, 1) forwards;
            }}
            .aura-spinner {{
                width: 36px;
                height: 36px;
                border-radius: 50%;
                border: 1.5px solid rgba(255, 255, 255, 0.08);
                border-top-color: {ACCENT};
                animation: ringRotate 0.85s linear infinite;
                margin-bottom: 16px;
            }}
            .aura-boot-brand {{
                font-size: 0.92rem;
                font-weight: 600;
                color: #F8FAFC;
                letter-spacing: 0.14em;
                text-transform: uppercase;
                margin-bottom: 6px;
            }}
            .aura-boot-meta {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.72rem;
                color: #64748B;
                margin-bottom: 16px;
            }}
            .aura-boot-track {{
                width: 200px;
                height: 2px;
                background: rgba(255, 255, 255, 0.07);
                border-radius: 2px;
                overflow: hidden;
            }}
            .aura-boot-bar {{
                height: 100%;
                background: {ACCENT};
                animation: lineProgress 1.1s ease-out forwards;
            }}

            /* =========================================================
               ROLE-DISTINCT POST-LOGIN WELCOME LOADERS
               ========================================================= */
            @keyframes ringCounter {{
                0% {{ transform: rotate(360deg); }}
                100% {{ transform: rotate(0deg); }}
            }}
            @keyframes cellPulseA {{
                0%, 100% {{ opacity: 0.30; }}
                50% {{ opacity: 1; }}
            }}
            @keyframes cellPulseB {{
                0%, 100% {{ opacity: 0.95; }}
                50% {{ opacity: 0.35; }}
            }}
            @keyframes shieldDash {{
                0% {{ stroke-dashoffset: 160; }}
                70%, 100% {{ stroke-dashoffset: 0; }}
            }}
            .aura-welcome-overlay {{
                position: fixed;
                inset: 0;
                z-index: 999998;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }}
            .aura-welcome-overlay.theme-exec {{
                background: radial-gradient(circle at 50% 35%, rgba(34, 211, 238, 0.09), transparent 55%), {BG_CANVAS};
            }}
            .aura-welcome-overlay.theme-ops-hq {{
                background: radial-gradient(circle at 50% 35%, rgba(16, 185, 129, 0.09), transparent 55%), #070C12;
            }}
            .aura-welcome-overlay.theme-ops-rls {{
                background: radial-gradient(circle at 50% 35%, rgba(245, 158, 11, 0.09), transparent 55%), #090C14;
            }}
            .aura-welcome-card {{
                width: 100%;
                max-width: 490px;
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-radius: 12px;
                padding: 28px 28px 24px 28px;
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
                text-align: center;
            }}
            .theme-exec .aura-welcome-card {{
                border-color: rgba(34, 211, 238, 0.24);
            }}
            .theme-ops-hq .aura-welcome-card {{
                border-color: rgba(16, 185, 129, 0.24);
            }}
            .theme-ops-rls .aura-welcome-card {{
                border-color: rgba(245, 158, 11, 0.26);
            }}
            .aura-welcome-emblem {{
                width: 56px;
                height: 56px;
                margin: 0 auto 16px auto;
                display: flex;
                align-items: center;
                justify-content: center;
            }}
            .aura-radar-outer {{
                transform-origin: 28px 28px;
                animation: ringRotate 2.4s linear infinite;
            }}
            .aura-radar-inner {{
                transform-origin: 28px 28px;
                animation: ringCounter 1.8s linear infinite;
            }}
            .aura-grid-c1 {{ animation: cellPulseA 1.1s ease-in-out infinite; }}
            .aura-grid-c2 {{ animation: cellPulseB 1.1s ease-in-out infinite; }}
            .aura-shield-path {{
                stroke-dasharray: 160;
                animation: shieldDash 1.35s cubic-bezier(0.22, 1, 0.36, 1) forwards;
            }}
            .aura-welcome-kicker {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.69rem;
                font-weight: 600;
                letter-spacing: 0.10em;
                text-transform: uppercase;
                margin-bottom: 8px;
            }}
            .aura-welcome-title {{
                font-size: 1.24rem;
                font-weight: 600;
                color: #F8FAFC;
                letter-spacing: -0.015em;
                margin: 0 0 8px 0;
                line-height: 1.35;
            }}
            .aura-welcome-desc {{
                font-size: 0.80rem;
                color: #94A3B8;
                line-height: 1.55;
                margin: 0 0 16px 0;
            }}
            .aura-stage-row {{
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 6px;
                margin-bottom: 18px;
            }}
            .aura-stage-pill {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.66rem;
                color: #CBD5E1;
                background: rgba(255, 255, 255, 0.035);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 5px;
                padding: 3px 8px;
            }}
            .aura-welcome-track {{
                width: 100%;
                height: 2px;
                background: rgba(255, 255, 255, 0.07);
                border-radius: 2px;
                overflow: hidden;
            }}

            /* =========================================================
               ARCHITECTURAL TOP BAR
               ========================================================= */
            .topbar {{
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.07);
                border-radius: 10px;
                padding: 12px 18px;
                margin-bottom: 12px;
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                justify-content: space-between;
                gap: 12px;
            }}
            .topbar-left {{
                display: flex;
                align-items: center;
                gap: 12px;
                flex-wrap: wrap;
            }}
            .brand-wordmark {{
                font-size: 0.98rem;
                font-weight: 700;
                color: #F8FAFC;
                letter-spacing: -0.01em;
            }}
            .brand-divider {{
                color: rgba(255, 255, 255, 0.16);
                font-weight: 300;
            }}
            .brand-context {{
                font-size: 0.82rem;
                color: #94A3B8;
                font-weight: 400;
            }}
            .topbar-right {{
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                gap: 8px;
            }}
            .meta-tag {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.70rem;
                font-weight: 500;
                color: #CBD5E1;
                background: rgba(255, 255, 255, 0.035);
                border: 1px solid rgba(255, 255, 255, 0.08);
                padding: 3px 9px;
                border-radius: 6px;
                white-space: nowrap;
                display: inline-flex;
                align-items: center;
                gap: 6px;
            }}
            .meta-tag.role {{
                color: {ACCENT};
                border-color: rgba(34, 211, 238, 0.25);
                background: rgba(34, 211, 238, 0.06);
            }}
            .meta-tag.user {{
                color: #F8FAFC;
                border-color: rgba(255, 255, 255, 0.14);
                background: rgba(255, 255, 255, 0.05);
            }}
            .meta-tag.warn {{
                color: #FCD34D;
                border-color: rgba(245, 158, 11, 0.25);
                background: rgba(245, 158, 11, 0.06);
            }}
            .meta-tag.custom {{
                color: #6EE7B7;
                border-color: rgba(16, 185, 129, 0.28);
                background: rgba(16, 185, 129, 0.08);
            }}

            /* Minimalist Status Dots */
            .s-dot {{
                width: 6px;
                height: 6px;
                border-radius: 50%;
                display: inline-block;
                flex-shrink: 0;
            }}
            .s-dot.emerald {{ background: {EMERALD}; }}
            .s-dot.amber {{ background: {AMBER}; }}
            .s-dot.rose {{ background: {ROSE}; }}
            .s-dot.cyan {{ background: {ACCENT}; }}

            /* =========================================================
               MINIMALIST METRIC CARDS (UNIFORM HAIRLINE GEOMETRY)
               ========================================================= */
            .metric-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
                gap: 10px;
                margin-bottom: 12px;
            }}
            .m-card {{
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.07);
                border-radius: 10px;
                padding: 13px 15px;
                min-height: 112px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                transition: border-color 0.15s ease, background-color 0.15s ease;
            }}
            .m-card:hover {{
                border-color: rgba(255, 255, 255, 0.16);
                background: #101829;
            }}
            .m-card-head {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 6px;
            }}
            .m-label {{
                font-size: 0.74rem;
                font-weight: 500;
                color: #94A3B8;
                line-height: 1.25;
            }}
            .m-status {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.65rem;
                font-weight: 500;
                padding: 2px 7px;
                border-radius: 4px;
                display: inline-flex;
                align-items: center;
                gap: 5px;
                white-space: nowrap;
            }}
            .m-val {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 1.36rem;
                font-weight: 600;
                color: #F8FAFC;
                margin: 8px 0 4px 0;
                letter-spacing: -0.02em;
                font-variant-numeric: tabular-nums;
            }}
            .m-sub {{
                font-size: 0.72rem;
                color: #64748B;
                line-height: 1.35;
            }}

            /* =========================================================
               CLEAN SEGMENTED NAVIGATION BAR (NO RADIO DOTS)
               ========================================================= */
            div[data-testid="stRadio"] > label {{
                font-size: 0.76rem !important;
                color: #94A3B8 !important;
                font-weight: 500 !important;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] {{
                gap: 6px;
                background: {BG_SURFACE};
                padding: 4px;
                border-radius: 8px;
                border: 1px solid rgba(255, 255, 255, 0.07);
                width: fit-content;
                max-width: 100%;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label {{
                background: transparent;
                border: 1px solid transparent;
                border-radius: 6px;
                padding: 5px 13px !important;
                margin: 0 !important;
                transition: all 0.14s ease;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label > div:first-child {{
                display: none !important;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label p {{
                font-size: 0.80rem !important;
                font-weight: 500 !important;
                color: #94A3B8 !important;
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label:hover {{
                background: rgba(255, 255, 255, 0.04);
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) {{
                background: {BG_ELEVATED};
                border-color: rgba(255, 255, 255, 0.12);
                box-shadow: 0 1px 2px rgba(0, 0, 0, 0.25);
            }}
            div[data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) p {{
                color: #F8FAFC !important;
                font-weight: 600 !important;
            }}

            /* =========================================================
               EDITORIAL SUMMARY STRIP & SUBTLE READING NOTES
               ========================================================= */
            .summary-strip {{
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.07);
                border-left: 2px solid {ACCENT};
                border-radius: 8px;
                padding: 10px 15px;
                font-size: 0.81rem;
                color: #CBD5E1;
                line-height: 1.5;
                margin-bottom: 12px;
            }}
            .summary-strip strong {{
                color: #F8FAFC;
                font-weight: 600;
            }}
            .notice-strip {{
                background: rgba(245, 158, 11, 0.06);
                border: 1px solid rgba(245, 158, 11, 0.22);
                border-radius: 8px;
                padding: 9px 14px;
                font-size: 0.79rem;
                color: #FDE68A;
                line-height: 1.48;
                margin-bottom: 12px;
            }}
            .rls-strip {{
                background: rgba(16, 185, 129, 0.06);
                border: 1px solid rgba(16, 185, 129, 0.24);
                border-radius: 8px;
                padding: 9px 14px;
                font-size: 0.79rem;
                color: #A7F3D0;
                line-height: 1.48;
                margin-bottom: 12px;
            }}
            .chart-note {{
                border-top: 1px solid rgba(255, 255, 255, 0.06);
                padding-top: 8px;
                margin-top: 2px;
                margin-bottom: 14px;
                font-size: 0.76rem;
                color: #94A3B8;
                line-height: 1.54;
            }}
            .chart-note p {{
                margin: 0;
            }}
            .chart-note p + p {{
                margin-top: 6px;
                color: #CBD5E1;
            }}
            .chart-note strong {{
                color: #E2E8F0;
                font-weight: 500;
            }}

            /* Guide Grid & Detail Cards */
            .guide-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 12px;
                margin: 4px 0;
            }}
            .guide-item {{
                background: rgba(255, 255, 255, 0.02);
                border: 1px solid rgba(255, 255, 255, 0.06);
                border-radius: 8px;
                padding: 12px 14px;
            }}
            .guide-kicker {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.68rem;
                color: {ACCENT};
                text-transform: uppercase;
                letter-spacing: 0.06em;
                margin-bottom: 5px;
            }}
            .guide-text {{
                font-size: 0.78rem;
                color: #CBD5E1;
                line-height: 1.5;
            }}
            .detail-panel {{
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 10px;
                padding: 15px 18px;
            }}
            .sql-pre {{
                background: #070B12;
                border: 1px solid rgba(255, 255, 255, 0.07);
                border-radius: 8px;
                padding: 14px 16px;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.74rem;
                color: #CBD5E1;
                overflow-x: auto;
                max-height: 420px;
                overflow-y: auto;
                line-height: 1.55;
                white-space: pre;
            }}

            /* Login Card */
            .login-header {{
                padding: 18px 4px 14px 4px;
                border-bottom: 1px solid rgba(255, 255, 255, 0.07);
                margin-bottom: 16px;
            }}
            .role-cols {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
                gap: 12px;
                margin-bottom: 16px;
            }}
            .role-card {{
                background: {BG_SURFACE};
                border: 1px solid rgba(255, 255, 255, 0.07);
                border-radius: 10px;
                padding: 14px 16px;
            }}
            .role-kicker {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.68rem;
                color: #64748B;
                text-transform: uppercase;
                letter-spacing: 0.06em;
            }}
            .role-name {{
                font-size: 0.94rem;
                font-weight: 600;
                color: #F8FAFC;
                margin: 4px 0 6px 0;
            }}
            .role-copy {{
                font-size: 0.78rem;
                color: #94A3B8;
                line-height: 1.5;
            }}
            .app-footer {{
                margin-top: 28px;
                padding-top: 14px;
                border-top: 1px solid rgba(255, 255, 255, 0.06);
                font-size: 0.73rem;
                color: #64748B;
                display: flex;
                flex-wrap: wrap;
                justify-content: space-between;
                gap: 8px;
            }}

            @media (max-width: 900px) {{
                .block-container {{ padding-left: 0.75rem; padding-right: 0.75rem; }}
                .metric-grid {{ grid-template-columns: repeat(auto-fit, minmax(155px, 1fr)); gap: 8px; }}
                .m-val {{ font-size: 1.18rem; }}
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_boot_loader(boot_token: str) -> None:
    st.markdown(
        f"""
        <div class="aura-boot" data-boot="{html.escape(boot_token)}">
            <div class="aura-spinner"></div>
            <div class="aura-boot-brand">AURA RMIS</div>
            <div class="aura-boot-meta">Actionable Unified Risk Analytics · v1.0.0</div>
            <div class="aura-boot-track"><div class="aura-boot-bar"></div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_view_welcome_loader(role_name: str, user_name: str, rls_branch: str, seq: int) -> None:
    """Renders a role-specific post-login loading screen with personalized welcome greeting."""
    clean_name = html.escape(user_name.strip() or "Muhammad Ad'hiya Hartono")
    clean_branch = html.escape(rls_branch if rls_branch and rls_branch != "ALL_NATIONAL" else "KSKC")

    if role_name == ROLE_PROFILES[0]:
        theme_cls = "theme-exec"
        kicker_color = ACCENT
        kicker_text = "Executive View · Strategic Portfolio Radar"
        desc_text = (
            "Menyiapkan ikhtisar strategis 4 basis risiko, kurva peringatan dini "
            "3M Exposure-Pooled (P75/P90), dan rekonsiliasi portofolio nasional."
        )
        stages = ["01 Basis OJK & PSAK 109", "02 Ambang P75 / P90", "03 Kohort Vintage"]
        bar_grad = f"linear-gradient(90deg, {ACCENT}, {BLUE_MUTED})"
        emblem_svg = (
            '<svg width="56" height="56" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">'
            '<circle cx="28" cy="28" r="24" stroke="rgba(34,211,238,0.16)" stroke-width="1.2"/>'
            '<g class="aura-radar-outer">'
            '<circle cx="28" cy="28" r="21" stroke="#22D3EE" stroke-width="1.6" stroke-dasharray="34 22" stroke-linecap="round"/>'
            '<line x1="28" y1="28" x2="28" y2="9" stroke="#22D3EE" stroke-width="1.5" stroke-linecap="round"/>'
            "</g>"
            '<g class="aura-radar-inner">'
            '<circle cx="28" cy="28" r="12" stroke="#38BDF8" stroke-width="1.4" stroke-dasharray="18 14" stroke-linecap="round"/>'
            "</g>"
            '<circle cx="28" cy="28" r="3.2" fill="#22D3EE"/>'
            "</svg>"
        )
    elif role_name == ROLE_PROFILES[1]:
        theme_cls = "theme-ops-hq"
        kicker_color = "#34D399"
        kicker_text = "Operational View · Risk Workbench Kantor Pusat"
        desc_text = (
            "Memuat meja kerja diagnosis lintas cabang, matriks prioritas grup debitur "
            "3×3 (P1–P4), serta selang kepercayaan Roll-Rate 95% CI."
        )
        stages = ["01 Matriks 3×3 (P1–P4)", "02 Histori Grup 18M", "03 Bootstrap 95% CI"]
        bar_grad = f"linear-gradient(90deg, {EMERALD}, {ACCENT})"
        emblem_svg = (
            '<svg width="56" height="56" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="7" y="7" width="11" height="11" rx="2.5" fill="#1E293B" stroke="#38BDF8" stroke-width="1.2" class="aura-grid-c1"/>'
            '<rect x="22.5" y="7" width="11" height="11" rx="2.5" fill="rgba(244,63,94,0.28)" stroke="#F43F5E" stroke-width="1.3" class="aura-grid-c2"/>'
            '<rect x="38" y="7" width="11" height="11" rx="2.5" fill="rgba(244,63,94,0.45)" stroke="#F43F5E" stroke-width="1.4" class="aura-grid-c1"/>'
            '<rect x="7" y="22.5" width="11" height="11" rx="2.5" fill="#132238" stroke="#64748B" stroke-width="1.1"/>'
            '<rect x="22.5" y="22.5" width="11" height="11" rx="2.5" fill="rgba(245,158,11,0.25)" stroke="#F59E0B" stroke-width="1.3" class="aura-grid-c1"/>'
            '<rect x="38" y="22.5" width="11" height="11" rx="2.5" fill="rgba(244,63,94,0.28)" stroke="#F43F5E" stroke-width="1.3" class="aura-grid-c2"/>'
            '<rect x="7" y="38" width="11" height="11" rx="2.5" fill="rgba(16,185,129,0.22)" stroke="#10B981" stroke-width="1.3" class="aura-grid-c2"/>'
            '<rect x="22.5" y="38" width="11" height="11" rx="2.5" fill="#132238" stroke="#64748B" stroke-width="1.1"/>'
            '<rect x="38" y="38" width="11" height="11" rx="2.5" fill="rgba(245,158,11,0.22)" stroke="#F59E0B" stroke-width="1.2" class="aura-grid-c1"/>'
            "</svg>"
        )
    else:
        theme_cls = "theme-ops-rls"
        kicker_color = "#FBBF24"
        kicker_text = f"Operational View · Row-Level Security ({clean_branch})"
        desc_text = (
            f"Mengaktifkan isolasi data wilayah {clean_branch}, menyaring antrean grup debitur "
            "prioritas cabang, dan memverifikasi pelindung 0% PII."
        )
        stages = [f"01 Isolasi RLS {clean_branch}", "02 Antrean P1 Cabang", "03 SHA-256 & 0% PII"]
        bar_grad = f"linear-gradient(90deg, {AMBER}, {EMERALD})"
        emblem_svg = (
            '<svg width="56" height="56" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">'
            '<path d="M28 6L46 14V27C46 38.5 38.2 46.8 28 50C17.8 46.8 10 38.5 10 27V14L28 6Z" '
            'stroke="rgba(245,158,11,0.22)" stroke-width="1.3"/>'
            '<path d="M28 6L46 14V27C46 38.5 38.2 46.8 28 50C17.8 46.8 10 38.5 10 27V14L28 6Z" '
            'stroke="#F59E0B" stroke-width="1.8" stroke-linejoin="round" class="aura-shield-path"/>'
            '<circle cx="28" cy="25" r="5" stroke="#FBBF24" stroke-width="1.5"/>'
            '<path d="M28 30V36" stroke="#10B981" stroke-width="1.8" stroke-linecap="round"/>'
            "</svg>"
        )

    pills_html = "".join(f'<span class="aura-stage-pill">{html.escape(s)}</span>' for s in stages)
    st.markdown(
        f"""
        <style>
            @keyframes auraViewFade_{seq} {{
                0%, 76% {{ opacity: 1; visibility: visible; }}
                100% {{ opacity: 0; visibility: hidden; pointer-events: none; }}
            }}
            @keyframes auraViewBar_{seq} {{
                0% {{ width: 0%; }}
                76%, 100% {{ width: 100%; }}
            }}
            #aura-welcome-{seq} {{
                animation: auraViewFade_{seq} 2.15s cubic-bezier(0.22, 1, 0.36, 1) forwards;
            }}
            #aura-welcome-bar-{seq} {{
                height: 100%;
                background: {bar_grad};
                animation: auraViewBar_{seq} 1.55s ease-out forwards;
            }}
        </style>
        <div id="aura-welcome-{seq}" class="aura-welcome-overlay {theme_cls}">
            <div class="aura-welcome-card">
                <div class="aura-welcome-emblem">{emblem_svg}</div>
                <div class="aura-welcome-kicker" style="color:{kicker_color};">{kicker_text}</div>
                <h2 class="aura-welcome-title">Selamat datang, {clean_name}</h2>
                <p class="aura-welcome-desc">{desc_text}</p>
                <div class="aura-stage-row">{pills_html}</div>
                <div class="aura-welcome-track"><div id="aura-welcome-bar-{seq}"></div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_figure(
    fig: go.Figure,
    title: str,
    height: int = 350,
    y_title: str = "",
    x_title: str = "",
    show_bottom_legend: bool = False,
    y_range: list | None = None,
) -> go.Figure:
    b_margin = 54 if show_bottom_legend else 24
    layout_kwargs = dict(
        title=dict(
            text=title,
            x=0.0,
            xanchor="left",
            font=dict(size=13, color="#F1F5F9", family="Inter, sans-serif"),
        ),
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.015)",
        font=dict(color="#94A3B8", family="Inter, sans-serif", size=11),
        margin=dict(l=12, r=12, t=40, b=b_margin),
        xaxis=dict(
            title=x_title,
            gridcolor="rgba(255, 255, 255, 0.05)",
            zerolinecolor="rgba(255, 255, 255, 0.08)",
            tickfont=dict(color="#94A3B8", size=10.5),
        ),
        yaxis=dict(
            title=y_title,
            gridcolor="rgba(255, 255, 255, 0.06)",
            zerolinecolor="rgba(255, 255, 255, 0.08)",
            tickfont=dict(color="#94A3B8", size=10.5),
        ),
        hoverlabel=dict(bgcolor="#0F172A", bordercolor="rgba(255,255,255,0.18)", font=dict(color="#F8FAFC", size=11.5)),
    )
    if y_range is not None:
        layout_kwargs["yaxis"]["range"] = y_range
    if show_bottom_legend:
        layout_kwargs["legend"] = dict(
            orientation="h",
            yanchor="top",
            y=-0.18,
            xanchor="left",
            x=0.0,
            title_text="",
            font=dict(size=10.5, color="#CBD5E1"),
            bgcolor="rgba(0,0,0,0)",
        )
    fig.update_layout(**layout_kwargs)
    return fig


def render_chart_note(interpretation: str, followup: str) -> None:
    st.markdown(
        f'<div class="chart-note"><p>{interpretation}</p><p>{followup}</p></div>',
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
    """Returns (status_text, dot_class, badge_bg, badge_fg)."""
    if val >= p90:
        return ("ACTION", "rose", "rgba(244, 63, 94, 0.14)", "#FDA4AF")
    if val >= p75:
        return ("WATCH", "amber", "rgba(245, 158, 11, 0.14)", "#FCD34D")
    return ("NORMAL", "emerald", "rgba(16, 185, 129, 0.14)", "#6EE7B7")


def render_metric_grid(cards: list[dict]) -> None:
    html_cards = []
    for c in cards:
        badge_txt = html.escape(c.get("badge", ""))
        dot_cls = c.get("dot", "")
        badge_bg = c.get("badge_bg", "rgba(255, 255, 255, 0.04)")
        badge_fg = c.get("badge_fg", "#94A3B8")
        tip = html.escape(c.get("tooltip", ""))
        dot_html = f'<span class="s-dot {dot_cls}"></span>' if dot_cls else ""
        badge_html = (
            f'<span class="m-status" style="background:{badge_bg};color:{badge_fg};">{dot_html}{badge_txt}</span>'
            if badge_txt
            else ""
        )
        html_cards.append(
            f'<div class="m-card" title="{tip}">'
            f'  <div class="m-card-head"><div class="m-label">{html.escape(c["label"])}</div>{badge_html}</div>'
            f'  <div class="m-val">{html.escape(c["val"])}</div>'
            f'  <div class="m-sub">{html.escape(c["sub"])}</div>'
            f"</div>"
        )
    st.markdown(f'<div class="metric-grid">{"".join(html_cards)}</div>', unsafe_allow_html=True)


def render_login_portal(all_kskc_codes: list[str]) -> None:
    _, center_col, _ = st.columns([0.55, 1.9, 0.55])
    with center_col:
        st.markdown(
            f"""
            <div class="login-header">
                <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
                    {AURA_SVG_MARK}
                    <span style="font-size:0.80rem;font-weight:600;color:{ACCENT};letter-spacing:0.08em;text-transform:uppercase;">
                        AURA RMIS · Actionable Unified Risk Analytics
                    </span>
                </div>
                <h1 style="margin:0 0 6px 0;font-size:1.42rem;font-weight:600;color:#F8FAFC;letter-spacing:-0.02em;">
                    Sistem Pemantauan Risiko &amp; Pendukung Keputusan Operasional
                </h1>
                <p style="margin:0;font-size:0.82rem;color:#94A3B8;line-height:1.55;">
                    Prototipe MVS v1.0.0 studi kasus PT Surya Artha Nusantara Finance (SANF).
                    Antarmuka dipisahkan menjadi dua peran pengguna agar informasi strategis dan meja kerja operasional tetap fokus.
                </p>
            </div>

            <div class="role-cols">
                <div class="role-card">
                    <div class="role-kicker"> Tampilan 01 · Strategis</div>
                    <div class="role-name">Executive View</div>
                    <div class="role-copy">
                        Ditujukan bagi Direksi, Komite Manajemen Risiko, dan Kepala Divisi.
                        Menyajikan posisi 4 basis risiko, tren perpindahan 3M Pooled terhadap ambang P75/P90, kualitas kohort pencairan, serta rekonsiliasi data tanpa kerumitan tabel mikro.
                    </div>
                </div>
                <div class="role-card">
                    <div class="role-kicker"> Tampilan 02 · Taktis &amp; RLS</div>
                    <div class="role-name">Operational View</div>
                    <div class="role-copy">
                        Ditujukan bagi Analis RMIS, Credit Review, dan Kepala KSKC.
                        Menyajikan penelusuran cabang/sektor, matriks prioritas tinjauan 3×3 (P1–P4), riwayat 18 bulan per grup debitur, Row-Level Security cabang, dan modul unggah data CSV/Excel.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            st.markdown("##### Pilih Peran & Identitas Sesi")
            sel_role = st.radio(
                "Profil Pengguna",
                ROLE_PROFILES,
                index=ROLE_PROFILES.index(st.session_state.get("user_role", ROLE_PROFILES[0]))
                if st.session_state.get("user_role") in ROLE_PROFILES
                else 0,
                label_visibility="collapsed",
            )

            with st.form("rmis_gate_submit_form", border=False):
                c_u0, c_u1, c_u2 = st.columns([1.25, 1.15, 0.85])
                with c_u0:
                    login_name_val = st.text_input(
                        "Nama Pengguna",
                        value=st.session_state.get("user_display_name", "Muhammad Ad'hiya Hartono"),
                        placeholder="Masukkan nama pengguna...",
                    )
                with c_u1:
                    if sel_role == ROLE_PROFILES[2]:
                        default_branch = (
                            st.session_state["rls_branch"]
                            if st.session_state.get("rls_branch") in all_kskc_codes
                            else ("KSKC-Balikpapan" if "KSKC-Balikpapan" in all_kskc_codes else all_kskc_codes[0])
                        )
                        sel_rls_branch = st.selectbox(
                            "Wilayah Cabang (RLS)",
                            all_kskc_codes,
                            index=all_kskc_codes.index(default_branch),
                        )
                    else:
                        sel_rls_branch = "ALL_NATIONAL"
                        scope_lbl = "Executive Radar · Nasional" if sel_role == ROLE_PROFILES[0] else "RMIS Workbench · Kantor Pusat"
                        st.text_input("Cakupan Otorisasi", value=scope_lbl, disabled=True)
                with c_u2:
                    pin_val = st.text_input(
                        "Kode Akses (2026)",
                        value="2026",
                        type="password",
                    )

                st.caption("Layar pemuatan dan ruang kerja akan disesuaikan otomatis berdasarkan peran dan nama pengguna di atas.")
                submitted = st.form_submit_button("Masuk ke AURA RMIS", width="stretch")
                if submitted:
                    if pin_val.strip() in ("2026", "sanf", "rmis", "1234", ""):
                        final_name = login_name_val.strip() or "Muhammad Ad'hiya Hartono"
                        st.session_state["authenticated"] = True
                        st.session_state["user_display_name"] = final_name
                        st.session_state["user_role"] = sel_role
                        st.session_state["last_rendered_role"] = sel_role
                        st.session_state["rls_branch"] = sel_rls_branch
                        st.session_state["welcome_seq"] = int(st.session_state.get("welcome_seq", 0)) + 1
                        st.session_state["play_welcome_now"] = True
                        st.rerun()
                    else:
                        st.error("Kode akses tidak sesuai. Gunakan kode demo 2026.")


def render_data_upload_studio() -> None:
    st.markdown(
        """
        <div class="summary-strip">
            <strong>Integrasi Data Eksternal (CSV / Excel .xlsx)</strong> — Unggah ekstrak snapshot bulanan untuk menjalankan seluruh perhitungan
            Roll-Rate, Vintage, Matriks Prioritas 3×3, dan Backtest secara langsung di memori sesi (<em>in-memory</em>, tidak disimpan ke server).
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="notice-strip">Catatan Tata Kelola Data (UU PDP 27/2022 &amp; POJK 42/2024): Untuk pengujian menggunakan data internal perusahaan, '
        'jalankan aplikasi di lingkungan lokal (<code>streamlit run streamlit_app.py</code>). Sistem otomatis menghapus kolom identitas langsung '
        '(Nama, NIK, NPWP, Alamat, Telepon) dan menyamarkan ID kontrak dengan SHA-256.</div>',
        unsafe_allow_html=True,
    )

    t_col1, t_col2 = st.columns([1.0, 1.25])
    with t_col1:
        with st.container(border=True):
            st.markdown("###### 1. Format & File Contoh")
            st.caption("Unduh contoh file 12 bulan (420 baris) untuk menguji fitur unggah, atau gunakan template kosong standar:")
            st.download_button(
                label="Unduh Contoh Data 12 Bulan (.xlsx)",
                data=lda.generate_template_xlsx_bytes(include_sample_rows=True),
                file_name="contoh_data_snapshot_rmis_12bulan.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch",
            )
            st.download_button(
                label="Unduh Contoh Data 12 Bulan (.csv)",
                data=lda.generate_template_csv_bytes(include_sample_rows=True),
                file_name="contoh_data_snapshot_rmis_12bulan.csv",
                mime="text/csv",
                width="stretch",
            )
            st.download_button(
                label="Unduh Template Kosong (.csv)",
                data=lda.generate_template_csv_bytes(include_sample_rows=False),
                file_name="template_kosong_rmis_snapshot.csv",
                mime="text/csv",
                width="stretch",
            )
            st.caption(
                "Kolom minimal: `snapshot_date` (tanggal), `contract_id` (no_kontrak), `dpd_days` (dpd), dan `outstanding_principal_juta` (pokok). "
                "Kolom tambahan seperti `group_id`, `product_scheme`, `economic_sector`, `kskc_code`, `rule96_grade`, dan `payor_id` dipetakan otomatis."
            )

    with t_col2:
        with st.container(border=True):
            st.markdown("###### 2. Unggah & Validasi Data")
            unit_choice = st.radio(
                "Satuan Nilai Saldo pada File",
                ["JUTA (Nilai sudah dalam Juta Rupiah)", "RUPIAH_PENUH (Nilai dalam Rupiah penuh, dibagi 1.000.000)"],
                horizontal=False,
            )
            mask_toggle = st.toggle(
                "Samarkan nomor kontrak & ID grup otomatis (SHA-256)",
                value=True,
            )
            uploaded = st.file_uploader(
                "Pilih file CSV atau Excel (.xlsx)",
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
                        st.error(f"Gagal memproses file: {exc}")
                elif "custom_audit" in st.session_state:
                    rep = st.session_state["custom_audit"]
                    st.success(
                        f"Dataset aktif: {uploaded.name} ({rep['rows_accepted']:,} baris · "
                        f"{rep['months_detected']} bulan · {rep['contracts_detected']} kontrak · "
                        f"{rep['groups_detected']} grup)."
                    )

            if st.session_state.get("custom_audit") is not None:
                rep = st.session_state["custom_audit"]
                pii_msg = ", ".join(rep["pii_columns_dropped"]) if rep["pii_columns_dropped"] else "Tidak ada kolom PII mentah"
                st.caption(
                    f"Ringkasan validasi `{st.session_state.get('custom_filename', 'Custom')}` — "
                    f"Duplikat dibersihkan: {rep['duplicates_auto_cleaned']} baris · "
                    f"Kolom PII dihapus: {pii_msg} · "
                    f"SHA-256 Masking: {'Aktif' if rep['ids_masked'] else 'Nonaktif'}."
                )


def main():
    st.set_page_config(
        page_title="AURA RMIS — Actionable Unified Risk Analytics",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_minimalist_css()
    ensure_mvs_artifacts()

    synth_bundle = load_default_synthetic_data()
    all_kskc_codes = sorted(synth_bundle["prio"]["kskc_code"].unique().tolist())

    if "boot_token" not in st.session_state:
        st.session_state["boot_token"] = "initial"
        st.session_state["play_boot_now"] = True
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if "user_display_name" not in st.session_state:
        st.session_state["user_display_name"] = "Muhammad Ad'hiya Hartono"
    if "user_role" not in st.session_state:
        st.session_state["user_role"] = ROLE_PROFILES[0]
    if "last_rendered_role" not in st.session_state:
        st.session_state["last_rendered_role"] = ROLE_PROFILES[0]
    if "rls_branch" not in st.session_state:
        st.session_state["rls_branch"] = "ALL_NATIONAL"
    if "data_source_mode" not in st.session_state:
        st.session_state["data_source_mode"] = "SYNTHETIC"
    if "welcome_seq" not in st.session_state:
        st.session_state["welcome_seq"] = 0
    if "play_welcome_now" not in st.session_state:
        st.session_state["play_welcome_now"] = False

    if st.session_state.get("play_boot_now", False):
        render_boot_loader(st.session_state["boot_token"])
        st.session_state["play_boot_now"] = False

    # =========================================================================
    # ROLE-BASED LOGIN PORTAL
    # =========================================================================
    if not st.session_state["authenticated"]:
        st.sidebar.markdown("##### AURA RMIS")
        st.sidebar.caption(
            "Actionable Unified Risk Analytics — MVS v1.0.0\n\n"
            "Pilih profil akses pada halaman utama untuk membuka tampilan Executive atau Operational."
        )
        render_login_portal(all_kskc_codes)
        return

    # =========================================================================
    # ACTIVE DATASET SELECTION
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
    # CLEAN SIDEBAR CONTROLS
    # =========================================================================
    active_user_name = st.session_state.get("user_display_name", "Muhammad Ad'hiya Hartono")
    st.sidebar.markdown("##### Peran & Sesi")
    st.sidebar.caption(f"Pengguna aktif: **{active_user_name}**")
    if st.session_state["user_role"] not in ROLE_PROFILES:
        st.session_state["user_role"] = ROLE_PROFILES[0]
    active_role = st.sidebar.selectbox(
        "Tampilan Peran",
        ROLE_PROFILES,
        index=ROLE_PROFILES.index(st.session_state["user_role"]),
    )
    role_switched = active_role != st.session_state.get("last_rendered_role")
    st.session_state["user_role"] = active_role
    st.session_state["last_rendered_role"] = active_role
    is_exec = active_role == ROLE_PROFILES[0]
    is_branch_rls = active_role == ROLE_PROFILES[2]

    avail_kskc = sorted(prio["kskc_code"].unique().tolist())
    if is_branch_rls:
        cur_b = st.session_state.get("rls_branch", avail_kskc[0])
        if cur_b not in avail_kskc:
            cur_b = avail_kskc[0]
        locked_branch = st.sidebar.selectbox(
            "Wilayah Cabang (RLS)",
            avail_kskc,
            index=avail_kskc.index(cur_b),
        )
        st.session_state["rls_branch"] = locked_branch
    else:
        locked_branch = None

    if role_switched:
        st.session_state["welcome_seq"] = int(st.session_state.get("welcome_seq", 0)) + 1
        st.session_state["play_welcome_now"] = True

    if "custom_bundle" in st.session_state:
        ds_choice = st.sidebar.radio(
            "Sumber Data",
            [
                f"Unggahan: {st.session_state.get('custom_filename', 'Custom')}",
                "Data Sintetis Bawaan",
            ],
            index=0 if using_custom else 1,
        )
        new_mode = "CUSTOM" if ds_choice.startswith("Unggahan:") else "SYNTHETIC"
        if new_mode != st.session_state["data_source_mode"]:
            st.session_state["data_source_mode"] = new_mode
            st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("##### Filter Portofolio")
    all_months = sorted(bridge["snapshot_date"].unique())
    sel_month = st.sidebar.selectbox("Periode Cut-Off", all_months, index=len(all_months) - 1)
    prev_month = all_months[max(0, all_months.index(sel_month) - 1)]

    scheme_options = ["ALL_PORTFOLIO"] + sorted(bridge["product_scheme"].unique().tolist())
    sel_scheme_mvs = st.sidebar.selectbox(
        "Skema Pembiayaan",
        scheme_options,
        index=0,
        format_func=lambda s: SCHEME_LABELS.get(s, s),
    )

    fallback_toggle = st.sidebar.toggle(
        "Mode Fallback (Data Terbatas)",
        value=False,
        help="Simulasi pemantauan agregat lintas cabang apabila histori <12 bulan atau akses kontrak dibatasi.",
    )
    replay_boot = st.sidebar.toggle("Putar Ulang Layar Sambutan View", value=False)
    if st.session_state.get("play_welcome_now", False) or replay_boot:
        seq_num = int(st.session_state.get("welcome_seq", 0)) + (100 if replay_boot else 0)
        render_view_welcome_loader(
            active_role,
            active_user_name,
            locked_branch or st.session_state.get("rls_branch", "ALL_NATIONAL"),
            seq_num,
        )
        st.session_state["play_welcome_now"] = False

    logout_toggle = st.sidebar.toggle("Kembali ke Layar Login", value=False)
    if logout_toggle:
        st.session_state["authenticated"] = False
        st.rerun()

    st.sidebar.markdown("---")
    with st.sidebar.expander("Unduh Paket Rilis MVS", expanded=False):
        if XLSX_PATH.exists():
            st.download_button(
                label="Excel Management Pack (.xlsx)",
                data=XLSX_PATH.read_bytes(),
                file_name=XLSX_PATH.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch",
            )
        if TWBX_PATH.exists():
            st.download_button(
                label="Tableau Workbook (.twbx)",
                data=TWBX_PATH.read_bytes(),
                file_name=TWBX_PATH.name,
                mime="application/octet-stream",
                width="stretch",
            )

    # =========================================================================
    # PORTFOLIO AGGREGATIONS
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
    s1_txt, s1_dot, s1_bg, s1_fg = classify_signal(new_delinq_pct, b_new["p75_watch"], b_new["p90_action"])
    s2_txt, s2_dot, s2_bg, s2_fg = classify_signal(roll_31_3m_pct, b_r31["p75_watch"], b_r31["p90_action"])

    # =========================================================================
    # ARCHITECTURAL SINGLE-ROW TOP BAR
    # =========================================================================
    role_short = "Executive View" if is_exec else (f"Operational RLS · {locked_branch}" if is_branch_rls else "Operational View · Pusat")
    ds_cls = "custom" if using_custom else "warn"
    ds_txt = f"Dataset: {st.session_state.get('custom_filename', 'Custom')}" if using_custom else "100% Synthetic Data"

    st.markdown(
        f"""
        <div class="topbar">
            <div class="topbar-left">
                {AURA_SVG_MARK}
                <span class="brand-wordmark">AURA RMIS</span>
                <span class="brand-divider">/</span>
                <span class="brand-context">{"Strategic Portfolio Radar" if is_exec else "Operational Risk Workbench"}</span>
            </div>
            <div class="topbar-right">
                <span class="meta-tag user">Selamat datang, {html.escape(active_user_name)}</span>
                <span class="meta-tag role"><span class="s-dot cyan"></span>{html.escape(role_short)}</span>
                <span class="meta-tag">{html.escape(sel_month)} · {active_cnt:,} Kontrak</span>
                <span class="meta-tag">0% PII</span>
                <span class="meta-tag {ds_cls}">{html.escape(ds_txt)}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Understated, zero-clutter collapsible usage & reading guide
    with st.expander("Panduan singkat penggunaan & kamus 4 basis metrik", expanded=False):
        st.markdown(
            """
            <div class="guide-grid">
                <div class="guide-item">
                    <div class="guide-kicker">01 · Alur Penggunaan</div>
                    <div class="guide-text">
                        Gunakan <b>Executive View</b> untuk memantau tren makro dan kepatuhan ambang risiko.
                        Pindah ke <b>Operational View</b> di panel kiri untuk menelusuri cabang pemicu, mengurutkan antrean debitur P1–P4, atau mengunggah file CSV/Excel baru.
                    </div>
                </div>
                <div class="guide-item">
                    <div class="guide-kicker">02 · Sinyal Kuantil Historis</div>
                    <div class="guide-text">
                        <b>Normal (&lt;P75):</b> fluktuasi wajar historis.
                        <b>Watch (P75–P90):</b> melampaui 75% bulan historis, perlu perhatian segmen.
                        <b>Action (≥P90):</b> berada di 10% bulan terburuk, membutuhkan penelusuran grup debitur prioritas.
                    </div>
                </div>
                <div class="guide-item">
                    <div class="guide-kicker">03 · Pemisahan 4 Basis Metrik</div>
                    <div class="guide-text">
                        <b>DPD</b> dihitung atas Piutang Bruto; keterlambatan <b>1–10 DPD</b> masih berstatus Lancar OJK;
                        <b>DPK (11–90d)</b> &amp; <b>NPF (&gt;90d)</b> berbasis Pokok OJK; sedangkan <b>Stage 2 PSAK 109</b> adalah referensi akuntansi read-only.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    nat_ref_tag = " · Nasional" if is_branch_rls else ""
    render_metric_grid(
        [
            {
                "label": f"Piutang Bruto ({locked_branch})" if is_branch_rls and locked_branch else "Piutang Pembiayaan Bruto",
                "val": fmt_rp(tot_gross),
                "sub": f"1–30 DPD: {fmt_rp(gross_1_30)} ({gross_1_30 / max(1.0, tot_gross) * 100:.2f}%)",
                "badge": "Basis DPD",
                "tooltip": "Total piutang termasuk margin belum diamortisasi (penyebut umur DPD).",
            },
            {
                "label": f"Pokok OJK ({locked_branch})" if is_branch_rls and locked_branch else "Pokok Pembiayaan (OJK)",
                "val": fmt_rp(tot_pokok),
                "sub": f"DPK: {dpk_pct:.2f}% ({dpk_sign}{dpk_mom_bps:.0f} bps) · Lancar: {pokok_lancar / max(1.0, tot_pokok) * 100:.2f}%",
                "badge": "Basis Pokok",
                "tooltip": "Outstanding Principal: penyebut resmi rasio Lancar, DPK (11–90 DPD), dan NPF (>90 DPD).",
            },
            {
                "label": f"Arus Dini 0 → 1–10 DPD{nat_ref_tag}",
                "val": f"{new_delinq_pct:.2f}%",
                "sub": f"1M (n={n_orig_0}) · P75 {b_new['p75_watch']}% / P90 {b_new['p90_action']}%",
                "badge": s1_txt,
                "dot": s1_dot,
                "badge_bg": s1_bg,
                "badge_fg": s1_fg,
                "tooltip": "Persentase saldo lancar penuh (0 DPD) bulan lalu yang bergeser ke 1–10 DPD bulan ini.",
            },
            {
                "label": f"Eskalasi 11–30 → 31–60 DPD{nat_ref_tag}",
                "val": f"{roll_31_3m_pct:.2f}%",
                "sub": f"3M Pooled (n={n_orig_11_3m}) · P75 {b_r31['p75_watch']}% / P90 {b_r31['p90_action']}%",
                "badge": s2_txt,
                "dot": s2_dot,
                "badge_bg": s2_bg,
                "badge_fg": s2_fg,
                "tooltip": "Laju pergeseran saldo DPK awal (11–30 DPD) menembus >=31 DPD (diratakan 3 bulan).",
            },
            {
                "label": f"NPF Gross ({locked_branch})" if is_branch_rls and locked_branch else "NPF Gross & Ref. Stage 2",
                "val": f"{npf_pct:.2f}%",
                "sub": f"Batas Net ≤5,00% · Stage 2: {fmt_rp(gross_stg2)}",
                "badge": "Lagging",
                "tooltip": "NPF (>90 DPD Pokok) didampingi referensi Stage 2 PSAK 109 read-only.",
            },
        ]
    )

    # =========================================================================
    # PERSONA A: EXECUTIVE VIEW
    # =========================================================================
    if is_exec:
        st.markdown(
            f"""
            <div class="summary-strip">
                <strong>Ringkasan Eksekutif ({html.escape(sel_month)})</strong> — Rasio NPF Gross terjaga pada <strong>{npf_pct:.2f}%</strong>,
                namun indikator pendahulu <strong>Eskalasi 11–30 → 31–60 DPD ({roll_31_3m_pct:.2f}%)</strong> berada pada status <strong>{html.escape(s2_txt)}</strong>
                dan <strong>Arus 0 → 1–10 DPD ({new_delinq_pct:.2f}%)</strong> pada <strong>{html.escape(s1_txt)}</strong>.
                Tampilan ini merangkum eksposur tingkat portofolio; rincian antrean grup debitur tersedia pada <em>Operational View</em>.
            </div>
            """,
            unsafe_allow_html=True,
        )

        exec_nav = st.radio(
            "Modul Eksekutif",
            EXEC_TABS,
            horizontal=True,
            label_visibility="collapsed",
        )

        if exec_nav == EXEC_TABS[0]:
            if fallback_toggle:
                fb_sub = fb_kskc[fb_kskc["snapshot_date"] == sel_month].sort_values("early_1_30_gross_ratio_pct", ascending=False)
                med_val = float(fb_sub["cross_kskc_median_early_pct"].iloc[0]) if len(fb_sub) > 0 else 0.0
                fig_fb = px.bar(
                    fb_sub,
                    x="kskc_code",
                    y="early_1_30_gross_ratio_pct",
                    color="fallback_benchmark_status",
                    color_discrete_map={
                        "Above Cross-KSKC Median + MoM Rising (Mode Pemantauan Awal)": ROSE,
                        "Within Cross-KSKC Peer Range": ACCENT,
                    },
                )
                fig_fb.add_hline(y=med_val, line_dash="dash", line_color="#94A3B8", annotation_text=f"Median ({med_val:.2f}%)")
                style_figure(fig_fb, f"Mode Fallback: Rasio 1–30 DPD Cabang vs Median ({med_val:.2f}%)", height=350, show_bottom_legend=True)
                st.plotly_chart(fig_fb, width="stretch")
                n_flag_fb = int(fb_sub["fallback_benchmark_status"].str.startswith("Above").sum())
                lead_fb = (
                    f", dengan rasio tertinggi pada {html.escape(str(fb_sub['kskc_code'].iloc[0]))} ({float(fb_sub['early_1_30_gross_ratio_pct'].iloc[0]):.2f}%)"
                    if len(fb_sub) > 0
                    else ""
                )
                render_chart_note(
                    f"Pada periode {html.escape(sel_month)}, sebanyak {n_flag_fb} dari {len(fb_sub)} cabang berada di atas median nasional ({med_val:.2f}%) sekaligus mencatat kenaikan tunggakan dini dibanding bulan sebelumnya{lead_fb}.",
                    "Fokuskan peninjauan portofolio awal pada cabang berbatang merah di atas garis median sambil melengkapi histori minimal 12 bulan untuk kalibrasi kuantil penuh.",
                )
            else:
                ec1, ec2 = st.columns([1.05, 1.15])
                with ec1:
                    kri_exec = st.selectbox(
                        "Indikator Tren Peringatan Dini",
                        [
                            "Eskalasi 11–30 → 31–60 DPD ( Menembus ≥31 Hari)",
                            "Arus Baru 0 → 1–10 DPD (Tunggakan Awal)",
                            "Transisi 1–10 → 11–30 DPD (Masuk DPK Awal)",
                        ],
                    )
                    if "0 → 1–10" in kri_exec:
                        c1m, c3m, bcfg = "new_delinq_0_to_1_10_pct", "new_delinq_0_to_1_10_pct_3m_pooled", b_new
                    elif "1–10 → 11–30" in kri_exec:
                        c1m, c3m, bcfg = "roll_1_10_to_11_30_pct", "roll_1_10_to_11_30_pct_3m_pooled", meta["calibrated_percentile_bands"]["roll_1_10_to_11_30_pct"]
                    else:
                        c1m, c3m, bcfg = "roll_11_30_to_31_60_pct", "roll_11_30_to_31_60_pct_3m_pooled", b_r31
                    if c3m not in ew_series.columns:
                        c3m = c1m

                    ymax = max(float(ew_series[c1m].max()), float(ew_series[c3m].max()), bcfg["p90_action"]) * 1.18
                    fig_ets = go.Figure()
                    fig_ets.add_hrect(y0=bcfg["p75_watch"], y1=bcfg["p90_action"], fillcolor=AMBER, opacity=0.07, line_width=0)
                    fig_ets.add_hrect(y0=bcfg["p90_action"], y1=ymax, fillcolor=ROSE, opacity=0.08, line_width=0)
                    fig_ets.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[c1m],
                            mode="lines+markers",
                            name="Bulanan (1M)",
                            line=dict(color=SLATE_LINE, width=1.3, dash="dot"),
                            marker=dict(size=4.5),
                        )
                    )
                    fig_ets.add_trace(
                        go.Scatter(
                            x=ew_series["origin_month"],
                            y=ew_series[c3m],
                            mode="lines+markers",
                            name="3M Exposure-Pooled",
                            line=dict(color=ACCENT, width=2.4),
                            marker=dict(size=5.5),
                        )
                    )
                    fig_ets.add_hline(
                        y=bcfg["p75_watch"],
                        line_dash="dash",
                        line_color="rgba(245,158,11,0.65)",
                        annotation_text=f"P75 ({bcfg['p75_watch']}%)",
                        annotation_position="bottom left",
                        annotation_font_color="#FCD34D",
                    )
                    fig_ets.add_hline(
                        y=bcfg["p90_action"],
                        line_dash="dot",
                        line_color="rgba(244,63,94,0.75)",
                        annotation_text=f"P90 ({bcfg['p90_action']}%)",
                        annotation_position="top left",
                        annotation_font_color="#FDA4AF",
                    )
                    style_figure(
                        fig_ets,
                        f"Tren Pergeseran Risiko — {kri_exec.split('(')[0].strip()}",
                        height=355,
                        y_title="% Saldo Pokok Asal",
                        show_bottom_legend=True,
                        y_range=[0, ymax],
                    )
                    st.plotly_chart(fig_ets, width="stretch")
                    latest_1m_val = float(ew_series[c1m].iloc[-1]) if len(ew_series) > 0 else 0.0
                    latest_3m_val = float(ew_series[c3m].iloc[-1]) if len(ew_series) > 0 else 0.0
                    kri_zone, _, _, _ = classify_signal(latest_3m_val, bcfg["p75_watch"], bcfg["p90_action"])
                    render_chart_note(
                        f"Laju perpindahan 3M Exposure-Pooled berada pada {latest_3m_val:.2f}% (angka bulanan 1M: {latest_1m_val:.2f}%), menempatkan pergerakan terkini di zona {kri_zone} terhadap ambang P75 ({bcfg['p75_watch']}%) dan P90 ({bcfg['p90_action']}%).",
                        "Apabila kurva sian bertahan di zona Watch atau menembus Action (≥P90), arahkan pemeriksaan ke cabang dan sektor penyumbang DPK tertinggi pada Operational View.",
                    )

                with ec2:
                    buckets_order = ["0_0_DPD", "1_01_10_DPD", "2_11_30_DPD", "3_31_60_DPD", "4_61_90_DPD", "5_GT_90_DPD", "7_PAID_OFF"]
                    sub_3m = rr_ci[(rr_ci["window_mode"] == "3M_ROLLING") & (rr_ci["origin_month"] == sel_om) & (rr_ci["product_scheme"] == sel_scheme_mvs)]
                    piv_e = sub_3m.pivot(index="origin_bucket", columns="dest_bucket", values="roll_rate_bal_pct").reindex(index=buckets_order[:-1], columns=buckets_order).fillna(0.0)
                    piv_en = sub_3m.pivot(index="origin_bucket", columns="dest_bucket", values="origin_contract_n").reindex(index=buckets_order[:-1], columns=buckets_order).fillna(0).astype(int)
                    ann_e = [[f"{piv_e.iloc[i,j]:.1f}%{'*' if 0 < int(piv_en.iloc[i,0]) < 5 else ''}" for j in range(piv_e.shape[1])] for i in range(piv_e.shape[0])]
                    fig_ehm = go.Figure(
                        go.Heatmap(
                            z=piv_e.values,
                            x=[SHORT_AXIS[c] for c in piv_e.columns],
                            y=[SHORT_AXIS[r] for r in piv_e.index],
                            text=ann_e,
                            texttemplate="%{text}",
                            textfont={"size": 10, "color": "#E2E8F0"},
                            colorscale=[
                                [0.0, "#0C1322"],
                                [0.25, "#132A4A"],
                                [0.60, "#0369A1"],
                                [1.0, "#22D3EE"],
                            ],
                            zmin=0,
                            zmax=100,
                            showscale=False,
                        )
                    )
                    style_figure(fig_ehm, f"Matriks Transisi Saldo 3M Pooled (% · Asal {sel_om})", height=398)
                    fig_ehm.update_layout(yaxis_autorange="reversed", xaxis=dict(tickangle=0), margin=dict(l=12, r=12, t=42, b=34))
                    st.plotly_chart(fig_ehm, width="stretch")
                    esc_dpk_31 = float(piv_e.loc["2_11_30_DPD", "3_31_60_DPD"])
                    cure_dpk_0 = float(piv_e.loc["2_11_30_DPD", "0_0_DPD"])
                    render_chart_note(
                        f"Dari saldo asal bucket 11–30 DPD pada jendela {html.escape(sel_om)}, sebesar {esc_dpk_31:.1f}% bergeser memburuk ke kanan diagonal menuju 31–60 DPD sedangkan {cure_dpk_0:.1f}% kembali lancar ke 0 DPD (tanda * menandakan sampel di bawah 5 kontrak).",
                        "Telusuri bucket asal yang memiliki proporsi perpindahan tinggi di sebelah kanan diagonal utama untuk menahan laju eskalasi sebelum melewati batas 90 DPD.",
                    )

                es1, es2 = st.columns(2)
                with es1:
                    sec_agg = f_bridge.groupby("economic_sector").agg(pokok=("total_principal_ojk_juta", "sum")).reset_index().sort_values("pokok", ascending=True)
                    fig_sec = px.bar(sec_agg, x="pokok", y="economic_sector", orientation="h", color_discrete_sequence=[BLUE_MUTED])
                    style_figure(fig_sec, "Distribusi Pokok Pembiayaan per Sektor (Rp Juta)", height=250)
                    st.plotly_chart(fig_sec, width="stretch")
                    if len(sec_agg) > 0:
                        top_sec_row = sec_agg.iloc[-1]
                        top_sec_pct = float(top_sec_row["pokok"]) / max(1.0, tot_pokok) * 100.0
                        render_chart_note(
                            f"Portofolio pokok pembiayaan paling banyak berada pada sektor {html.escape(str(top_sec_row['economic_sector']))} sebesar {fmt_rp(float(top_sec_row['pokok']))} ({top_sec_pct:.1f}% dari total pokok aktif).",
                            "Pantau keselarasan antara konsentrasi eksposur sektor terbesar dan arus tunggakan dini agar tekanan sektoral dapat diantisipasi lebih awal.",
                        )
                with es2:
                    br_dpk = f_bridge.groupby("kskc_code").agg(dpk=("principal_dpk_proxy_11_90_juta", "sum")).reset_index().sort_values("dpk", ascending=True).tail(7)
                    fig_br = px.bar(br_dpk, x="dpk", y="kskc_code", orientation="h", color_discrete_sequence=["#94A3B8"])
                    style_figure(fig_br, "7 Cabang dengan Eksposur DPK (11–90 DPD) Terbesar (Rp Juta)", height=250)
                    st.plotly_chart(fig_br, width="stretch")
                    if len(br_dpk) > 0:
                        top_br_row = br_dpk.iloc[-1]
                        top_br_share = float(top_br_row["dpk"]) / max(1.0, pokok_dpk) * 100.0
                        render_chart_note(
                            f"Saldo DPK (11–90 DPD) terbesar tercatat pada {html.escape(str(top_br_row['kskc_code']))} senilai {fmt_rp(float(top_br_row['dpk']))} ({top_br_share:.1f}% dari total DPK pada cakupan terpilih).",
                            "Prioritaskan koordinasi tinjauan grup debitur P1 dan P2 pada cabang penyumbang DPK teratas untuk mencegah migrasi ke kategori NPF.",
                        )

        elif exec_nav == EXEC_TABS[1]:
            vc1, vc2 = st.columns([1.2, 1.0])
            with vc1:
                if len(vintage) > 0:
                    v_sub = vintage if sel_scheme_mvs in ("ALL_PORTFOLIO", "FACTORING") else vintage[vintage["product_scheme"] == sel_scheme_mvs]
                    v_grp = v_sub.groupby(["vintage_month", "mob"]).agg(init_p=("observed_initial_principal_juta", "sum"), ev11_p=("ever_11dpd_init_principal_juta", "sum")).reset_index()
                    v_grp["rate"] = v_grp["ev11_p"] / v_grp["init_p"].replace(0, np.nan) * 100.0
                    c_show = sorted(v_grp["vintage_month"].unique())[-6:]
                    fig_v = px.line(
                        v_grp[v_grp["vintage_month"].isin(c_show)],
                        x="mob",
                        y="rate",
                        color="vintage_month",
                        markers=True,
                        color_discrete_sequence=[ACCENT, EMERALD, AMBER, "#818CF8", ROSE, "#94A3B8"],
                    )
                    fig_v.add_vline(x=6, line_dash="dash", line_color="rgba(245,158,11,0.6)", annotation_text="MOB-6")
                    fig_v.add_vline(x=9, line_dash="dash", line_color="rgba(244,63,94,0.6)", annotation_text="MOB-9")
                    style_figure(fig_v, "Conditional Vintage — Kumulatif Pernah ≥11 DPD (% Saldo Awal)", height=345, x_title="Month-on-Book (MOB)", y_title="Kumulatif ≥11 DPD (%)")
                    st.plotly_chart(fig_v, width="stretch")
                    v_mob6 = v_grp[(v_grp["vintage_month"].isin(c_show)) & (v_grp["mob"] == 6)].dropna(subset=["rate"])
                    mob6_note = ""
                    if len(v_mob6) > 0:
                        worst_m6 = v_mob6.sort_values("rate", ascending=False).iloc[0]
                        mob6_note = f"; pada titik evaluasi MOB-6, kohort {html.escape(str(worst_m6['vintage_month']))} mencatat akumulasi tertinggi sebesar {float(worst_m6['rate']):.2f}%"
                    render_chart_note(
                        f"Kurva memantau akumulasi saldo awal kontrak non-Factoring yang pernah menyentuh ≥11 DPD menurut usia angsuran, dengan titik kontrol kualitas pencairan pada MOB-6 dan MOB-9{mob6_note}.",
                        "Evaluasi kembali standar seleksi awal serta kecukupan agunan pada kohort pencairan yang kurvanya menanjak lebih curam sebelum melewati angsuran ke-6.",
                    )
                else:
                    st.info("Tidak terdapat kontrak non-Factoring bertenor ≥9 bulan pada cakupan filter ini.")
            with vc2:
                f_sub = fact[fact["snapshot_date"] == sel_month].sort_values("factoring_principal_juta", ascending=False)
                st.markdown("###### Pemantauan Payor Anjak Piutang (Factoring 1–6 Bulan)")
                st.dataframe(f_sub, width="stretch", hide_index=True, height=325)

        elif exec_nav == EXEC_TABS[2]:
            kpis = meta["kpis"]
            c_a, c_b = st.columns([1.0, 1.2])
            with c_a:
                bt_df = pd.DataFrame(
                    [
                        ("KPI-A1: Precision (↑)", "Aturan Naif (1–30 DPD)", kpis["KPI_A1_naive_baseline_precision_pct"]),
                        ("KPI-A1: Precision (↑)", "AURA RMIS (MVS)", kpis["KPI_A1_alert_precision_pct"]),
                        ("KPI-A3: False Alarm (↓)", "Aturan Naif (1–30 DPD)", kpis["KPI_A3_naive_baseline_far_pct"]),
                        ("KPI-A3: False Alarm (↓)", "AURA RMIS (MVS)", kpis["KPI_A3_false_alarm_rate_pct"]),
                    ],
                    columns=["Metrik", "Pendekatan", "Persentase (%)"],
                )
                fig_bt = px.bar(
                    bt_df,
                    x="Metrik",
                    y="Persentase (%)",
                    color="Pendekatan",
                    barmode="group",
                    text="Persentase (%)",
                    color_discrete_map={"Aturan Naif (1–30 DPD)": "#475569", "AURA RMIS (MVS)": ACCENT},
                )
                fig_bt.update_traces(texttemplate="%{text:.2f}%", textposition="outside", textfont=dict(color="#E2E8F0"))
                style_figure(fig_bt, "Evaluasi Backtest Historis: AURA RMIS vs Baseline Naif", height=320, show_bottom_legend=True, y_range=[0, max(45.0, kpis["KPI_A1_alert_precision_pct"] * 1.3)])
                st.plotly_chart(fig_bt, width="stretch")
                render_chart_note(
                    f"Penyaringan AURA RMIS meningkatkan Alert Precision dari {kpis['KPI_A1_naive_baseline_precision_pct']:.2f}% menjadi {kpis['KPI_A1_alert_precision_pct']:.2f}% dan menurunkan tingkat alarm palsu dari {kpis['KPI_A3_naive_baseline_far_pct']:.2f}% ke {kpis['KPI_A3_false_alarm_rate_pct']:.2f}%, dengan Exposure-Weighted Recall {kpis['KPI_A2_exposure_weighted_recall_pct']:.2f}% serta konsistensi rekonsiliasi {kpis['KPI_A5_roll_rate_consistency_pct']:.2f}%.",
                    "Terapkan aturan sinyal multi-kriteria ini sebagai penyaring antrean tinjauan kredit agar alokasi waktu analis terfokus pada eksposur yang berisiko nyata mengalami eskalasi.",
                )
            with c_b:
                rec = dq["basis_reconciliation_latest_juta"]
                rec_df = pd.DataFrame(
                    [
                        ("Piutang Bruto (Basis DPD)", rec["gross_receivable_total_juta"], "Penyebut umur DPD laporan keuangan"),
                        ("— Umur 1–30 DPD (Bruto)", rec["gross_1_30_dpd_juta"], "1–10 DPD (Lancar OJK) + 11–30 DPD (DPK Awal)"),
                        ("— Umur 31–90 DPD (Bruto)", rec["gross_31_90_dpd_juta"], "Ambang pemburukan operasional"),
                        ("Pokok Pembiayaan (Basis OJK)", rec["ojk_principal_total_juta"], "Penyebut Lancar, DPK, & NPF Gross"),
                        ("— DPK Proxy (11–90 DPD Pokok)", rec["ojk_dpk_proxy_11_90_principal_juta"], "Perkiraan DPK berbasis DPD"),
                        ("— NPF Gross (>90 DPD Pokok)", rec["ojk_npf_gt_90_principal_juta"], "Pembiayaan bermasalah vs batas ≤5%"),
                        ("Ref. Stage 2 PSAK 109 (Bruto)", rec["psak109_stage2_gross_ref_juta"], "Referensi akuntansi read-only"),
                    ],
                    columns=["Basis Metrik", "Saldo (Rp Juta)", "Keterangan"],
                )
                st.dataframe(
                    rec_df,
                    column_config={"Saldo (Rp Juta)": st.column_config.NumberColumn("Saldo (Rp Juta)", format="Rp %,.1f")},
                    width="stretch",
                    hide_index=True,
                    height=315,
                )
        else:
            render_data_upload_studio()

    # =========================================================================
    # PERSONA B: OPERATIONAL VIEW (PUSAT & CABANG RLS)
    # =========================================================================
    else:
        if is_branch_rls and locked_branch:
            st.markdown(
                f'<div class="rls-strip">Row-Level Security aktif untuk wilayah <strong>{html.escape(locked_branch)}</strong> — '
                f'seluruh daftar antrean debitur dan agregasi cabang di bawah dibatasi hanya pada portofolio cabang ini.</div>',
                unsafe_allow_html=True,
            )

        ops_nav = st.radio(
            "Modul Operasional",
            OPS_TABS,
            horizontal=True,
            label_visibility="collapsed",
        )

        if ops_nav == OPS_TABS[0]:
            with st.container(border=True):
                flt1, flt2, flt3 = st.columns([1.15, 1.05, 1.0])
                with flt1:
                    if is_branch_rls and locked_branch:
                        st.text_input("Cakupan Cabang (RLS)", value=locked_branch, disabled=True)
                        rls_choice = locked_branch
                    else:
                        all_k = ["Semua Cabang (Kantor Pusat)"] + avail_kskc
                        rls_choice = st.selectbox("Filter Cabang / KSKC", all_k, index=0)
                all_sectors = ["Semua Sektor"] + sorted(prio["economic_sector"].unique().tolist())
                with flt2:
                    sec_choice = st.selectbox("Filter Sektor Ekonomi", all_sectors, index=0)
                prio_tiers = [
                    "Semua Kelas (P1–P4)",
                    "P1 - Tinjau Utama Segera",
                    "P2 - Tinjau Prioritas Kedua",
                    "P3 - Tinjau Terjadwal",
                    "P4 - Pantau Rutin",
                ]
                with flt3:
                    prio_filter = st.selectbox("Filter Kelas Prioritas", prio_tiers, index=0)

            f_prio = prio[prio["snapshot_date"] == sel_month].copy()
            if is_branch_rls and locked_branch:
                f_prio = f_prio[f_prio["kskc_code"] == locked_branch]
            elif not str(rls_choice).startswith("Semua Cabang"):
                f_prio = f_prio[f_prio["kskc_code"] == rls_choice]
            if sec_choice != "Semua Sektor":
                f_prio = f_prio[f_prio["economic_sector"] == sec_choice]

            ew_queue = f_prio[f_prio["signal_tier"].isin(["S1 (1–10 DPD)", "S2 (11–30 DPD)", "S3 (31–90 DPD)"])].copy()
            p1_cnt = int((ew_queue["priority_class"].str.startswith("P1")).sum())
            p1_exp = float(ew_queue.loc[ew_queue["priority_class"].str.startswith("P1"), "group_principal_juta"].sum())
            fb_now = fb_kskc[fb_kskc["snapshot_date"] == sel_month]
            peer_med = float(fb_now["cross_kskc_median_early_pct"].iloc[0]) if len(fb_now) > 0 else 0.0
            cur_early_pct = gross_1_30 / max(1.0, tot_gross) * 100.0

            render_metric_grid(
                [
                    {
                        "label": "Grup Debitur Masuk Antrean (1–90 DPD)",
                        "val": f"{len(ew_queue)} Grup",
                        "sub": f"Dari {len(f_prio)} grup aktif pada filter terpilih",
                        "badge": "One-Obligor",
                    },
                    {
                        "label": "Kelas P1 (Tinjau Utama Segera)",
                        "val": f"{p1_cnt} Grup",
                        "sub": f"Eksposur Pokok P1: {fmt_rp(p1_exp)}",
                        "badge": "Prioritas 1",
                        "dot": "rose" if p1_cnt > 0 else "emerald",
                        "badge_bg": "rgba(244, 63, 94, 0.14)" if p1_cnt > 0 else "rgba(16, 185, 129, 0.14)",
                        "badge_fg": "#FDA4AF" if p1_cnt > 0 else "#6EE7B7",
                    },
                    {
                        "label": "Rasio 1–30 DPD vs Median Cabang",
                        "val": f"{cur_early_pct:.2f}%",
                        "sub": f"Median Peer Nasional: {peer_med:.2f}%",
                        "badge": "Di Atas Median" if cur_early_pct > peer_med else "≤ Median",
                        "dot": "amber" if cur_early_pct > peer_med else "emerald",
                    },
                ]
            )

            g1, g2 = st.columns(2)
            with g1:
                diag_k = f_prio[f_prio["group_worst_dpd"] >= 1].groupby("kskc_code").agg(early_risk_principal=("group_principal_juta", "sum")).reset_index().sort_values("early_risk_principal", ascending=True).tail(8)
                fig_dk = px.bar(diag_k, x="early_risk_principal", y="kskc_code", orientation="h", color_discrete_sequence=[BLUE_MUTED])
                style_figure(fig_dk, "Kontribusi Pokok Menunggak (≥1 DPD) per Cabang", height=245, x_title="Pokok (Rp Juta)")
                st.plotly_chart(fig_dk, width="stretch")
                if len(diag_k) > 0:
                    top_dk = diag_k.iloc[-1]
                    render_chart_note(
                        f"Eksposur pokok grup menunggak (≥1 DPD) terbesar pada filter ini berada di {html.escape(str(top_dk['kskc_code']))} sebesar {fmt_rp(float(top_dk['early_risk_principal']))}.",
                        "Saring daftar antrean pada cabang kontributor tertinggi untuk memeriksa apakah kenaikan didorong oleh satu grup korporasi besar atau tersebar merata.",
                    )
            with g2:
                r96_agg = f_prio[f_prio["group_worst_dpd"] >= 1].groupby("rule96_grade").agg(pokok_juta=("group_principal_juta", "sum"), grup_cnt=("masked_group_id", "count")).reset_index()
                fig_r96 = px.bar(r96_agg, x="rule96_grade", y="pokok_juta", text="grup_cnt", color_discrete_sequence=["#64748B"])
                fig_r96.update_traces(textposition="outside", textfont=dict(color="#E2E8F0"))
                style_figure(fig_r96, "Eksposur Menunggak menurut Grading Rule 96 (Angka = Grup)", height=245, y_range=[0, max(100.0, float(r96_agg["pokok_juta"].max()) * 1.25) if len(r96_agg) > 0 else 100.0])
                st.plotly_chart(fig_r96, width="stretch")
                if len(r96_agg) > 0:
                    top_r96 = r96_agg.sort_values("pokok_juta", ascending=False).iloc[0]
                    render_chart_note(
                        f"Distribusi pokok menunggak tertinggi tercatat pada kategori {html.escape(str(top_r96['rule96_grade']))} dengan nilai {fmt_rp(float(top_r96['pokok_juta']))} ({int(top_r96['grup_cnt'])} grup).",
                        "Periksa kesesuaian antara peringkat Rule 96 awal dan perilaku pembayaran aktual guna mengidentifikasi grup berperingkat baik yang mulai mengalami tekanan arus kas.",
                    )

            p1, p2 = st.columns([0.9, 1.6])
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
                fig_m = go.Figure(
                    go.Heatmap(
                        z=[[3, 4, 4], [2, 3, 4], [1, 2, 3]],
                        x=["E1 (<P50)", "E2 (P50–80)", "E3 (≥P80)"],
                        y=["S3 (31–90d)", "S2 (11–30d)", "S1 (1–10d)"],
                        text=labels_3x3,
                        texttemplate="%{text}",
                        textfont={"size": 10.5, "color": "#F8FAFC"},
                        colorscale=[[0.0, "#111A2E"], [0.33, "#163256"], [0.66, "#78350F"], [1.0, "#881337"]],
                        showscale=False,
                    )
                )
                style_figure(fig_m, "Matriks Prioritas 3×3 (Sinyal × Eksposur)", height=280)
                fig_m.update_layout(yaxis_autorange="reversed", xaxis=dict(tickangle=0, tickfont=dict(size=10)))
                st.plotly_chart(fig_m, width="stretch")
                p2_cnt = int((ew_queue["priority_class"].str.startswith("P2")).sum())
                render_chart_note(
                    f"Persilangan tingkat keterlambatan (S1–S3) dan kuantil eksposur pokok satu grup debitur (E1–E3) menempatkan {p1_cnt} grup pada kelas P1 ({fmt_rp(p1_exp)}) serta {p2_cnt} grup pada kelas P2.",
                    "Jalankan peninjauan manusia secara berurutan mulai dari sel P1 di kanan-atas menuju P2, tanpa menjadikannya keputusan kredit otomatis.",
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
                st.caption("Pilih salah satu baris pada tabel untuk menampilkan profil grup dan histori DPD 18 bulan di bawah:")
                sel_event = st.dataframe(
                    disp_q[table_cols],
                    column_config={
                        "priority_class": "Prioritas",
                        "masked_group_id": "ID Grup",
                        "kskc_code": "Cabang",
                        "economic_sector": "Sektor",
                        "group_worst_dpd": st.column_config.ProgressColumn("Worst DPD", format="%d hr", min_value=0, max_value=90),
                        "group_principal_juta": st.column_config.NumberColumn("Pokok Grup", format="Rp %,.0f Jt"),
                        "audit_reason_2col": "Dasar Matriks",
                        "rule96_grade": "Rule 96",
                        "followup_status_readonly": "Status Tindak Lanjut",
                    },
                    width="stretch",
                    hide_index=True,
                    height=245,
                    on_select="rerun",
                    selection_mode="single-row",
                    key="prio_queue_table",
                )
                st.download_button(
                    label=f"Ekspor Antrean Terfilter ({len(disp_q)} Grup · CSV Tanpa PII)",
                    data=disp_q[table_cols].to_csv(index=False).encode("utf-8"),
                    file_name=f"aura_rmis_priority_queue_{sel_month}.csv",
                    mime="text/csv",
                )

            if len(disp_q) > 0:
                selected_rows = sel_event.selection.rows if (sel_event is not None and hasattr(sel_event, "selection")) else []
                chosen_idx = selected_rows[0] if len(selected_rows) > 0 and selected_rows[0] < len(disp_q) else 0
                g_row = disp_q.iloc[chosen_idx]
                sel_gid = str(g_row["masked_group_id"])
                g_hist = prio[prio["masked_group_id"] == sel_gid].sort_values("snapshot_date")

                d_left, d_right = st.columns([0.92, 1.58])
                with d_left:
                    st.markdown(
                        f"""
                        <div class="detail-panel">
                            <div class="guide-kicker">Detail Grup Terpilih (One-Obligor)</div>
                            <div style="font-family:'JetBrains Mono',monospace;font-size:1.15rem;font-weight:600;color:#F8FAFC;margin:4px 0 10px 0;">
                                {html.escape(sel_gid)} · <span style="color:#FDA4AF;">{html.escape(str(g_row['priority_class']).split(' ')[0])}</span>
                            </div>
                            <div style="font-size:0.79rem;color:#94A3B8;line-height:1.68;">
                                <strong style="color:#CBD5E1;">Cabang &amp; Sektor:</strong> {html.escape(str(g_row['kskc_code']))} · {html.escape(str(g_row['economic_sector']))}<br>
                                <strong style="color:#CBD5E1;">Eksposur Pokok / Bruto:</strong> {fmt_rp(float(g_row['group_principal_juta']))} / {fmt_rp(float(g_row['group_gross_juta']))}<br>
                                <strong style="color:#CBD5E1;">Kontrak Aktif:</strong> {int(g_row['active_contracts_in_group'])} ({html.escape(str(g_row['active_schemes']))})<br>
                                <strong style="color:#CBD5E1;">Agunan &amp; Rule 96:</strong> {html.escape(str(g_row['collateral_brands']))} · {html.escape(str(g_row['rule96_grade']))}<br>
                                <strong style="color:#CBD5E1;">Dasar Prioritas:</strong> {html.escape(str(g_row['audit_reason_2col']))}<br>
                                <strong style="color:#CBD5E1;">Tindak Lanjut:</strong> {html.escape(str(g_row['followup_status_readonly']))}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                with d_right:
                    y_top = max(95.0, float(g_hist["group_worst_dpd"].max()) * 1.16)
                    fig_gh = go.Figure()
                    fig_gh.add_hrect(y0=11, y1=30, fillcolor=AMBER, opacity=0.07, line_width=0)
                    fig_gh.add_hrect(y0=31, y1=y_top, fillcolor=ROSE, opacity=0.08, line_width=0)
                    fig_gh.add_trace(
                        go.Scatter(
                            x=g_hist["snapshot_date"],
                            y=g_hist["group_worst_dpd"],
                            mode="lines+markers",
                            line=dict(color=ACCENT, width=2.3),
                            marker=dict(size=5.5),
                        )
                    )
                    fig_gh.add_hline(y=11, line_dash="dash", line_color="rgba(245,158,11,0.6)", annotation_text="DPK 11d")
                    fig_gh.add_hline(y=31, line_dash="dot", line_color="rgba(244,63,94,0.7)", annotation_text="31d")
                    style_figure(fig_gh, f"Histori 18 Bulan Worst DPD — {sel_gid}", height=235, y_title="DPD (Hari)", y_range=[0, y_top])
                    st.plotly_chart(fig_gh, width="stretch")
                    dpk_months_cnt = int((g_hist["group_worst_dpd"] >= 11).sum())
                    peak_dpd_18m = int(g_hist["group_worst_dpd"].max())
                    cur_dpd_g = int(g_row["group_worst_dpd"])
                    render_chart_note(
                        f"Selama 18 bulan pengamatan, {html.escape(sel_gid)} menyentuh zona DPK (≥11 DPD) pada {dpk_months_cnt} periode dengan puncak keterlambatan {peak_dpd_18m} hari dan posisi saat ini {cur_dpd_g} hari.",
                        "Bedakan keterlambatan berulang dari lonjakan baru satu periode untuk menentukan kebutuhan konfirmasi penagihan terfokus atau evaluasi restrukturisasi oleh pejabat berwenang.",
                    )

        elif ops_nav == OPS_TABS[1]:
            with st.container(border=True):
                oc1, oc2 = st.columns(2)
                with oc1:
                    win_choice = st.radio("Jendela Roll-Rate", ["3M_ROLLING (3 Bulan)", "1M_SINGLE (1 Bulan)"], horizontal=True)
                with oc2:
                    basis_choice = st.radio("Basis & Selang Kepercayaan 95%", ["Saldo Pokok (Bootstrap CI)", "Jumlah Kontrak (Wilson CI)"], horizontal=True)

            w_code = "1M_SINGLE" if "1M_SINGLE" in win_choice else "3M_ROLLING"
            is_bal = "Saldo" in basis_choice
            val_col = "roll_rate_bal_pct" if is_bal else "roll_rate_cnt_pct"
            lo_col = "bootstrap_bal_ci95_low" if is_bal else "wilson_cnt_ci95_low"
            hi_col = "bootstrap_bal_ci95_high" if is_bal else "wilson_cnt_ci95_high"
            buckets_order = ["0_0_DPD", "1_01_10_DPD", "2_11_30_DPD", "3_31_60_DPD", "4_61_90_DPD", "5_GT_90_DPD", "7_PAID_OFF"]

            sub_ci = rr_ci[(rr_ci["window_mode"] == w_code) & (rr_ci["origin_month"] == sel_om) & (rr_ci["product_scheme"] == sel_scheme_mvs)].copy()
            insp_bucket = st.radio(
                "Bucket Asal (Distribusi Tujuan & 95% CI)",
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

            fig_ci = go.Figure(
                go.Bar(
                    x=b_slice["dest_label"],
                    y=b_slice[val_col],
                    text=[f"{v:.1f}%" for v in b_slice[val_col]],
                    textposition="outside",
                    textfont=dict(color="#E2E8F0"),
                    marker_color=[
                        EMERALD if (d.startswith("0 DPD") or d == "Lunas") else (AMBER if (d.startswith("1–10") or d.startswith("11–30")) else ROSE)
                        for d in b_slice["dest_label"]
                    ],
                    error_y=dict(type="data", symmetric=False, array=b_slice["err_plus"], arrayminus=b_slice["err_minus"], color="#94A3B8", thickness=1.4, width=5),
                )
            )
            style_figure(fig_ci, f"Distribusi Tujuan dari {BUCKET_LABELS[insp_bucket]} (n={n_b} Kontrak · Error-Bar 95% CI)", height=270, y_title="Transisi (%)", y_range=[0, 115])
            st.plotly_chart(fig_ci, width="stretch")
            if len(b_slice) > 0:
                top_b_row = b_slice.sort_values(val_col, ascending=False).iloc[0]
                render_chart_note(
                    f"Dari {n_b} kontrak asal pada {html.escape(BUCKET_LABELS[insp_bucket])}, perpindahan terbesar menuju {html.escape(str(top_b_row['dest_label']))} sebesar {float(top_b_row[val_col]):.1f}% (rentang keyakinan 95%: {float(top_b_row[lo_col]):.1f}%–{float(top_b_row[hi_col]):.1f}%); batang hijau mencerminkan pemulihan, kuning tertahan di tunggakan awal, dan merah eskalasi.",
                    "Apabila garis rentang 95% CI tampak lebar akibat ukuran sampel terbatas, gunakan jendela 3M_ROLLING sebagai rujukan utama sebelum menetapkan eskalasi status risiko segmen.",
                )

            st.markdown("###### Simulator Sensitivitas Ambang Kuantil (What-If)")
            sc1, sc2, sc3 = st.columns([1.2, 1.0, 1.0])
            with sc1:
                sim_lbl = st.selectbox(
                    "Indikator KRI",
                    [
                        "new_delinq_0_to_1_10_pct — Arus Baru 0 → 1–10 DPD",
                        "roll_1_10_to_11_30_pct_3m_pooled — Transisi 1–10 → 11–30 DPD",
                        "roll_11_30_to_31_60_pct_3m_pooled — Eskalasi 11–30 → 31–60 DPD",
                    ],
                )
            with sc2:
                qw = st.slider("Kuantil Watch", 60, 85, 75, 5)
            with sc3:
                qa = st.slider("Kuantil Action", 80, 95, 90, 5)
            scol = sim_lbl.split(" ")[0]
            if scol not in ew_series.columns:
                scol = scol.replace("_3m_pooled", "")
            svals = ew_series[scol].dropna()
            eff_qa = max(qw + 5, qa)
            w_cut = round(float(np.percentile(svals, qw)), 2) if len(svals) > 0 else 3.0
            a_cut = round(float(np.percentile(svals, eff_qa)), 2) if len(svals) > 0 else 5.0
            fig_sim = go.Figure(
                go.Bar(
                    x=ew_series["origin_month"],
                    y=ew_series[scol],
                    marker_color=[ROSE if v >= a_cut else (AMBER if v >= w_cut else BLUE_MUTED) for v in ew_series[scol]],
                )
            )
            fig_sim.add_hline(y=w_cut, line_dash="dash", line_color="rgba(245,158,11,0.65)", annotation_text=f"P{qw} ({w_cut}%)")
            fig_sim.add_hline(y=a_cut, line_dash="dot", line_color="rgba(244,63,94,0.75)", annotation_text=f"P{eff_qa} ({a_cut}%)")
            style_figure(fig_sim, f"Frekuensi Sinyal Historis pada Pengaturan P{qw} / P{eff_qa}", height=265)
            st.plotly_chart(fig_sim, width="stretch")
            n_act_m = int((svals >= a_cut).sum())
            n_wat_m = int(((svals >= w_cut) & (svals < a_cut)).sum())
            render_chart_note(
                f"Pengaturan ambang P{qw} ({w_cut}%) dan P{eff_qa} ({a_cut}%) menghasilkan {n_act_m} bulan berstatus Action (merah) serta {n_wat_m} bulan berstatus Watch (kuning) dari {len(svals)} periode pengamatan.",
                "Sesuaikan sensitivitas kuantil bersama pemilik proses manajemen risiko agar frekuensi sinyal Action seimbang dengan kapasitas peninjauan bulanan.",
            )

        elif ops_nav == OPS_TABS[2]:
            render_data_upload_studio()

        else:
            c_sql, c_glo = st.columns([1.15, 1.0])
            with c_sql:
                st.markdown("###### Read-Only SQL Analytical Views (`sql/rmis_analytical_views.sql`)")
                st.markdown(f'<div class="sql-pre">{html.escape(sql_code)}</div>', unsafe_allow_html=True)
            with c_glo:
                st.markdown("###### Kamus Metrik & Kelengkapan Kolom")
                glossary_df = pd.DataFrame(
                    [
                        ("DPD (Piutang Bruto)", "Hari keterlambatan angsuran kontraktual berbasis saldo bruto."),
                        ("1–10 DPD (Lancar Dini)", "Masih berstatus Lancar OJK; jendela intervensi pra-DPK."),
                        ("DPK & NPF (Pokok OJK)", "DPK (11–90d) dan NPF (>90d) dihitung atas Outstanding Principal."),
                        ("Stage 2 PSAK 109", "Klasifikasi pencadangan akuntansi read-only (tidak identik dgn 31–90d)."),
                        ("3M Exposure-Pooled", "Rasio perpindahan gabungan 3 bulan untuk menstabilkan sel bersampel kecil."),
                        ("One-Obligor", "Risiko grup korporasi ditentukan oleh kontrak dengan DPD terburuk di grupnya."),
                    ],
                    columns=["Konsep", "Definisi Ringkas"],
                )
                st.dataframe(glossary_df, width="stretch", hide_index=True, height=235)
                st.dataframe(dq_comp, width="stretch", hide_index=True, height=175)

    st.markdown(
        '<div class="app-footer">'
        "<span>AURA RMIS v1.0.0 · Actionable Unified Risk Analytics (SANF Case Study Prototype)</span>"
        "<span>100% Synthetic Default Data · 0% PII · Muhammad Ad'hiya Hartono (Statistika UB)</span>"
        "</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
