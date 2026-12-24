#!/usr/bin/env python3
"""
Generates high-DPI (300 DPI) analytical charts and conceptual dashboard mockup
for Final_Presentation.pptx (07_Presentation/assets/).
All figures use the corporate financial light palette and strictly verified numbers
or explicitly labeled synthetic data (for the Slide 5 conceptual dashboard mockup).
"""

import pathlib
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "07_Presentation" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

NAVY = "#0F294A"
BLUE = "#1D5B9B"
TEAL = "#0D8A8A"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
SLATE_DARK = "#1E293B"
SLATE_MID = "#475569"
SLATE_LIGHT = "#CBD5E1"
BG_CARD = "#FFFFFF"
BG_SOFT = "#F8FAFC"
BG_TINT = "#F1F5F9"

plt.rcParams["font.sans-serif"] = ["Segoe UI", "Calibri", "Arial", "DejaVu Sans"]
plt.rcParams["axes.edgecolor"] = SLATE_LIGHT


def check_script_word_counts() -> None:
    script_path = ROOT / "07_Presentation" / "Speaker_Script.md"
    txt = script_path.read_text(encoding="utf-8")
    sections = re.split(r"^###\s+(\d+\..+)$", txt, flags=re.M)
    total_words = 0
    print("=== SPEAKER SCRIPT SPOKEN WORD COUNT AUDIT ===")
    for i in range(1, len(sections), 2):
        header = sections[i].strip()
        body = sections[i + 1].split("\n---\n")[0]
        spoken = re.sub(r"`\[[^\]]*\]`", " ", body)
        spoken = re.sub(r"[*_`#>-]", " ", spoken)
        words = [w for w in spoken.split() if w.strip()]
        total_words += len(words)
        print(f"  {header}: {len(words)} kata")
    est_min = total_words / 132.0
    print(f"  TOTAL KATA DIUCAPKAN: {total_words} kata (~{est_min:.2f} menit pada 132 kata/menit)\n")


