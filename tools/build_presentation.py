#!/usr/bin/env python3
"""
Builds 07_Presentation/Final_Presentation.pptx as a 100% natively editable 16:9 PowerPoint deck:
- Slide 1 (Cover — outside 6 content slides)
- Slides 2-7 (Content Slides 1-6)
- Slide 8 (References — outside 6 content slides)
All text cards, headers, tables, process flows, badges, citations, and speaker notes are native
PowerPoint objects; analytical figures & conceptual synthetic dashboard mockup are embedded cleanly.
"""

import pathlib
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "07_Presentation" / "assets"
OUT_PPTX = ROOT / "07_Presentation" / "Final_Presentation.pptx"

FONT = "Segoe UI"

# Corporate Financial Light Palette
C_BG = RGBColor(0xF8, 0xFA, 0xFC)       # #F8FAFC light background
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)    # #FFFFFF card fill
C_TINT_BLUE = RGBColor(0xEF, 0xF6, 0xFF)
C_TINT_TEAL = RGBColor(0xF0, 0xFD, 0xFA)
C_TINT_AMBER = RGBColor(0xFF, 0xFB, 0xEB)
C_TINT_SLATE = RGBColor(0xF1, 0xF5, 0xF9)

C_NAVY = RGBColor(0x0F, 0x29, 0x4A)     # #0F294A primary corporate navy
C_BLUE = RGBColor(0x1D, 0x5B, 0x9B)     # #1D5B9B secondary blue
C_TEAL = RGBColor(0x0D, 0x8A, 0x8A)     # #0D8A8A analytical teal
C_AMBER = RGBColor(0xB4, 0x53, 0x09)    # #B45309 controlled watch amber
C_CRIMSON = RGBColor(0xB9, 0x1C, 0x1C)  # #B91C1C controlled action accent
C_TEXT = RGBColor(0x1E, 0x29, 0x3B)     # #1E293B dark slate text
C_MUTED = RGBColor(0x47, 0x55, 0x69)    # #475569 secondary text
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)   # #CBD5E1 subtle border


def set_slide_bg(slide, color=C_BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color=C_WHITE, line_color=C_BORDER, line_pt=0.85, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    if rounded:
        try:
            shp.adjustments[0] = 0.03
        except Exception:
            pass
    if fill_color is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    if line_color is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line_color
        shp.line.width = Pt(line_pt)
    return shp


def add_textbox(slide, x, y, w, h, margin=(0.05, 0.05, 0.03, 0.03), anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(margin[0])
    tf.margin_right = Inches(margin[1])
    tf.margin_top = Inches(margin[2])
    tf.margin_bottom = Inches(margin[3])
    return tf


def add_para(tf, text, size=10.0, bold=False, italic=False, color=C_TEXT,
             align=PP_ALIGN.LEFT, space_after=3.0, space_before=0.0, first=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    run = p.add_run()
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return p


def add_mixed_para(tf, segments, align=PP_ALIGN.LEFT, space_after=3.0, space_before=0.0, first=False):
    """segments: list of (text, size, bold, color[, italic])"""
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    for seg in segments:
        txt, sz, bld, col = seg[0], seg[1], seg[2], seg[3]
        ital = seg[4] if len(seg) > 4 else False
        r = p.add_run()
        r.text = txt
        r.font.name = FONT
        r.font.size = Pt(sz)
        r.font.bold = bld
        r.font.italic = ital
        r.font.color.rgb = col
    return p


def add_header_and_footer(slide, kicker, action_title, footer_citations, badge_label):
    set_slide_bg(slide, C_BG)
    # Top accent bar
    add_rect(slide, 0.0, 0.0, 9.5, 0.07, fill_color=C_NAVY, line_color=None, rounded=False)
    add_rect(slide, 9.5, 0.0, 3.833, 0.07, fill_color=C_TEAL, line_color=None, rounded=False)

    # Kicker
    tf_k = add_textbox(slide, 0.45, 0.12, 10.6, 0.24, margin=(0, 0, 0, 0))
    add_para(tf_k, kicker, size=8.8, bold=True, color=C_TEAL, space_after=0, first=True)

    # Top-right company tag
    tf_tag = add_textbox(slide, 10.75, 0.12, 2.13, 0.24, margin=(0, 0, 0, 0))
    add_para(tf_tag, "SANF  |  RMIS CASE STUDY", size=8.3, bold=True, color=C_MUTED,
             align=PP_ALIGN.RIGHT, space_after=0, first=True)

    # Action title
    tf_t = add_textbox(slide, 0.45, 0.35, 12.43, 0.64, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_t, action_title, size=15.6, bold=True, color=C_NAVY, space_after=0, first=True)

    # Divider line
    add_rect(slide, 0.45, 1.03, 12.43, 0.02, fill_color=C_BORDER, line_color=None, rounded=False)

    # Bottom footer divider & citations
    add_rect(slide, 0.45, 7.03, 12.43, 0.015, fill_color=C_BORDER, line_color=None, rounded=False)
    tf_f = add_textbox(slide, 0.45, 7.06, 11.20, 0.36, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_f, footer_citations, size=7.5, italic=False, color=C_MUTED, space_after=0, first=True)

    # Page badge
    pill = add_rect(slide, 11.73, 7.09, 1.15, 0.28, fill_color=C_NAVY, line_color=None, rounded=True)
    tf_p = add_textbox(slide, 11.73, 7.09, 1.15, 0.28, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_p, badge_label, size=8.0, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, space_after=0, first=True)


def add_card_with_header(slide, x, y, w, h, title, header_color=C_NAVY, fill_color=C_WHITE):
    add_rect(slide, x, y, w, h, fill_color=fill_color, line_color=C_BORDER, line_pt=0.9, rounded=True)
    add_rect(slide, x, y, w, 0.34, fill_color=header_color, line_color=header_color, line_pt=0.5, rounded=False)
    tf_h = add_textbox(slide, x + 0.10, y + 0.02, w - 0.20, 0.30, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_h, title, size=10.2, bold=True, color=C_WHITE, space_after=0, first=True)
    return add_textbox(slide, x + 0.11, y + 0.39, w - 0.22, h - 0.45, margin=(0.02, 0.02, 0.02, 0.02))


def style_table_cell(cell, text, size=8.5, bold=False, color=C_TEXT, bg_color=None, align=PP_ALIGN.LEFT):
    if bg_color is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.06)
    cell.margin_right = Inches(0.06)
    cell.margin_top = Inches(0.03)
    cell.margin_bottom = Inches(0.03)
    tf = cell.text_frame
    tf.word_wrap = True
    add_para(tf, text, size=size, bold=bold, color=color, align=align, space_after=0, first=True)


def build_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C_BG)

    # Left architectural bars
    add_rect(slide, 0.0, 0.0, 0.48, 7.5, fill_color=C_NAVY, line_color=None, rounded=False)
    add_rect(slide, 0.48, 0.0, 0.10, 7.5, fill_color=C_TEAL, line_color=None, rounded=False)
    # Subtle top-right decorative bar
    add_rect(slide, 9.2, 0.0, 4.133, 0.10, fill_color=C_BLUE, line_color=None, rounded=False)

    # Company & case study pill
    add_rect(slide, 1.05, 0.78, 6.65, 0.38, fill_color=C_NAVY, line_color=None, rounded=True)
    tf_pill = add_textbox(slide, 1.05, 0.78, 6.65, 0.38, margin=(0.14, 0.14, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_pill, "CASE STUDY PRESENTATION  |  PT SURYA ARTHA NUSANTARA FINANCE (SANF)",
             size=9.2, bold=True, color=C_WHITE, space_after=0, first=True)

    # Exact mandatory title with executive breathing room
    tf_title = add_textbox(slide, 1.05, 1.48, 11.45, 1.85, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_title,
             "Enhancing Risk Monitoring and Operational Decision-Making\nThrough Action-Oriented RMIS Dashboards at SANF",
             size=25.5, bold=True, color=C_NAVY, space_after=6, first=True)

    # Topic & solution framework strip
    add_rect(slide, 1.05, 3.56, 11.45, 0.96, fill_color=C_TINT_BLUE, line_color=C_BLUE, line_pt=1.0, rounded=True)
    add_rect(slide, 1.05, 3.56, 0.10, 0.96, fill_color=C_TEAL, line_color=None, rounded=False)
    tf_sub = add_textbox(slide, 1.28, 3.62, 11.05, 0.84, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_mixed_para(tf_sub, [
        ("Case Study Topic:  ", 11.0, True, C_NAVY),
        ("Improving Dashboards for Operational Decision-Making", 11.0, True, C_BLUE),
    ], space_after=4, first=True)
    add_mixed_para(tf_sub, [
        ("Proposed Solution:  ", 10.5, True, C_NAVY),
        ("Integrated Risk Monitoring & Action Prioritization Dashboard  ", 10.5, False, C_TEXT),
        ("(DETECT  →  DIAGNOSE  →  PRIORITIZE)", 10.5, True, C_TEAL),
    ], space_after=0)

    # Clean 3-pill visual preview of the solution flow (no candidate bio table here)
    pillars = [
        ("1. DETECT  (MVS)", "Early-Warning & Roll-Rate Monitoring", C_TEAL),
        ("2. DIAGNOSE", "Guided Drill-Down & Role-Aligned Views", C_BLUE),
        ("3. PRIORITIZE", "3×3 Human-Review Action Matrix", C_NAVY),
    ]
    for idx, (pt, pd, pcol) in enumerate(pillars):
        px = 1.05 + idx * 3.88
        add_rect(slide, px, 4.82, 3.68, 0.86, fill_color=C_WHITE, line_color=C_BORDER, line_pt=0.9, rounded=True)
        add_rect(slide, px, 4.82, 0.09, 0.86, fill_color=pcol, line_color=None, rounded=False)
        tf_p = add_textbox(slide, px + 0.18, 4.86, 3.40, 0.78, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_p, pt, size=10.0, bold=True, color=pcol, space_after=1.5, first=True)
        add_para(tf_p, pd, size=8.6, color=C_MUTED, space_after=0)

    # Minimalist Presenter & Company Footer Strip (only Name & SANF — full intro on Slide 1)
    add_rect(slide, 1.05, 6.02, 11.45, 0.68, fill_color=C_WHITE, line_color=C_BORDER, line_pt=0.9, rounded=True)
    tf_meta = add_textbox(slide, 1.25, 6.06, 11.05, 0.60, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_mixed_para(tf_meta, [
        ("Presenter:  ", 10.2, True, C_MUTED),
        ("Muhammad Ad'hiya Hartono", 10.8, True, C_NAVY),
        ("     |     ", 10.2, False, C_BORDER),
        ("Function:  ", 10.2, True, C_MUTED),
        ("Risk Management Information System (RMIS)", 10.2, True, C_BLUE),
        ("     |     ", 10.2, False, C_BORDER),
        ("PT Surya Artha Nusantara Finance", 10.2, True, C_TEAL),
    ], space_after=0, first=True)

    tf_bot = add_textbox(slide, 1.05, 6.96, 11.45, 0.30, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_bot, "Desember 2026  |  Disusun berbasis dokumen publik resmi SANF, regulasi & statistik OJK, BPS, dan literatur sistem informasi.",
             size=8.0, color=C_MUTED, space_after=0, first=True)


def build_slide1_intro(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 1 OF 6  |  INTRODUCTION & BUSINESS CONTEXT",
        "Karakteristik Pembiayaan Produktif B2B SANF Menuntut Dashboard RMIS yang Menjembatani Pengawasan Eksekutif & Operasional",
        "Sumber: [S-01] AR-SR SANF 2025 (Publ. Feb 2026, Data FY2025); [S-02] LK Auditan SANF 2025 (Publ. 20 Feb 2026, Data FY2024–2025); [S-03] Profil & Struktur Organisasi SANF (Data Sep 2026); [S-05] JD Resmi RMIS Analyst SANF (2026); [S-16] POJK 42/2024.",
        "Isi 1 / 6"
    )

    # Top KPI summary strip (4 compact cards)
    kpis = [
        ("100% Produktif", "Investasi & modal kerja pada pokok OJK Rp7,81T [VF, S-02]", C_NAVY),
        ("Rp8,82 Triliun", "Piutang pembiayaan bruto FY2025 (+7,71% YoY) [VF, S-01]", C_BLUE),
        ("231 Karyawan", "Kantor Pusat & 17 KSKC di 12 kota (struktur B2B ramping) [VF, S-01]", C_TEAL),
        ("Risk DW + Tableau", "Ekosistem analitik RMIS untuk Executive & Operational [VF, S-01, S-05]", C_NAVY),
    ]
    for i, (big, sub, col) in enumerate(kpis):
        kx = 0.45 + i * 3.14
        add_rect(slide, kx, 1.15, 2.99, 0.72, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
        add_rect(slide, kx, 1.15, 0.09, 0.72, fill_color=col, line_color=None, rounded=False)
        tf = add_textbox(slide, kx + 0.15, 1.18, 2.78, 0.66, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf, big, size=11.5, bold=True, color=col, space_after=1, first=True)
        add_para(tf, sub, size=7.8, color=C_MUTED, space_after=0)

    # 3 Main Columns
    c1 = add_card_with_header(slide, 0.45, 2.00, 3.98, 4.90,
                              "1. Perkenalan, Simulasi Peran, & Statistika", header_color=C_TEAL)
    add_mixed_para(c1, [("Muhammad Ad'hiya Hartono", 10.3, True, C_NAVY)], space_after=1.5, first=True)
    add_para(c1, "S1 Statistika — Universitas Brawijaya", size=9.1, bold=True, color=C_TEAL, space_after=4)
    add_mixed_para(c1, [("• Pilihan 1 (Studi Kasus): ", 8.8, True, C_NAVY),
                        ("Risk Management Information System Intern", 8.8, True, C_BLUE)], space_after=2)
    add_mixed_para(c1, [("• Pilihan 2: ", 8.8, True, C_NAVY),
                        ("Data Analyst Intern", 8.8, False, C_TEXT)], space_after=3)
    add_mixed_para(c1, [("• Perspektif Studi Kasus: ", 8.8, True, C_TEAL),
                        ("Simulasi peran fungsi RMIS SANF dalam menganalisis isu & mengusulkan solusi operasional.", 8.6, False, C_TEXT)], space_after=5)
    add_para(c1, "Nilai Tambah Statistika bagi Fungsi RMIS:", size=9.1, bold=True, color=C_NAVY, space_after=2.5)
    pts1 = [
        ("Peluang Transisi & Kohort: ", "Mengukur laju pergeseran tunggakan dini (roll-rate) dan ketahanan angsuran (vintage) secara konsisten."),
        ("Kalibrasi Non-Parametrik: ", "Menentukan ambang peringatan berbasis persentil pada eksposur B2B yang menceng kanan (heavy-tailed)."),
        ("Validasi Kualitas Data: ", "Menjaga akurasi rekonsiliasi metrik lintas basis akuntansi dan regulasi OJK."),
    ]
    for k, v in pts1:
        add_mixed_para(c1, [("• " + k, 8.6, True, C_NAVY), (v, 8.5, False, C_TEXT)], space_after=3)

    c2 = add_card_with_header(slide, 4.67, 2.00, 3.98, 4.90,
                              "2. Model Bisnis & Portofolio Produktif SANF [VF]", header_color=C_NAVY)
    pts2 = [
        ("Fokus B2B High-Ticket: ", "Anak usaha Astra Financial (60%) & Marubeni Group (40%) yang membiayai alat berat, truk komersial, dan rantai pasok korporasi [S-01]."),
        ("Komposisi Skema (Bruto FY25): ", "Finance Lease 82,40% (Rp7.266.388 juta; tenor 36–60 bln), Consumer 13,93% (Rp1.227.996 juta), Factoring 3,09% (Rp272.063 juta; tumbuh +70,07% YoY; tenor 1–6 bln), Modal Usaha 0,59% (Rp52.084 juta) [S-01, S-02]."),
        ("Karakteristik Risiko Operasional: ", "Nilai eksposur per debitur besar dengan jumlah kontrak relatif terkonsentrasi; keterlambatan beberapa akun korporasi dapat langsung menggeser profil risiko cabang/KSKC."),
        ("Kontrol Kredit Spesifik SANF: ", "Penerapan grading awal Rule 96, pemantauan ketat angsuran ke-6 & ke-9, serta evaluasi rutin Loan at Risk (LAR) [S-01]."),
    ]
    for idx, (k, v) in enumerate(pts2):
        add_mixed_para(c2, [("• " + k, 8.9, True, C_NAVY), (v, 8.7, False, C_TEXT)],
                       space_after=5, first=(idx == 0))

    c3 = add_card_with_header(slide, 8.90, 2.00, 3.98, 4.90,
                              "3. Peran RMIS & Mandat Dua Level [VF/IE]", header_color=C_BLUE)
    pts3 = [
        ("Posisi & Infrastruktur RMIS [VF]: ", "Berada pada Operation Risk & Information System Management (Risk Management Division); mengelola Risk Management Data Warehouse dengan Tableau, SQL, Python/R, & Excel [S-01, S-03, S-05]."),
        ("Mandat Regulasi SIMR [IE]: ", "POJK 42/2024 Pasal 15, 17, & 20 mewajibkan SIMR yang akurat, tepat waktu, memantau kepatuhan risk limit, dan mendeteksi penyimpangan secara dini [S-16]."),
    ]
    for idx, (k, v) in enumerate(pts3):
        add_mixed_para(c3, [("• " + k, 8.9, True, C_NAVY), (v, 8.7, False, C_TEXT)],
                       space_after=5, first=(idx == 0))

    # Sub-cards inside Card 3 for Executive vs Operational
    add_rect(slide, 9.04, 4.48, 3.70, 1.06, fill_color=C_TINT_BLUE, line_color=C_BLUE, line_pt=0.8, rounded=True)
    tf_e = add_textbox(slide, 9.12, 4.52, 3.54, 0.98, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_e, "Executive Level Monitoring [S-05]", size=8.9, bold=True, color=C_NAVY, space_after=1.5, first=True)
    add_para(tf_e, "Direksi & Komite Risiko: posisi eksposur terhadap risk limit, tren kualitas portofolio, & konsentrasi sektor.", size=8.2, color=C_TEXT, space_after=0)

    add_rect(slide, 9.04, 5.64, 3.70, 1.12, fill_color=C_TINT_TEAL, line_color=C_TEAL, line_pt=0.8, rounded=True)
    tf_o = add_textbox(slide, 9.12, 5.68, 3.54, 1.04, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_o, "Operational Level Decision Support [S-05]", size=8.9, bold=True, color=C_TEAL, space_after=1.5, first=True)
    add_para(tf_o, "Analis Risiko & 17 KSKC: deteksi pergeseran tunggakan dini, penelusuran pemicu, & urutan tinjauan akun.", size=8.2, color=C_TEXT, space_after=0)


def build_slide2_background(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 2 OF 6  |  BACKGROUND & PROBLEM IDENTIFICATION",
        "Dinamika Risiko Kredit SANF Bergerak pada Lapisan Pra-NPF di Tengah Momentum Pengembangan Management Dashboard 2026",
        "Sumber: [S-01] AR-SR SANF 2025 (Publ. Feb 2026, Data FY2025 & Rencana TI 2026); [S-02] LK Auditan SANF 2025 (Publ. 20 Feb 2026, Data 31 Des 2024–2025); [S-05] JD RMIS SANF (2026); [S-09, S-11] OJK (Publ. 2026, Data Des 2025–Okt 2026); [S-12, S-13] BPS (Publ. Feb & Nov 2026, Data FY25–9M26).",
        "Isi 2 / 6"
    )

    # Left Column: 4 Key Evidence Cards
    cards = [
        ("1. Konsentrasi Sektor Portofolio B2B [VF] + Konteks Makro [IE]", C_NAVY, [
            ("59% Pertambangan ", 9.1, True, C_NAVY),
            ("(45% batu bara, 14% non-batu bara) & ", 8.6, False, C_TEXT),
            ("23% Transportasi-Logistik ", 9.1, True, C_NAVY),
            ("dari piutang bruto Rp8,82T (Data FY2025 [S-01]). ", 8.6, False, C_TEXT),
            ("Konteks eksternal non-kausal [IE]: PDB Tambang nasional -0,66% (FY25) & -0,94% c-to-c (9M26) [S-12, S-13].", 8.3, True, C_MUTED),
        ]),
        ("2. Kenaikan Serentak Lapisan Tunggakan Dini / Pra-NPF [VF]", C_TEAL, [
            ("Saldo pokok ", 8.6, False, C_TEXT),
            ("DPK (11–90 DPD + kualitatif OJK) naik +77,82% YoY ", 9.0, True, C_TEAL),
            ("(Rp87,26M → Rp155,17M; 1,99% pokok), seiring kenaikan piutang bruto ", 8.6, False, C_TEXT),
            ("1–30 DPD +44,93% YoY ", 9.0, True, C_NAVY),
            ("(Rp260,47M → Rp377,49M; Finance Lease +80,73% YoY) (Data FY24–25 [S-02]). Ref. akuntansi terpisah: Stage 2 PSAK 109 bruto Rp241,37M.", 8.4, False, C_TEXT),
        ]),
        ("3. Kontras Indikator Lagging NPF: SANF vs Industri [VF vs IE]", C_BLUE, [
            ("NPF Gross SANF tetap sangat rendah 0,56% ", 9.0, True, C_BLUE),
            ("per Des 2025 (vs 0,33% Des 2024 [S-02]), jauh di bawah ", 8.6, False, C_TEXT),
            ("NPF Gross industri 2,94% ", 8.9, True, C_AMBER),
            ("per Okt 2026 (2,51% Des 2025 [S-09, S-11]) → ruang keputusan paling bernilai berada pada pencegahan dini pra-NPF.", 8.5, False, C_TEXT),
        ]),
        ("4. Kapabilitas Eksisting & Inisiatif TI #6 Tahun 2026 [VF]", C_NAVY, [
            ("SANF telah memiliki Risk DW, Tableau, kontrol Rule 96, pantauan angsuran ke-6/9 & LAR, serta menjalankan ", 8.5, False, C_TEXT),
            ("Inisiatif TI #6 Tahun 2026: ", 8.9, True, C_NAVY),
            ("melanjutkan pengembangan management dashboard & monitoring tools untuk keputusan manajemen secara langsung [S-01 hlm. 154, 263–266; S-05].", 8.5, False, C_TEXT),
        ]),
    ]
    for idx, (hdr, col, segs) in enumerate(cards):
        cy = 1.14 + idx * 1.46
        add_rect(slide, 0.45, cy, 6.12, 1.35, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
        add_rect(slide, 0.45, cy, 6.12, 0.28, fill_color=col, line_color=col, rounded=False)
        tf_h = add_textbox(slide, 0.55, cy + 0.01, 5.92, 0.26, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_h, hdr, size=8.9, bold=True, color=C_WHITE, space_after=0, first=True)
        tf_b = add_textbox(slide, 0.55, cy + 0.31, 5.92, 0.99, margin=(0.01, 0.01, 0.01, 0.01), anchor=MSO_ANCHOR.MIDDLE)
        add_mixed_para(tf_b, segs, space_after=0, first=True)

    # Right Upper: Embedded Analytical Chart
    add_rect(slide, 6.74, 1.14, 6.14, 3.68, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
    slide.shapes.add_picture(str(ASSETS / "slide2_early_risk_chart.png"),
                             Inches(6.80), Inches(1.19), width=Inches(6.02))

    # Right Lower: Epistemic Separation Native Table (4 clean categories)
    tbl_shape = slide.shapes.add_table(5, 2, Inches(6.74), Inches(4.92), Inches(6.14), Inches(1.98))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.82)
    tbl.columns[1].width = Inches(4.32)

    style_table_cell(tbl.cell(0, 0), "Kategori Bukti", size=8.3, bold=True, color=C_WHITE, bg_color=C_NAVY)
    style_table_cell(tbl.cell(0, 1), "Posisi & Batas Interpretasi dalam Studi Kasus", size=8.3, bold=True, color=C_WHITE, bg_color=C_NAVY)

    ep_rows = [
        ("Fakta Perusahaan [VF]", "Kenaikan 1–30 DPD & DPK FY25, adanya Risk DW + Tableau, dan agenda resmi Inisiatif TI #6 2026 [S-01, S-02, S-05].", C_TINT_TEAL, C_TEAL),
        ("Bukti Industri [IE]", "NPF industri 2,94% & kontraksi PDB tambang dipakai sbg konteks eksternal, BUKAN klaim penyebab kenaikan DPK SANF.", C_TINT_BLUE, C_BLUE),
        ("Peluang Peningkatan", "Memperkuat alur sinyal dini → penelusuran penyebab → urutan tinjauan operasional selaras Inisiatif TI #6 2026.", C_WHITE, C_NAVY),
        ("Hipotesis Internal [PH]", "Konfigurasi rinci workbook berjalan perlu diaudit internal → TIDAK mengasumsikan dashboard saat ini tidak efektif.", C_TINT_AMBER, C_AMBER),
    ]
    for r_idx, (c0, c1_txt, bg, col0) in enumerate(ep_rows, start=1):
        style_table_cell(tbl.cell(r_idx, 0), c0, size=8.0, bold=True, color=col0, bg_color=bg)
        style_table_cell(tbl.cell(r_idx, 1), c1_txt, size=7.9, bold=False, color=C_TEXT, bg_color=bg)


def build_slide3_problem(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 3 OF 6  |  PROBLEM FORMULATION & URGENCY",
        "Merumuskan Peluang Penguatan Rantai Deteksi Dini, Penelusuran Penyebab, dan Prioritisasi Tinjauan Berbasis Peran",
        "Sumber: [S-01] AR-SR SANF 2025; [S-02] LK Auditan SANF 2025; [S-05] JD RMIS SANF; [S-16] POJK 42/2024 (Ps. 15, 17, 20); [S-18] POJK 35/2018 jo. POJK 46/2024; [S-27] Few (2006) & Shneiderman (1996); [S-28] Pauwels et al. (2009); [S-29] Yigitbasioglu & Velcu (2012).",
        "Isi 3 / 6"
    )

    # Top Visual Flow: Business Context -> Improvement Opportunity -> Operational Decision Challenge
    flow_steps = [
        ("1. BUSINESS CONTEXT [VF / IE]",
         "Portofolio B2B high-ticket Rp8,82T di KP & 17 KSKC; kenaikan lapisan pra-NPF (1–30 DPD +44,93%, DPK +77,82%) saat NPF Gross 0,56%; agenda Inisiatif TI #6 2026.",
         C_NAVY, C_TINT_BLUE),
        ("2. IMPROVEMENT OPPORTUNITY [PH]",
         "Peluang mengintegrasikan leading risk indicators & pita ambang, guided drill-down, serta prioritisasi tinjauan akun berbasis peran pada dashboard RMIS Tableau.",
         C_TEAL, C_TINT_TEAL),
        ("3. OPERATIONAL DECISION CHALLENGE",
         "Tanpa keterhubungan sinyal-ke-tindakan [S-28, S-29], berisiko muncul jeda isolasi akun sebelum melewati 10 / 31 DPD & ketergantungan olah ulang spreadsheet.",
         C_BLUE, C_TINT_BLUE),
    ]
    for i, (ft, fd, hc, bg) in enumerate(flow_steps):
        fx = 0.45 + i * 4.22
        add_rect(slide, fx, 1.15, 3.98, 1.18, fill_color=bg, line_color=hc, line_pt=1.1, rounded=True)
        add_rect(slide, fx, 1.15, 3.98, 0.29, fill_color=hc, line_color=hc, rounded=False)
        tf_fh = add_textbox(slide, fx + 0.10, 1.16, 3.78, 0.27, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_fh, ft, size=8.7, bold=True, color=C_WHITE, space_after=0, first=True)
        tf_fb = add_textbox(slide, fx + 0.10, 1.46, 3.78, 0.84, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_fb, fd, size=8.1, color=C_TEXT, space_after=0, first=True)
        if i < 2:
            arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(fx + 4.01), Inches(1.62), Inches(0.18), Inches(0.26))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_TEAL
            arr.line.fill.background()

    # Middle Row: Problem Statement & Research Question
    tf_ps = add_card_with_header(slide, 0.45, 2.46, 6.10, 2.02,
                                 "Problem Statement (Pendekatan Improvement Opportunity)", header_color=C_NAVY)
    add_mixed_para(tf_ps, [
        ("Di tengah pergerakan eksposur pra-NPF pada portofolio pembiayaan produktif SANF [S-02] dan pelaksanaan Inisiatif TI #6 Tahun 2026 [S-01], terdapat ", 8.8, False, C_TEXT),
        ("peluang peningkatan yang perlu divalidasi secara internal ", 8.8, True, C_TEAL),
        ("pada dashboard RMIS Tableau untuk menghubungkan secara utuh: (1) indikator peringatan dini & pita ambang risiko, (2) jalur penelusuran penyebab terpandu (guided drill-down), serta (3) mekanisme prioritisasi tinjauan akun dan visibilitas tindak lanjut yang disesuaikan dengan kebutuhan peran pengguna eksekutif dan operasional.", 8.8, False, C_TEXT),
    ], space_after=0, first=True)

    tf_rq = add_card_with_header(slide, 6.78, 2.46, 6.10, 2.02,
                                 "Research Question", header_color=C_BLUE)
    add_para(tf_rq,
             "\"Bagaimana merancang penguatan kapabilitas dashboard RMIS berbasis Tableau di SANF—melalui integrasi leading credit-risk indicators, guided drill-down, prioritisasi tinjauan akun, dan penyajian berbasis peran—agar mendukung kecepatan serta konsistensi keputusan operasional risiko kredit portofolio pembiayaan produktif dalam ruang lingkup fungsi RMIS SANF?\"",
             size=9.0, bold=True, italic=True, color=C_NAVY, space_after=4, first=True)
    add_para(tf_rq,
             "Catatan Seleksi: Terpilih melalui weighted scoring 6 kandidat (K4 Early-Warning 4,45 & K5 Decision Support 4,30 + prinsip peran K3); masalah alternatif/cadangan di hulu adalah Standardisasi Metrik & Cek Kualitas Data (K1: 3,95).",
             size=7.9, color=C_MUTED, space_after=0)

    # Bottom Row: Urgency/Consequences vs Scope Boundaries
    tf_ur = add_card_with_header(slide, 0.45, 4.60, 6.10, 2.30,
                                 "Urgensi Bisnis, Regulasi, & Potensi Konsekuensi", header_color=C_TEAL)
    ur_pts = [
        ("Jendela Pencegahan Pra-DPK & Pra-31 DPD [VF]: ", "Tunggakan 1–10 hari masih kategori Lancar OJK sebelum masuk DPK (11–90 hari) [S-18]; intervensi dini menjaga kualitas aset korporasi bertiket besar."),
        ("Mandat Hukum SIMR [IE]: ", "POJK 42/2024 mewajibkan laporan risiko akurat & tepat waktu (Ps. 15, 17) serta pengendalian internal yang mendeteksi penyimpangan tepat waktu (Ps. 20) [S-16]."),
        ("Konsekuensi Bila Tidak Terintegrasi [IE]: ", "Sinyal berhenti sebagai laporan pasif, waktu analisis habis untuk ekspor/filter manual di Excel, dan urutan tinjauan akun kurang konsisten antar-unit [S-27..S-29]."),
    ]
    for idx, (k, v) in enumerate(ur_pts):
        add_mixed_para(tf_ur, [("• " + k, 8.5, True, C_NAVY), (v, 8.4, False, C_TEXT)],
                       space_after=3.5, first=(idx == 0))

    tf_sc = add_card_with_header(slide, 6.78, 4.60, 6.10, 2.30,
                                 "Batasan Ruang Lingkup Inisiatif Fungsi RMIS (3–6 Bulan)", header_color=C_NAVY)
    sc_pts = [
        ("In-Scope (Fokus Fungsi RMIS): ", "Risiko kredit pembiayaan produktif (4 skema); akses read-only ke Risk Management Data Warehouse & sandbox Tableau; pemisahan definisi DPD, DPK, NPF, & referensi Stage 2 PSAK 109."),
        ("Out-of-Scope (Pemisahan Fungsi): ", "Tidak memodifikasi core system TI, tidak membangun sistem ticketing write-back terpisah, tidak menetapkan risk limit resmi komite, dan tidak membuat automated credit decision."),
        ("Validasi Lebih Dulu: ", "Diawali baseline audit internal atas workbook berjalan agar penguatan terintegrasi tanpa menduplikasi fitur yang sudah ada."),
    ]
    for idx, (k, v) in enumerate(sc_pts):
        add_mixed_para(tf_sc, [("• " + k, 8.5, True, C_TEAL if idx == 0 else C_NAVY), (v, 8.4, False, C_TEXT)],
                       space_after=3.5, first=(idx == 0))


def build_slide4_rca(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 4 OF 6  |  ROOT CAUSE ANALYSIS",
        "Analisis Fishbone & 5 Whys Menurunkan Tiga Hipotesis Akar Penyebab pada Alur DETECT → DIAGNOSE → PRIORITIZE",
        "Sumber: [S-01] AR-SR SANF 2025 (hlm. 152–154, 234, 263–266); [S-02] LK Auditan SANF 2025; [S-05] JD RMIS SANF; [S-16] POJK 42/2024; [S-17] POJK 4/2021; [S-26] Pipino et al. (2002); [S-27] Shneiderman (1996); [S-29] Yigitbasioglu & Velcu (2012); [S-30] Khatri & Brown (2010).",
        "Isi 4 / 6"
    )

    # Left: Concise Fishbone visual inside clean card
    add_rect(slide, 0.45, 1.15, 5.55, 4.70, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
    slide.shapes.add_picture(str(ASSETS / "slide4_fishbone_spine.png"),
                             Inches(0.50), Inches(1.22), width=Inches(5.45))

    # Right: 3 Prioritized Root Cause Hypotheses Cards
    rchs = [
        ("RCH-1 — Early-Warning Indicator Specification  [DETECT | Hipotesis PH]", C_TEAL,
         "Spesifikasi tampilan rutin berpotensi masih menitikberatkan saldo posisi akhir periode (static/lagging), sehingga laju migrasi roll-rate DPD dini, kurva vintage angsuran ke-6/ke-9, penjembatan multi-basis (DPD kotor, DPK/NPF pokok OJK, referensi Stage 2 PSAK 109), serta pita ambang mikro Watch/Action belum terstandar."),
        ("RCH-2 — Analytical Data Model & Guided Drill-Down  [DIAGNOSE | Hipotesis PH]", C_BLUE,
         "Model data analitik Tableau berpotensi masih disusun mengikuti struktur laporan agregat, sehingga atribut pendorong risiko (skema, sektor, KSKC, kohort, kelas Rule 96, grup/payor, kategori unit) belum terhubung dalam jalur guided drill-down yang memisahkan tampilan Eksekutif dari meja kerja Operasional."),
        ("RCH-3 — Account Prioritization & Follow-Up Visibility  [PRIORITIZE | Hipotesis PH]", C_NAVY,
         "Dashboard berpotensi belum menanamkan logika pengurutan akun berisiko multi-dimensi (kombinasi sinyal pergeseran DPD dini & materialitas eksposur pokok grup) beserta pembacaan read-only status tindak lanjut watchlist/LAR, sehingga penyusunan daftar prioritas masih dilakukan terpisah."),
    ]
    for idx, (rt, rcol, rdesc) in enumerate(rchs):
        ry = 1.15 + idx * 1.60
        tf_r = add_card_with_header(slide, 6.16, ry, 6.72, 1.50, rt, header_color=rcol)
        add_para(tf_r, rdesc, size=8.5, color=C_TEXT, space_after=0, first=True)

    # Bottom Validation Plan Banner
    add_rect(slide, 0.45, 5.96, 12.43, 0.94, fill_color=C_TINT_AMBER, line_color=C_AMBER, line_pt=1.0, rounded=True)
    add_rect(slide, 0.45, 5.96, 0.12, 0.94, fill_color=C_AMBER, line_color=None, rounded=False)
    tf_v = add_textbox(slide, 0.66, 6.00, 12.12, 0.86, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_mixed_para(tf_v, [
        ("STATUS HIPOTESIS & RENCANA VALIDASI INTERNAL FUNGSI RMIS (FASE AWAL MINGGU 1–2): ", 8.8, True, C_AMBER),
        ("Ketiga RCH di atas belum diklaim terbukti terjadi di SANF. Validasi dilakukan pada awal inisiatif oleh fungsi RMIS melalui: ", 8.5, False, C_TEXT),
        ("(1) Review workbook Tableau berjalan, (2) Pemeriksaan ketersediaan atribut & definisi metrik di Risk Management Data Warehouse, serta (3) Penyelarasan pemilik proses/pimpinan RMIS & uji tugas pengguna ", 8.5, True, C_NAVY),
        ("dengan protokol least-privilege read-only & penyamaran identitas nasabah [S-17].", 8.5, False, C_TEXT),
    ], space_after=0, first=True)


def build_slide5_solution(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 5 OF 6  |  PROPOSED SOLUTION & ALTERNATIVES  (CORE SOLUTION)",
        "Integrated Risk Monitoring & Action Prioritization Dashboard: Pendekatan Modular DETECT → DIAGNOSE → PRIORITIZE",
        "Sumber: [S-01] AR-SR SANF 2025; [S-02] LK Auditan SANF 2025 (Cat. 2c, 5–8, 32a); [S-05] JD RMIS SANF; [S-16] POJK 42/2024; [S-18] POJK 35/2018 Ps. 92; [S-27] Few (2006) & Shneiderman (1996); [S-29] Yigitbasioglu & Velcu (2012).",
        "Isi 5 / 6"
    )

    # Left Upper: 3 Stacked Module Cards (DETECT -> DIAGNOSE -> PRIORITIZE)
    mods = [
        ("1. DETECT — Minimum Viable Solution (MVS Mandiri)", C_TEAL, [
            ("• Roll-Rate & Early-Warning: ", "Transisi antar-bucket DPD berpenyebut saldo asal E_k(t) seragam (versi saldo & kontrak), arus 0→1–10 DPD, & jembatan DPD/DPK/NPF (+ ref. Stage 2)."),
            ("• Conditional Vintage & Watch/Action: ", "Kurva MOB-6/9 (kontrak & pokok awal E_k,0) khusus skema tenor >=9 bln (Factoring 1–6 bln dikecualikan); pita persentil historis Watch/Action."),
        ]),
        ("2. DIAGNOSE — Tahap Lanjutan 1 (Pasca-Decision Gate 1)", C_BLUE, [
            ("• Guided Drill-Down & Segmentasi: ", "Portofolio → Skema/Sektor/KSKC → Kohort & Kelas Rule 96 → Grup/Kontrak Tersamarkan + dekomposisi sumber perubahan risiko (deskriptif)."),
            ("• Dua Persona Tampilan: ", "Executive View (ringkas, kepatuhan limit) vs Operational View (meja kerja terfilter RLS wilayah)."),
        ]),
        ("3. PRIORITIZE — Tahap Lanjutan 2 (Pasca-Decision Gate 2)", C_NAVY, [
            ("• Matriks Aturan 3×3 (Sinyal × Eksposur): ", "Sinyal S1(1–10), S2(11–30), S3(31–90 DPD) × Kuantil Eksposur Grup E1–E3 (sampel n>=30; fallback pita nominal) → prioritas P1–P4 tinjauan manusia."),
            ("• Follow-Up Visibility: ", "Integrasi read-only status pantauan LAR/watchlist bila tersedia di Data Warehouse (tanpa ML/bobot arbitrer)."),
        ]),
    ]
    for idx, (mt, mcol, mpts) in enumerate(mods):
        my = 1.13 + idx * 1.15
        add_rect(slide, 0.45, my, 6.20, 1.08, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
        add_rect(slide, 0.45, my, 6.20, 0.26, fill_color=mcol, line_color=mcol, rounded=False)
        tf_mh = add_textbox(slide, 0.54, my + 0.01, 6.02, 0.24, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_mh, mt, size=8.6, bold=True, color=C_WHITE, space_after=0, first=True)
        tf_mb = add_textbox(slide, 0.54, my + 0.28, 6.02, 0.77, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
        for p_i, (pk, pv) in enumerate(mpts):
            add_mixed_para(tf_mb, [(pk, 7.9, True, C_NAVY), (pv, 7.8, False, C_TEXT)],
                           space_after=1.5, first=(p_i == 0))

    # Left Middle: Alternatives Weighted Scoring Table
    tbl_s = slide.shapes.add_table(4, 4, Inches(0.45), Inches(4.60), Inches(6.20), Inches(1.36))
    tbl = tbl_s.table
    tbl.columns[0].width = Inches(2.05)
    tbl.columns[1].width = Inches(0.72)
    tbl.columns[2].width = Inches(1.05)
    tbl.columns[3].width = Inches(2.38)

    hdrs = ["Alternatif Solusi", "Skor", "Cakupan RCH", "Evaluasi & Alasan Pemilihan"]
    for ci, htxt in enumerate(hdrs):
        style_table_cell(tbl.cell(0, ci), htxt, size=7.8, bold=True, color=C_WHITE, bg_color=C_NAVY,
                         align=PP_ALIGN.CENTER if ci in (1, 2) else PP_ALIGN.LEFT)

    alt_rows = [
        ("Alt A: Early-Warning", "3,95", "RCH-1 saja", "Teknis paling ringan, namun berhenti sbg sinyal pasif.", C_WHITE, False),
        ("Alt B: Guided Diagnosis", "3,30", "RCH-2 saja", "Terendah di semua skenario; reaktif tanpa pemicu dini.", C_WHITE, False),
        ("Alt C: Integrated (Terpilih)", "4,00", "RCH-1, 2, & 3", "Menutup rantai penuh; A-First Gating mengamankan MVS A.", C_TINT_TEAL, True),
    ]
    for ri, (a0, a1, a2, a3, bg, bld) in enumerate(alt_rows, start=1):
        col_txt = C_TEAL if bld else C_TEXT
        style_table_cell(tbl.cell(ri, 0), a0, size=7.7, bold=bld, color=col_txt, bg_color=bg)
        style_table_cell(tbl.cell(ri, 1), a1, size=7.8, bold=True, color=col_txt, bg_color=bg, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(ri, 2), a2, size=7.6, bold=bld, color=col_txt, bg_color=bg, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(ri, 3), a3, size=7.6, bold=bld, color=C_TEXT, bg_color=bg)

    # Left Bottom: 5 Mandatory Governance Guardrails Box
    add_rect(slide, 0.45, 6.04, 6.20, 0.88, fill_color=C_TINT_BLUE, line_color=C_NAVY, line_pt=0.9, rounded=True)
    tf_g = add_textbox(slide, 0.54, 6.07, 6.02, 0.82, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_g, "PAGAR TATA KELOLA & KEWENANGAN KEPUTUSAN WAJIB:", size=7.9, bold=True, color=C_NAVY, space_after=1.5, first=True)
    add_para(tf_g, "1) DETECT = MVS mandiri  |  2) DIAGNOSE & PRIORITIZE = tahap lanjutan bergerbang data & pemilik proses  |  3) Matriks 3×3 BUKAN kebijakan resmi SANF  |  4) Tanpa automated credit decision (read-only)  |  5) Keputusan kredit & tindak lanjut tetap di tangan pejabat berwenang SANF.",
             size=7.5, bold=False, color=C_TEXT, space_after=0)

    # Right Side: Conceptual Dashboard Mockup (Synthetic Data)
    add_rect(slide, 6.78, 1.13, 6.10, 5.79, fill_color=C_WHITE, line_color=C_NAVY, line_pt=1.0, rounded=True)
    slide.shapes.add_picture(str(ASSETS / "slide5_conceptual_mockup.png"),
                             Inches(6.84), Inches(1.18), width=Inches(5.98))
    tf_mc = add_textbox(slide, 6.84, 6.22, 5.98, 0.65, margin=(0.04, 0.04, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_mixed_para(tf_mc, [
        ("Catatan Mockup Konseptual: ", 7.7, True, C_NAVY),
        ("Seluruh angka & ID di atas berlabel ", 7.6, False, C_TEXT),
        ("\"Illustrative Dashboard — Synthetic Data\" ", 7.7, True, C_AMBER),
        ("untuk mendemonstrasikan alur DETECT → DIAGNOSE → PRIORITIZE di Tableau; bukan tampilan aktual dan bukan data nasabah SANF.", 7.6, False, C_TEXT),
    ], space_after=0, first=True)


def build_slide6_implementation(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "SLIDE 6 OF 6  |  IMPLEMENTATION, KPI & RISK MITIGATION",
        "Roadmap Bergerbang 3–6 Bulan, Empat KPI Analitik Konsisten, dan Mitigasi Risiko Menjamin Kelayakan Implementasi RMIS",
        "Sumber: [S-01] AR-SR SANF 2025 (ISO 27001, DLP, Risk DW); [S-16] POJK 42/2024 (Ps. 15–17, 20–21, 26); [S-17] POJK 4/2021 & SEOJK 22/2021; [S-26] Pipino et al. (2002); [S-29] Yigitbasioglu & Velcu (2012); [S-30] Khatri & Brown (2010).",
        "Isi 6 / 6"
    )

    # Quadrant A (Top-Left): Implementation Roadmap
    tf_qa = add_card_with_header(slide, 0.45, 1.14, 6.10, 2.74,
                                 "A. Implementation Roadmap Fungsi RMIS (3–6 Bulan | Read-Only Sandbox)", header_color=C_NAVY)
    add_mixed_para(tf_qa, [
        ("• Jalur 3 Bulan (12 Mgg — Fokus MVS Mandiri): ", 8.4, True, C_TEAL),
        ("Mgg 1–2 Baseline Audit → Mgg 3–4 SQL Data Prep & ID Masking → ", 8.2, False, C_TEXT),
        ("Mgg 5–8 DETECT Development [MVS] ", 8.3, True, C_NAVY),
        ("→ Mgg 9–10 Backtest & Walkthrough → Mgg 11–12 Handover.", 8.2, False, C_TEXT),
    ], space_after=4, first=True)
    add_mixed_para(tf_qa, [
        ("• Jalur 6 Bulan (24 Mgg — Cakupan Penuh Bergerbang): ", 8.4, True, C_BLUE),
        ("Setelah MVS DETECT (Mgg 8) → ", 8.2, False, C_TEXT),
        ("[Decision Gate 1: kesiapan atribut & izin pemilik proses] ", 8.2, True, C_AMBER),
        ("→ Mgg 9–13 DIAGNOSE → ", 8.2, False, C_TEXT),
        ("[Decision Gate 2: validasi sinyal & aturan matriks] ", 8.2, True, C_AMBER),
        ("→ Mgg 14–17 PRIORITIZE → Mgg 18–21 Evaluasi → Mgg 22–24 Handover & Governance.", 8.2, False, C_TEXT),
    ], space_after=4)
    add_mixed_para(tf_qa, [
        ("• Skenario Fallback: ", 8.3, True, C_NAVY),
        ("Jika akses kontrak/histori terbatas, beralih ke migrasi agregat segmen, proksi usia kalender (MOB), pembanding lintas-KSKC, & PoC data sintetis tanpa menyentuh core system.", 8.1, False, C_MUTED),
    ], space_after=0)

    # Quadrant B (Top-Right): 4 Key Analytical KPIs (+ Developmental KPIs)
    add_rect(slide, 6.75, 1.14, 6.13, 2.74, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
    add_rect(slide, 6.75, 1.14, 6.13, 0.34, fill_color=C_TEAL, line_color=C_TEAL, rounded=False)
    tf_bh = add_textbox(slide, 6.85, 1.16, 5.93, 0.30, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_bh, "B. Kerangka KPI Utama (Formula Konsisten | Nol Baseline Rekayasa)", size=10.0, bold=True, color=C_WHITE, space_after=0, first=True)

    ktbl_s = slide.shapes.add_table(5, 3, Inches(6.85), Inches(1.54), Inches(5.93), Inches(1.88))
    ktbl = ktbl_s.table
    ktbl.columns[0].width = Inches(1.68)
    ktbl.columns[1].width = Inches(2.22)
    ktbl.columns[2].width = Inches(2.03)
    for ci, h in enumerate(["KPI Utama (DETECT)", "Formula Matematis Konsisten", "Basis & Cara Ukur"]):
        style_table_cell(ktbl.cell(0, ci), h, size=7.6, bold=True, color=C_WHITE, bg_color=C_NAVY)

    kpi_rows = [
        ("1. Alert Precision", "TP / (TP + FP) × 100%", "Ketepatan sinyal via backtest / shadow run"),
        ("2. Exposure-Weighted Recall", "Σ(w·TP) / [Σ(w·TP)+Σ(w·FN)] × 100%", "Bobot pokok awal episode (+ Count Recall)"),
        ("3. Median Lead Time", "Median(t_event,op − t_alert), e ∈ TP", "Ke DPD >= 31 hr (terpisah dr Stage 2)"),
        ("4. Roll-Rate Consistency", "% sel RRE <= 0,01% & baris 100%±0,01%", "Target 100% rekonsiliasi DW (& aturan 0)"),
    ]
    for ri, (k0, k1, k2) in enumerate(kpi_rows, start=1):
        bg = C_TINT_SLATE if ri % 2 == 1 else C_WHITE
        style_table_cell(ktbl.cell(ri, 0), k0, size=7.5, bold=True, color=C_NAVY, bg_color=bg)
        style_table_cell(ktbl.cell(ri, 1), k1, size=7.4, bold=True, color=C_TEAL, bg_color=bg)
        style_table_cell(ktbl.cell(ri, 2), k2, size=7.3, bold=False, color=C_TEXT, bg_color=bg)

    tf_bnote = add_textbox(slide, 6.85, 3.45, 5.93, 0.40, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_mixed_para(tf_bnote, [
        ("KPI Lanjutan (Tahap 4–6): ", 7.5, True, C_NAVY),
        ("Task Completion Rate/Time, Drill-Down Success, User Satisfaction (SUS), Time to Identify P1, Prioritization Consistency (Exact, Adjacent, P1 Agreement, Weighted Kappa), & Follow-Up Visibility.", 7.4, False, C_MUTED),
    ], space_after=0, first=True)

    # Quadrant C (Bottom-Left): Top 5 Risks & Mitigations
    add_rect(slide, 0.45, 4.00, 6.10, 2.90, fill_color=C_WHITE, line_color=C_BORDER, rounded=True)
    add_rect(slide, 0.45, 4.00, 6.10, 0.34, fill_color=C_BLUE, line_color=C_BLUE, rounded=False)
    tf_ch = add_textbox(slide, 0.55, 4.02, 5.90, 0.30, margin=(0, 0, 0, 0), anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_ch, "C. Risiko Utama & Mitigasi (Estimasi Proyek Studi Kasus)", size=10.0, bold=True, color=C_WHITE, space_after=0, first=True)

    rtbl_s = slide.shapes.add_table(6, 2, Inches(0.55), Inches(4.40), Inches(5.90), Inches(2.42))
    rtbl = rtbl_s.table
    rtbl.columns[0].width = Inches(1.58)
    rtbl.columns[1].width = Inches(4.32)
    style_table_cell(rtbl.cell(0, 0), "Area Risiko", size=7.6, bold=True, color=C_WHITE, bg_color=C_NAVY)
    style_table_cell(rtbl.cell(0, 1), "Strategi Mitigasi Operasional & Teknis", size=7.6, bold=True, color=C_WHITE, bg_color=C_NAVY)

    r_rows = [
        ("Data Quality", "SQL completeness profiling, pemisahan basis DPD/DPK/NPF/Stage 2, & gerbang KPI-A5."),
        ("False Pos. / Neg.", "Dua pita Watch/Action, evaluasi Precision–Weighted Recall, sel min., & sandingan LAR resmi."),
        ("Threshold Miscalib.", "Tunda persentil jika histori <12 bln, sampel kuantil n>=30, & label 'Bukan Limit Resmi'."),
        ("Data Privacy", "Read-only least-privilege, masked_id, RLS KSKC, ISO 27001/DLP, & 100% sintetis eksternal."),
        ("User Adoption", "Pelibatan user sejak Mgg 1–2, pemisahan Exec vs Oper View, & kontrol lingkup Decision Gates."),
    ]
    for ri, (r0, r1) in enumerate(r_rows, start=1):
        bg = C_TINT_SLATE if ri % 2 == 1 else C_WHITE
        style_table_cell(rtbl.cell(ri, 0), r0, size=7.5, bold=True, color=C_BLUE, bg_color=bg)
        style_table_cell(rtbl.cell(ri, 1), r1, size=7.4, bold=False, color=C_TEXT, bg_color=bg)

    # Quadrant D (Bottom-Right): Expected Functional Impact
    tf_qd = add_card_with_header(slide, 6.75, 4.00, 6.13, 2.90,
                                 "D. Expected Impact bagi Fungsi RMIS & Keputusan Operasional", header_color=C_NAVY)
    impacts = [
        ("Informasi Risiko Lebih Terstruktur: ", "Jembatan eksplisit antara DPD piutang kotor, DPK/NPF pokok OJK, dan referensi Stage 2 mencegah salah tafsir angka."),
        ("Perubahan Dini Lebih Mudah Dikenali: ", "Laju roll-rate dan kohort angsuran ke-6/9 menyoroti pergeseran risiko sebelum melewati ambang 10 atau 31 DPD."),
        ("Penelusuran Informasi Lebih Sistematis: ", "Alur guided drill-down mengurangi kebutuhan olah ulang tabel mentah secara berulang di luar dashboard."),
        ("Prioritas Pemantauan Lebih Transparan: ", "Setiap akun pada kelas P1–P4 memiliki alasan dua kolom (sinyal & eksposur) yang mudah diaudit manusia."),
        ("Mendukung Keputusan Operasional: ", "Menyediakan tampilan yang selaras peran bagi pengawasan eksekutif maupun tinjauan mingguan analis & KSKC."),
    ]
    for idx, (ik, iv) in enumerate(impacts):
        add_mixed_para(tf_qd, [("✓ " + ik, 8.1, True, C_TEAL), (iv, 8.0, False, C_TEXT)],
                       space_after=3.0, first=(idx == 0))
    add_para(tf_qd, "*Catatan: Seluruh dampak dinyatakan sebagai potensi fungsional untuk diuji terhadap baseline, bukan klaim hasil yang telah terjadi.",
             size=7.3, italic=True, color=C_MUTED, space_before=2, space_after=0)


def build_references(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_and_footer(
        slide,
        "REFERENCES  |  VERIFIED BIBLIOGRAPHY (OUTSIDE 6 CONTENT SLIDES)",
        "Daftar Pustaka Terverifikasi — Pemisahan Tahun Publikasi vs. Periode Data beserta URL / DOI",
        "Catatan: Seluruh sumber disarikan langsung dari bibliography.md & Research_Log.md yang telah diverifikasi pada Checkpoint 1–5 tanpa penambahan sumber tak terverifikasi.",
        "References"
    )

    col_left = add_card_with_header(slide, 0.45, 1.13, 6.10, 5.78,
                                    "Dokumen Resmi SANF, Regulasi OJK, & Statistik OJK–BPS", header_color=C_NAVY)
    refs_left = [
        ("[S-01] ", "PT Surya Artha Nusantara Finance. (Publ. Feb 2026 | Data: FY2024–FY2025 & Rencana TI 2026). Laporan Tahunan & Keberlanjutan 2025. https://www.sanf.co.id/wp-content/uploads/2026/02/AR-SR-SANF-2025.pdf"),
        ("[S-02] ", "PT Surya Artha Nusantara Finance. (Publ. 20 Feb 2026 | Data: FY2024–FY2025). Laporan Keuangan Auditan 31 Des 2025 & 2024. https://www.sanf.co.id/wp-content/uploads/2025/06/SANF-Laporan-Keuangan-2025.pdf"),
        ("[S-03] ", "PT Surya Artha Nusantara Finance. (Publ. 2026 | Data: Struktur Organisasi Sep 2026). Tentang SANF. https://sanf.co.id/tentang-sanf/"),
        ("[S-05] ", "PT Surya Artha Nusantara Finance. (Publ. 2026 | Data: JD Aktif 2026). Risk Mgt Information System Analyst (Job ID 274448). https://www.kalibrr.id/id-ID/c/surya-artha-nusantara-finance/jobs/274448/risk-mgt-information-system-analyst"),
        ("[S-09] ", "Otoritas Jasa Keuangan. (Publ. 8 Des 2026 | Data: Industri s.d. Okt 2026). Siaran Pers RDKB Nov 2026 (SP 247/DKPU/OJK/XII/2026). https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/RDKB-November-2026.aspx"),
        ("[S-11] ", "Otoritas Jasa Keuangan. (Publ. 2026 | Data: Des 2025). Statistik Lembaga Pembiayaan Periode Des 2025. https://ojk.go.id/id/kanal/iknb/data-dan-statistik/lembaga-pembiayaan/Pages/Statistik-Lembaga-Pembiayaan-Periode-Desember-2025.aspx"),
        ("[S-12] ", "Badan Pusat Statistik. (Publ. 5 Feb 2026 | Data: TW IV-2025 & FY2025). BRS No. 18/02/Th. XXIX. https://www.bps.go.id/id/pressrelease/2026/02/05/2506/"),
        ("[S-13] ", "Badan Pusat Statistik. (Publ. 5 Nov 2026 | Data: TW III-2026 & 9M2026). BRS No. 111/11/Th. XXIX. https://www.bps.go.id/id/pressrelease/2026/11/05/2542/"),
    ]
    for idx, (rk, rv) in enumerate(refs_left):
        add_mixed_para(col_left, [(rk, 8.2, True, C_TEAL), (rv, 8.0, False, C_TEXT)],
                       space_after=5.0, first=(idx == 0))

    col_right = add_card_with_header(slide, 6.78, 1.13, 6.10, 5.78,
                                     "Regulasi Manajemen Risiko/TI OJK & Literatur Akademik", header_color=C_BLUE)
    refs_right = [
        ("[S-16] ", "Otoritas Jasa Keuangan. (Publ. 2024 | Berlaku Aktif). POJK Nomor 42 Tahun 2024 tentang Penerapan Manajemen Risiko bagi Lembaga Pembiayaan. JDIH OJK. https://jdih.ojk.go.id/"),
        ("[S-17] ", "Otoritas Jasa Keuangan. (Publ. 2021 | Berlaku Aktif). POJK Nomor 4/POJK.05/2021 & SEOJK Nomor 22/SEOJK.05/2021 tentang Penerapan Manajemen Risiko TI LJKNB. https://jdih.ojk.go.id/"),
        ("[S-18] ", "Otoritas Jasa Keuangan. (Publ. 2018 jo. 2022 & 2024). POJK Nomor 35/POJK.05/2018 jo. POJK 46 Tahun 2024 tentang Penyelenggaraan Usaha Perusahaan Pembiayaan. https://jdih.ojk.go.id/"),
        ("[S-26] ", "Pipino, L. L., Lee, Y. W., & Wang, R. Y. (2002). Data quality assessment. Communications of the ACM, 45(4), 211–218. https://doi.org/10.1145/505248.506010"),
        ("[S-27] ", "Few, S. (2006). Information dashboard design. O'Reilly Media; & Shneiderman, B. (1996). The eyes have it. Proc. IEEE Symp. Visual Languages, 336–343. https://doi.org/10.1109/VL.1996.545307"),
        ("[S-28] ", "Pauwels, K., et al. (2009). Dashboards as a service: Why, what, how, and what research is needed? Journal of Service Research, 12(2), 175–189. https://doi.org/10.1177/1094670509344213"),
        ("[S-29] ", "Yigitbasioglu, O. M., & Velcu, O. (2012). A review of dashboards in performance management: Implications for design and research. Int. J. Accounting Information Systems, 13(1), 41–59. https://doi.org/10.1016/j.accinf.2011.08.002"),
        ("[S-30] ", "Khatri, V., & Brown, C. V. (2010). Designing data governance. Communications of the ACM, 53(1), 148–152. https://doi.org/10.1145/1629175.1629210"),
    ]
    for idx, (rk, rv) in enumerate(refs_right):
        add_mixed_para(col_right, [(rk, 8.2, True, C_BLUE), (rv, 8.0, False, C_TEXT)],
                       space_after=5.2, first=(idx == 0))


def attach_speaker_notes(prs):
    script_path = ROOT / "07_Presentation" / "Speaker_Script.md"
    if not script_path.exists():
        return
    import re
    txt = script_path.read_text(encoding="utf-8")
    blocks = re.split(r"^###\s+\d+\.\s+", txt, flags=re.M)[1:]
    for idx, slide in enumerate(prs.slides):
        if idx < len(blocks):
            clean_note = blocks[idx].split("\n---\n")[0].strip()
            notes_tf = slide.notes_slide.notes_text_frame
            notes_tf.text = clean_note


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.500)

    build_cover(prs)
    build_slide1_intro(prs)
    build_slide2_background(prs)
    build_slide3_problem(prs)
    build_slide4_rca(prs)
    build_slide5_solution(prs)
    build_slide6_implementation(prs)
    build_references(prs)
    attach_speaker_notes(prs)

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"[OK] Saved editable PowerPoint ({len(prs.slides)} slides): {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