def make_slide2_chart() -> None:
    """Slide 2 analytical chart: Early-stage DPD & DPK movement vs low NPF Gross (FY24 vs FY25)."""
    fig = plt.figure(figsize=(6.0, 3.55), dpi=300, facecolor=BG_CARD)
    gs = fig.add_gridspec(2, 1, height_ratios=[1.15, 0.95], hspace=0.52)

    # Top subplot: Early Delinquency Balances (Rp Miliar) FY2024 vs FY2025
    ax1 = fig.add_subplot(gs[0])
    ax1.set_facecolor(BG_CARD)
    categories = [
        "1–30 DPD\n(Piutang Bruto)",
        "DPK 11–90 DPD+Kual.\n(Pokok OJK)",
        "31–90 DPD\n(Piutang Bruto)",
        ">90 DPD\n(Piutang Bruto)",
    ]
    fy24 = [260.47, 87.26, 57.81, 17.81]
    fy25 = [377.49, 155.17, 88.03, 23.83]
    yoy = ["+44,9%", "+77,8%", "+52,3%", "+33,8%"]

    x = np.arange(len(categories))
    w = 0.34
    b1 = ax1.bar(x - w / 2, fy24, width=w, color="#94A3B8", label="31 Des 2024", zorder=3)
    b2 = ax1.bar(x + w / 2, fy25, width=w, color=[BLUE, TEAL, BLUE, NAVY], label="31 Des 2025", zorder=3)

    ax1.set_title(
        "Pergerakan Saldo Tunggakan Dini vs >90 DPD SANF (Rp Miliar) [S-02]",
        fontsize=9.2, fontweight="bold", color=NAVY, pad=8, loc="left"
    )
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, fontsize=7.3, color=SLATE_DARK)
    ax1.set_ylim(0, 465)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.45, color=SLATE_LIGHT, zorder=0)
    ax1.tick_params(axis="y", labelsize=7.2, colors=SLATE_MID)
    for spine in ("top", "right"):
        ax1.spines[spine].set_visible(False)

    for rect in b1:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 6, f"{h:.1f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=6.6, color=SLATE_MID)
    for rect, pct in zip(b2, yoy):
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 6,
                 f"{h:.1f}\n({pct})".replace(".", ","),
                 ha="center", va="bottom", fontsize=6.8, fontweight="bold", color=NAVY)

    ax1.legend(frameon=False, fontsize=7.2, loc="upper right", ncol=2)

    # Bottom subplot: Portfolio Sector Share & NPF Benchmark
    gs_bot = gs[1].subgridspec(1, 2, wspace=0.28)
    ax2 = fig.add_subplot(gs_bot[0])
    ax2.set_facecolor(BG_CARD)
    sec_labels = ["Pertambangan\n(45% BB, 14% Non)", "Transportasi &\nLogistik", "4 Sektor Produktif\nLainnya"]
    sec_vals = [59, 23, 18]
    sec_cols = [NAVY, TEAL, "#94A3B8"]
    y_pos = np.arange(len(sec_labels))[::-1]
    bars = ax2.barh(y_pos, sec_vals, height=0.55, color=sec_cols, zorder=3)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(sec_labels, fontsize=6.9, color=SLATE_DARK)
    ax2.set_xlim(0, 76)
    ax2.set_title("Konsentrasi Sektor FY25 [S-01]", fontsize=8.4, fontweight="bold", color=NAVY, loc="left", pad=5)
    ax2.xaxis.grid(True, linestyle="--", alpha=0.45, color=SLATE_LIGHT, zorder=0)
    ax2.tick_params(axis="x", labelsize=6.8, colors=SLATE_MID)
    for spine in ("top", "right"):
        ax2.spines[spine].set_visible(False)
    for bar, val in zip(bars, sec_vals):
        ax2.text(val + 1.5, bar.get_y() + bar.get_height() / 2, f"{val}%",
                 va="center", ha="left", fontsize=7.3, fontweight="bold", color=NAVY)

    ax3 = fig.add_subplot(gs_bot[1])
    ax3.set_facecolor(BG_CARD)
    npf_labels = ["SANF\nDes 2024", "SANF\nDes 2025", "Industri PP\nOkt 2026"]
    npf_vals = [0.33, 0.56, 2.94]
    npf_cols = ["#94A3B8", TEAL, AMBER]
    nx = np.arange(len(npf_labels))
    nb = ax3.bar(nx, npf_vals, width=0.48, color=npf_cols, zorder=3)
    ax3.set_xticks(nx)
    ax3.set_xticklabels(npf_labels, fontsize=6.9, color=SLATE_DARK)
    ax3.set_ylim(0, 3.7)
    ax3.set_title("NPF Gross: SANF vs Industri [S-02, S-09]", fontsize=8.4, fontweight="bold", color=NAVY, loc="left", pad=5)
    ax3.yaxis.grid(True, linestyle="--", alpha=0.45, color=SLATE_LIGHT, zorder=0)
    ax3.tick_params(axis="y", labelsize=6.8, colors=SLATE_MID)
    for spine in ("top", "right"):
        ax3.spines[spine].set_visible(False)
    for rect, v in zip(nb, npf_vals):
        ax3.text(rect.get_x() + rect.get_width() / 2, v + 0.09,
                 f"{v:.2f}%".replace(".", ","),
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold", color=NAVY)

    fig.subplots_adjust(left=0.19, right=0.98, top=0.91, bottom=0.11)
    fig.savefig(ASSETS / "slide2_early_risk_chart.png", dpi=300)
    plt.close(fig)
    print("[OK] Generated slide2_early_risk_chart.png")


def make_slide4_fishbone() -> None:
    """Concise Executive Fishbone diagram mapping 5 categories -> RCH-1, RCH-2, RCH-3."""
    fig, ax = plt.subplots(figsize=(5.55, 4.45), dpi=300, facecolor=BG_CARD)
    ax.set_facecolor(BG_CARD)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(0.2, 7.55, "Kerangka Fishbone & 5 Whys (Penyebab Prioritas RMIS)",
            fontsize=9.6, fontweight="bold", color=NAVY)
    ax.text(0.2, 7.18, "Seluruh faktor berstatus Hipotesis [PH] — diuji pada Baseline Audit Mgg 1–2",
            fontsize=7.3, style="italic", color=SLATE_MID)

    # Central spine
    ax.annotate("", xy=(7.65, 3.85), xytext=(0.45, 3.85),
                arrowprops=dict(arrowstyle="-|>", lw=2.4, color=NAVY, mutation_scale=16))

    # Fishbone Head (Effect / Opportunity)
    head = FancyBboxPatch((7.68, 2.75), 2.15, 2.20, boxstyle="round,pad=0.08,rounding_size=0.15",
                          facecolor=NAVY, edgecolor=NAVY)
    ax.add_patch(head)
    ax.text(8.75, 4.32, "PELUANG\nPENGUATAN", ha="center", va="center",
            fontsize=8.0, fontweight="bold", color="#5EEAD4")
    ax.text(8.75, 3.42, "Rantai Keputusan\nDETECT →\nDIAGNOSE →\nPRIORITIZE",
            ha="center", va="center", fontsize=7.4, fontweight="bold", color="white")

    # Top ribs (3 categories)
    top_bones = [
        (1.65, 6.45, 2.55, "1. Data & Metrics", "Basis DPD/DPK/Stage 2\n& atribut mikro terpisah", TEAL, "→ RCH-1 / RCH-2"),
        (4.10, 6.45, 5.00, "2. Information Design", "Dominasi saldo statis;\npersona belum terpisah", BLUE, "→ RCH-1 / RCH-2"),
        (6.45, 6.45, 7.20, "3. Analytical Process", "Roll-rate, vintage 6/9,\n& matriks urutan akun", NAVY, "→ RCH-1 / RCH-3"),
    ]
    for bx, by, sx, title, desc, col, tag in top_bones:
        ax.plot([bx, sx], [5.35, 3.85], color=col, lw=1.8)
        card = FancyBboxPatch((bx - 1.08, 5.35), 2.22, 1.38,
                              boxstyle="round,pad=0.05,rounding_size=0.10",
                              facecolor=BG_SOFT, edgecolor=col, linewidth=1.3)
        ax.add_patch(card)
        ax.text(bx + 0.03, 6.47, title, ha="center", va="center", fontsize=7.5, fontweight="bold", color=col)
        ax.text(bx + 0.03, 5.98, desc, ha="center", va="center", fontsize=6.6, color=SLATE_DARK)
        ax.text(bx + 0.03, 5.52, tag, ha="center", va="center", fontsize=6.5, fontweight="bold", color=AMBER)

    # Bottom ribs (2 categories)
    bot_bones = [
        (2.55, 1.15, 3.65, "4. User & Workflow", "Jalur drill-down terputus;\nstatus LAR di luar layar", BLUE, "→ RCH-2 / RCH-3"),
        (5.45, 1.15, 6.45, "5. Governance", "Penerjemahan limit resmi\nke pita rujukan mikro", TEAL, "→ RCH-1 (Simulasi)"),
    ]
    for bx, by, sx, title, desc, col, tag in bot_bones:
        ax.plot([bx, sx], [2.35, 3.85], color=col, lw=1.8)
        card = FancyBboxPatch((bx - 1.25, 0.92), 2.55, 1.42,
                              boxstyle="round,pad=0.05,rounding_size=0.10",
                              facecolor=BG_SOFT, edgecolor=col, linewidth=1.3)
        ax.add_patch(card)
        ax.text(bx + 0.02, 2.08, title, ha="center", va="center", fontsize=7.6, fontweight="bold", color=col)
        ax.text(bx + 0.02, 1.58, desc, ha="center", va="center", fontsize=6.7, color=SLATE_DARK)
        ax.text(bx + 0.02, 1.12, tag, ha="center", va="center", fontsize=6.5, fontweight="bold", color=AMBER)

    ax.text(0.2, 0.30, "Catatan: Penetapan risk limit resmi Komite & sistem write-back berada di luar lingkup inisiatif fungsi RMIS.",
            fontsize=6.5, color=SLATE_MID)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(ASSETS / "slide4_fishbone_spine.png", dpi=300)
    plt.close(fig)
    print("[OK] Generated slide4_fishbone_spine.png")


def make_slide5_mockup() -> None:
    """Conceptual RMIS Dashboard Mockup strictly labeled 'Illustrative Dashboard — Synthetic Data'."""
    fig, ax = plt.subplots(figsize=(6.05, 4.95), dpi=300, facecolor=BG_CARD)
    ax.set_facecolor("#F1F5F9")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis("off")

    # Outer frame
    outer = FancyBboxPatch((0.12, 0.12), 11.76, 9.76,
                           boxstyle="round,pad=0.04,rounding_size=0.16",
                           facecolor="#F8FAFC", edgecolor=NAVY, linewidth=1.6)
    ax.add_patch(outer)

    # Mandatory Synthetic Data Banner
    hdr = FancyBboxPatch((0.12, 8.98), 11.76, 0.90,
                         boxstyle="round,pad=0.02,rounding_size=0.14",
                         facecolor=NAVY, edgecolor=NAVY)
    ax.add_patch(hdr)
    ax.text(0.42, 9.56, "ILLUSTRATIVE DASHBOARD — SYNTHETIC DATA",
            fontsize=8.6, fontweight="bold", color="#FCD34D")
    ax.text(0.42, 9.18, "Conceptual RMIS Prototype (Operational View)  |  Not Actual SANF Dashboard",
            fontsize=6.8, color="#E2E8F0")

    # Persona toggle pill
    pill_exec = FancyBboxPatch((8.55, 9.18), 1.45, 0.48, boxstyle="round,pad=0.02,rounding_size=0.10",
                               facecolor="#1E3A5F", edgecolor="#64748B", linewidth=0.8)
    pill_oper = FancyBboxPatch((10.08, 9.18), 1.58, 0.48, boxstyle="round,pad=0.02,rounding_size=0.10",
                               facecolor=TEAL, edgecolor="#5EEAD4", linewidth=1.0)
    ax.add_patch(pill_exec)
    ax.add_patch(pill_oper)
    ax.text(9.27, 9.42, "Executive View", ha="center", va="center", fontsize=6.2, color="#CBD5E1")
    ax.text(10.87, 9.42, "Operational View", ha="center", va="center", fontsize=6.3, fontweight="bold", color="white")

    # ROW 1: DETECT STRIP (KPI Cards)
    ax.text(0.38, 8.66, "1. DETECT — Early-Warning Indicators & Basis Bridge (Synthetic Sample)",
            fontsize=7.3, fontweight="bold", color=TEAL)
    kpis = [
        ("New Delinquency Flow\n(0 → 1–10 DPD)", "2,85%", "Watch Band (P75: 2,40%)", AMBER),
        ("Roll-Rate 11–30 → 31–60\n(Origin Principal Basis)", "14,20%", "Action Band (P90: 13,5%)", CRIMSON),
        ("MOB-6 Vintage >=11 DPD\n(Tenor >=9m; Excl. Factoring)", "3,10%", "Normal (< P75: 3,80%)", TEAL),
        ("Metric Basis Bridge\n(DPD Gross vs DPK Pokok)", "100% Sync", "Stage 2 Ref: Read-Only", BLUE),
    ]
    for idx, (kt, kv, ks, kc) in enumerate(kpis):
        kx = 0.36 + idx * 2.86
        card = FancyBboxPatch((kx, 7.18), 2.70, 1.32, boxstyle="round,pad=0.03,rounding_size=0.10",
                              facecolor="white", edgecolor=SLATE_LIGHT, linewidth=1.0)
        bar = FancyBboxPatch((kx, 8.38), 2.70, 0.12, boxstyle="round,pad=0.01,rounding_size=0.04",
                             facecolor=kc, edgecolor=kc)
        ax.add_patch(card)
        ax.add_patch(bar)
        ax.text(kx + 0.14, 8.08, kt, fontsize=5.9, color=SLATE_MID, va="center")
        ax.text(kx + 0.14, 7.62, kv, fontsize=9.2, fontweight="bold", color=NAVY, va="center")
        ax.text(kx + 0.14, 7.32, ks, fontsize=5.7, fontweight="bold", color=kc, va="center")

    # ROW 2: LEFT = Roll-Rate Mini Matrix | RIGHT = DIAGNOSE Guided Drill-Down
    left_box = FancyBboxPatch((0.36, 4.18), 5.50, 2.76, boxstyle="round,pad=0.03,rounding_size=0.10",
                              facecolor="white", edgecolor=SLATE_LIGHT, linewidth=1.0)
    right_box = FancyBboxPatch((6.04, 4.18), 5.56, 2.76, boxstyle="round,pad=0.03,rounding_size=0.10",
                               facecolor="white", edgecolor=SLATE_LIGHT, linewidth=1.0)
    ax.add_patch(left_box)
    ax.add_patch(right_box)

    ax.text(0.54, 6.68, "Roll-Rate Transition Matrix (Origin Principal % | Row = 100%)",
            fontsize=6.7, fontweight="bold", color=NAVY)
    cols = ["Ke 0 DPD", "1–10", "11–30", "31–90", "Lunas"]
    rows_rr = [
        ("Dari 0 DPD", ["93,8%", "2,9%", "0,4%", "0,0%", "2,9%"]),
        ("Dari 1–10 DPD", ["51,2%", "28,4%", "18,1%", "0,5%", "1,8%"]),
        ("Dari 11–30 DPD", ["22,0%", "14,5%", "47,8%", "14,2%", "1,5%"]),
    ]
    for ci, cname in enumerate(cols):
        ax.text(2.18 + ci * 0.72, 6.28, cname, ha="center", fontsize=5.8, fontweight="bold", color=SLATE_MID)
    for ri, (rname, rvals) in enumerate(rows_rr):
        ry = 5.82 - ri * 0.56
        ax.text(0.54, ry, rname, va="center", fontsize=5.9, fontweight="bold", color=SLATE_DARK)
        for ci, val in enumerate(rvals):
            cx = 1.84 + ci * 0.72
            bg = "#FEE2E2" if (ri == 2 and ci == 3) else ("#FEF3C7" if (ri == 1 and ci == 2) else "#F8FAFC")
            tc = CRIMSON if (ri == 2 and ci == 3) else (AMBER if (ri == 1 and ci == 2) else SLATE_DARK)
            cell = FancyBboxPatch((cx, ry - 0.20), 0.66, 0.40, boxstyle="round,pad=0.01,rounding_size=0.05",
                                  facecolor=bg, edgecolor="#E2E8F0", linewidth=0.7)
            ax.add_patch(cell)
            ax.text(cx + 0.33, ry, val, ha="center", va="center", fontsize=5.9, fontweight="bold", color=tc)
    ax.text(0.54, 4.34, "*Count-based roll-rate (n kontrak) ditampilkan berdampingan pada tooltip.",
            fontsize=5.5, style="italic", color=SLATE_MID)

    # Right box: 2. DIAGNOSE Guided Drill-Down
    ax.text(6.22, 6.68, "2. DIAGNOSE — Guided Drill-Down (Sumber 11–30 DPD)",
            fontsize=6.5, fontweight="bold", color=BLUE)
    ax.text(6.22, 6.34, "Path: Portofolio > Finance Lease > KSKC & Sektor (Deskriptif)",
            fontsize=5.6, color=TEAL, fontweight="bold")
    segs = [
        ("KSKC Balikpapan | Alat Berat", 42, NAVY),
        ("KSKC Samarinda | Truk Komersial", 28, BLUE),
        ("KSKC Palembang | Alat Berat", 17, TEAL),
        ("KSKC Lainnya (Agregat)", 13, "#94A3B8"),
    ]
    for si, (sname, sval, scol) in enumerate(segs):
        sy = 5.86 - si * 0.42
        ax.text(6.22, sy, sname, va="center", fontsize=5.8, color=SLATE_DARK)
        bar_bg = FancyBboxPatch((8.95, sy - 0.11), 2.10, 0.22, boxstyle="round,pad=0.01,rounding_size=0.04",
                                facecolor="#E2E8F0", edgecolor="none")
        bar_fg = FancyBboxPatch((8.95, sy - 0.11), 2.10 * (sval / 50.0), 0.22,
                                boxstyle="round,pad=0.01,rounding_size=0.04",
                                facecolor=scol, edgecolor="none")
        ax.add_patch(bar_bg)
        ax.add_patch(bar_fg)
        ax.text(11.12, sy, f"{sval}%", va="center", fontsize=5.9, fontweight="bold", color=NAVY)

    # ROW 3: PRIORITIZE (3x3 Matrix + Masked Review Queue)
    bot_box = FancyBboxPatch((0.36, 0.56), 11.24, 3.40, boxstyle="round,pad=0.03,rounding_size=0.10",
                             facecolor="white", edgecolor=SLATE_LIGHT, linewidth=1.0)
    ax.add_patch(bot_box)
    ax.text(0.54, 3.68, "3. PRIORITIZE — Matriks Aturan 3x3 (Sinyal x Eksposur Kuantil, n>=30) & Daftar Tinjauan Manusia",
            fontsize=6.8, fontweight="bold", color=NAVY)

    # Mini 3x3 Matrix on Bottom-Left
    m_rows = [("S3 (31–90)", ["P2", "P1", "P1"]),
              ("S2 (11–30)", ["P3", "P2", "P1"]),
              ("S1 (1–10)",  ["P4", "P3", "P2"])]
    m_cols = ["E1 (<P50)", "E2 (P50-80)", "E3 (>=P80)"]
    for ci, mc in enumerate(m_cols):
        ax.text(1.88 + ci * 0.86, 3.26, mc, ha="center", fontsize=5.5, fontweight="bold", color=SLATE_MID)
    for ri, (mr, mvals) in enumerate(m_rows):
        ry = 2.82 - ri * 0.58
        ax.text(0.54, ry, mr, va="center", fontsize=5.7, fontweight="bold", color=SLATE_DARK)
        for ci, mv in enumerate(mvals):
            mx = 1.48 + ci * 0.86
            mbg = "#FEE2E2" if mv == "P1" else ("#FEF3C7" if mv == "P2" else ("#E0F2FE" if mv == "P3" else "#F1F5F9"))
            mtc = CRIMSON if mv == "P1" else (AMBER if mv == "P2" else (BLUE if mv == "P3" else SLATE_MID))
            mcell = FancyBboxPatch((mx, ry - 0.21), 0.80, 0.42, boxstyle="round,pad=0.01,rounding_size=0.05",
                                   facecolor=mbg, edgecolor="#CBD5E1", linewidth=0.7)
            ax.add_patch(mcell)
            ax.text(mx + 0.40, ry, mv, ha="center", va="center", fontsize=6.2, fontweight="bold", color=mtc)

    # Right side: Masked Human Review Queue Table
    headers_q = ["Prioritas", "Masked ID", "Sinyal DPD", "Eksposur", "Konteks Non-Skor", "Status LAR (Read-Only)"]
    qx = [4.18, 4.86, 5.88, 6.86, 7.92, 9.68]
    for hx, ht in zip(qx, headers_q):
        ax.text(hx, 3.26, ht, fontsize=5.4, fontweight="bold", color=SLATE_MID)

    queue_rows = [
        ("P1", "GRP-SYN-014", "S3 (34 DPD)", "E3 (>=P80)", "Lease | MOB-8 | R96-B", "Tinjauan KSKC"),
        ("P1", "GRP-SYN-029", "S2 (19 DPD)", "E3 (>=P80)", "Lease | MOB-6 | R96-B", "Belum Ditinjau"),
        ("P2", "GRP-SYN-051", "S2 (14 DPD)", "E2 (P50-80)", "Factoring | Inv +14d", "Konfirmasi Payor"),
        ("P3", "GRP-SYN-083", "S1 (6 DPD)",  "E2 (P50-80)", "Modal Usaha | MOB-9", "Pantauan Rutin"),
    ]
    for qi, qrow in enumerate(queue_rows):
        qy = 2.82 - qi * 0.50
        strip = FancyBboxPatch((4.12, qy - 0.19), 7.30, 0.38, boxstyle="round,pad=0.01,rounding_size=0.04",
                               facecolor="#F8FAFC" if qi % 2 == 0 else "white", edgecolor="#E2E8F0", linewidth=0.5)
        ax.add_patch(strip)
        pcol = CRIMSON if qrow[0] == "P1" else (AMBER if qrow[0] == "P2" else BLUE)
        ax.text(qx[0] + 0.08, qy, qrow[0], va="center", fontsize=5.9, fontweight="bold", color=pcol)
        for col_i in range(1, 6):
            ax.text(qx[col_i], qy, qrow[col_i], va="center", fontsize=5.4, color=SLATE_DARK)

    ax.text(0.38, 0.27,
            "Governance Disclaimer: Heuristik bantu urutan tinjauan manusia (bukan kebijakan resmi SANF) | Read-Only | Tanpa Keputusan Kredit Otomatis.",
            fontsize=5.7, fontweight="bold", color=NAVY)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(ASSETS / "slide5_conceptual_mockup.png", dpi=300)
    plt.close(fig)
    print("[OK] Generated slide5_conceptual_mockup.png")


if __name__ == "__main__":
    check_script_word_counts()
    make_slide2_chart()
    make_slide4_fishbone()
    make_slide5_mockup()
