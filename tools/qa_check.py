#!/usr/bin/env python3
"""
Automated Quality & Data Integrity Checker for SANF Case Study Project.
Validates:
1. Required deliverable files and non-empty structure per phase:
   - --phase 2: Checkpoint 1 (Research & Brainstorming)
   - --phase 3: Checkpoint 2 (Problem Selection)
   - --phase 4: Checkpoint 3 (Root Cause Analysis & Internal Validation Plan)
2. Source ID ([S-xx]) cross-references against Research_Log.md and bibliography.md.
3. Claim ID ([C-xx]) cross-references against claim_register.md and VF/IE/PH labels.
4. Risky unhedged internal-claim phrasing lint ("SANF belum memiliki...", "pasti meningkatkan...", etc.).
5. Phase-specific guardrails (no premature final solutions, Tableau mockups, or slides).
"""

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

PHASE2_REQUIRED_FILES = [
    "01_Company_Research/Company_Profile.md",
    "01_Company_Research/Industry_Overview.md",
    "01_Company_Research/Regulatory_Context.md",
    "02_Problem_Brainstorming/Problem_Candidates.md",
    "03_Data_and_References/Research_Log.md",
    "03_Data_and_References/claim_register.md",
    "03_Data_and_References/evidence_table.md",
    "03_Data_and_References/bibliography.md",
    "README.md",
    "decision_log.md",
]

PHASE3_ADDITIONAL_FILES = [
    "04_Problem_Selection/Source_Validation.md",
    "04_Problem_Selection/Problem_Scoring.md",
    "04_Problem_Selection/Problem_Selection.md",
]

PHASE4_ADDITIONAL_FILES = [
    "04_Root_Cause_Analysis/Baseline_Assessment.md",
    "04_Root_Cause_Analysis/Fishbone_Analysis.md",
    "04_Root_Cause_Analysis/Five_Whys.md",
    "04_Root_Cause_Analysis/Root_Cause_Prioritization.md",
    "04_Root_Cause_Analysis/Internal_Validation_Plan.md",
    "04_Root_Cause_Analysis/Fishbone_Diagram.drawio",
    "04_Root_Cause_Analysis/Fishbone_Diagram.svg",
    "04_Root_Cause_Analysis/Fishbone_Diagram.mmd",
]

PHASE5_ADDITIONAL_FILES = [
    "05_Solution_Development/Solution_Alternatives.md",
    "05_Solution_Development/Solution_Selection.md",
    "05_Solution_Development/Proposed_Solution_Architecture.md",
    "05_Solution_Development/Statistical_Methodology.md",
    "05_Solution_Development/Risk_and_Mitigation_Overview.md",
    "05_Solution_Development/Solution_Architecture.drawio",
    "05_Solution_Development/Solution_Architecture.mmd",
]

PHASE6_ADDITIONAL_FILES = [
    "06_Implementation_and_Evaluation/Implementation_Roadmap.md",
    "06_Implementation_and_Evaluation/KPI_Framework.md",
    "06_Implementation_and_Evaluation/Risk_Register.md",
    "06_Implementation_and_Evaluation/Feasibility_Assessment.md",
    "06_Implementation_and_Evaluation/Dashboard_Governance.md",
    "06_Implementation_and_Evaluation/Checkpoint5_Summary.md",
]

PHASE7_ADDITIONAL_FILES = [
    "07_Presentation/Presentation_Content.md",
    "07_Presentation/Final_Presentation.pptx",
    "07_Presentation/Speaker_Script.md",
    "07_Presentation/References.md",
    "07_Presentation/Presentation_Design_Notes.md",
    "07_Presentation/Presentation_QA.md",
    "07_Presentation/CHECKPOINT6_PROGRESS.md",
]

FORBIDDEN_IN_PHASE6 = [
    "07_Presentation/slide_content.md",
    "07_Presentation/speaker_script.md",
    "07_Presentation/visual_brief.md",
    "07_Presentation/SANF_Case_Study.pptx",
]

FORBIDDEN_IN_PHASE5 = [
    "06_Risk_and_Implementation/implementation_roadmap.md",
    "06_Risk_and_Implementation/risk_register.md",
    "06_Risk_and_Implementation/success_metrics.md",
    "07_Presentation/slide_content.md",
    "07_Presentation/speaker_script.md",
    "07_Presentation/visual_brief.md",
    "07_Presentation/SANF_Case_Study.pptx",
]

FORBIDDEN_IN_PHASE2 = [
    "02_Problem_Brainstorming/problem_scoring.md",
    "04_Problem_Selection/Problem_Scoring.md",
    "04_Root_Cause_Analysis/Baseline_Assessment.md",
    "07_Presentation/slide_content.md",
    "07_Presentation/SANF_Case_Study.pptx",
]

FORBIDDEN_IN_PHASE3 = [
    "04_Root_Cause_Analysis/Fishbone_Analysis.md",
    "05_Solution_Development/proposed_solution.md",
    "05_Solution_Development/alternatives_comparison.md",
    "07_Presentation/slide_content.md",
    "07_Presentation/speaker_script.md",
    "07_Presentation/visual_brief.md",
    "07_Presentation/SANF_Case_Study.pptx",
]

FORBIDDEN_IN_PHASE4 = [
    "05_Solution_Development/proposed_solution.md",
    "05_Solution_Development/alternatives_comparison.md",
    "06_Risk_and_Implementation/implementation_roadmap.md",
    "06_Risk_and_Implementation/risk_register.md",
    "06_Risk_and_Implementation/success_metrics.md",
    "07_Presentation/slide_content.md",
    "07_Presentation/speaker_script.md",
    "07_Presentation/visual_brief.md",
    "07_Presentation/SANF_Case_Study.pptx",
]

RISKY_PATTERNS = [
    (r"\bSANF\s+belum\s+memiliki\b", "Unverified negative internal claim ('SANF belum memiliki')"),
    (r"\bSANF\s+tidak\s+memiliki\b", "Unverified negative internal claim ('SANF tidak memiliki')"),
    (r"\bdashboard\s+SANF\s+(lambat|buruk|bermasalah|tidak\s+akurat|masih\s+manual)\b", "Unverified claim about SANF dashboard state"),
    (r"\bdata\s+internal\s+SANF\s+(tidak\s+lengkap|bermasalah|buruk|terlambat)\b", "Unverified claim about SANF internal data"),
    (r"\bpasti\s+meningkatkan\b", "Overconfident impact guarantee ('pasti meningkatkan')"),
    (r"\bterbukti\s+terjadi\s+di\s+SANF\b", "Unverified assertion ('terbukti terjadi di SANF')"),
    (r"\bkontraksi\s+pertambangan\s+menyebabkan\s+kenaikan\s+DPK\s+SANF\b", "Unverified causal macro-to-SANF claim"),
    (r"\bakar\s+penyebab\s+telah\s+terbukti\b", "Unverified assertion that root cause is already proven"),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="SANF Case Study QA & Integrity Audit")
    parser.add_argument("--phase", type=int, default=7, help="Current project phase (2=CP1 .. 6=CP5, 7=CP6)")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    print(f"=== SANF CASE STUDY QA CHECK (Phase {args.phase}) ===")
    print(f"Workspace Root: {ROOT}\n")

    required_files = list(PHASE2_REQUIRED_FILES)
    if args.phase >= 3:
        required_files.extend(PHASE3_ADDITIONAL_FILES)
    if args.phase >= 4:
        required_files.extend(PHASE4_ADDITIONAL_FILES)
    if args.phase >= 5:
        required_files.extend(PHASE5_ADDITIONAL_FILES)
    if args.phase >= 6:
        required_files.extend(PHASE6_ADDITIONAL_FILES)
    if args.phase >= 7:
        required_files.extend(PHASE7_ADDITIONAL_FILES)

    # 1. Check required files
    for rel in required_files:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"MISSING REQUIRED FILE: {rel}")
        elif p.stat().st_size < 200:
            errors.append(f"FILE TOO SHORT (<200 bytes): {rel} ({p.stat().st_size} bytes)")
        else:
            print(f"[OK] File present: {rel} ({p.stat().st_size:,} bytes)")

    if args.phase <= 2:
        forbidden = FORBIDDEN_IN_PHASE2
    elif args.phase == 3:
        forbidden = FORBIDDEN_IN_PHASE3
    elif args.phase == 4:
        forbidden = FORBIDDEN_IN_PHASE4
    elif args.phase == 5:
        forbidden = FORBIDDEN_IN_PHASE5
    elif args.phase == 6:
        forbidden = FORBIDDEN_IN_PHASE6
    else:
        forbidden = []

    for rel in forbidden:
        if (ROOT / rel).exists():
            errors.append(f"PHASE BOUNDARY VIOLATION: {rel} must NOT exist in Phase {args.phase}")

    if errors:
        print("\nStopping early due to missing/forbidden files:")
        for e in errors:
            print(f"  [ERROR] {e}")
        return 1

    # 2. Parse Research_Log.md, bibliography.md, and claim_register.md
    research_log_txt = (ROOT / "03_Data_and_References/Research_Log.md").read_text(encoding="utf-8")
    bib_txt = (ROOT / "03_Data_and_References/bibliography.md").read_text(encoding="utf-8")
    claims_txt = (ROOT / "03_Data_and_References/claim_register.md").read_text(encoding="utf-8")

    log_sources = set(re.findall(r"(?:^|\|\s*|###\s*)\[?(S-\d{2,3})\]?", research_log_txt, flags=re.M))
    bib_sources = set(re.findall(r"(?:^|\|\s*|-\s*\*\*\[?)(S-\d{2,3})\]?", bib_txt, flags=re.M))
    defined_claims = set(re.findall(r"\|\s*\[?(C-\d{2,3})\]?\s*\|", claims_txt))

    print(f"\n[INFO] Defined sources in Research_Log.md: {len(log_sources)}")
    print(f"[INFO] Defined sources in bibliography.md: {len(bib_sources)}")
    print(f"[INFO] Defined claims in claim_register.md: {len(defined_claims)}")

    if len(log_sources) < 15:
        errors.append(f"Expected >= 15 verified sources in Research_Log.md, found {len(log_sources)}")

    missing_in_bib = sorted(log_sources - bib_sources)
    if missing_in_bib:
        errors.append(f"Sources in Research_Log.md missing from bibliography.md: {missing_in_bib}")

    missing_in_log = sorted(bib_sources - log_sources)
    if missing_in_log:
        errors.append(f"Sources in bibliography.md missing from Research_Log.md: {missing_in_log}")

    for cid in sorted(defined_claims):
        row_match = re.search(rf"^\|\s*\[?{cid}\]?\s*\|.*$", claims_txt, flags=re.M)
        if row_match:
            row = row_match.group(0)
            if not re.search(r"\b(VF|IE|PH)\b", row):
                errors.append(f"Claim {cid} in claim_register.md lacks VF/IE/PH classification label")

    # 3. Scan all markdown deliverables for citation traceability and risky phrasing
    md_files = [ROOT / rel for rel in required_files if rel.endswith(".md")]
    used_sources: set[str] = set()
    used_claims: set[str] = set()

    for md_path in md_files:
        txt = md_path.read_text(encoding="utf-8")
        rel = md_path.relative_to(ROOT).as_posix()

        cited_s = set(re.findall(r"\b(S-\d{2,3})\b", txt))
        cited_c = set(re.findall(r"\b(C-\d{2,3})\b", txt))
        if rel not in ("03_Data_and_References/Research_Log.md", "03_Data_and_References/bibliography.md"):
            used_sources |= cited_s
        if rel != "03_Data_and_References/claim_register.md":
            used_claims |= cited_c

        unknown_s = sorted(cited_s - log_sources)
        if unknown_s:
            errors.append(f"{rel} cites undefined Source IDs: {unknown_s}")

        unknown_c = sorted(cited_c - defined_claims)
        if unknown_c:
            errors.append(f"{rel} cites undefined Claim IDs: {unknown_c}")

        if rel not in ("README.md", "decision_log.md"):
            for line_no, line in enumerate(txt.splitlines(), start=1):
                for pat, desc in RISKY_PATTERNS:
                    if re.search(pat, line, flags=re.I):
                        warnings.append(f"{rel}:L{line_no} -> {desc}: {line.strip()[:120]}")

    unused_sources = sorted(log_sources - used_sources)
    if unused_sources:
        warnings.append(f"Sources defined in Research_Log.md but not cited outside log/bib: {unused_sources}")

    # 4. Validate Problem_Candidates.md
    pc_txt = (ROOT / "02_Problem_Brainstorming/Problem_Candidates.md").read_text(encoding="utf-8")
    candidates = re.findall(r"^##\s+Kandidat\s+(\d+)\b", pc_txt, flags=re.M)
    if not (5 <= len(candidates) <= 7):
        errors.append(f"Problem_Candidates.md must have 5-7 candidates (## Kandidat N ...), found {len(candidates)}")
    else:
        print(f"[OK] Problem_Candidates.md contains {len(candidates)} distinct problem candidates.")

    for label in ("Verified Fact", "Industry-Level Evidence", "Problem Hypothesis"):
        if label.lower() not in pc_txt.lower():
            warnings.append(f"Problem_Candidates.md does not explicitly mention label '{label}'")

    # 5. Phase 3 checks (Checkpoint 2)
    if args.phase >= 3:
        sv_txt = (ROOT / "04_Problem_Selection/Source_Validation.md").read_text(encoding="utf-8")
        pscore_txt = (ROOT / "04_Problem_Selection/Problem_Scoring.md").read_text(encoding="utf-8")
        psel_txt = (ROOT / "04_Problem_Selection/Problem_Selection.md").read_text(encoding="utf-8")

        for term in ("DPD", "DPK", "NPF", "Stage 2", "Rule 96", "Tableau", "Data Warehouse"):
            if term.lower() not in sv_txt.lower():
                errors.append(f"Source_Validation.md missing required validation concept '{term}'")

        for weight_str in ("25%", "20%", "15%", "10%"):
            if weight_str not in pscore_txt:
                errors.append(f"Problem_Scoring.md missing required weight '{weight_str}'")

        for sec_term in ("Problem Statement", "Research Question", "Improvement Opportunity", "Masalah Alternatif"):
            if sec_term.lower() not in psel_txt.lower():
                errors.append(f"Problem_Selection.md missing required element '{sec_term}'")

        print("[OK] Phase 3 (Checkpoint 2) structural & definitional checks passed.")

    # 6. Phase 4 checks (Checkpoint 3 — Root Cause Analysis)
    if args.phase >= 4:
        ba_txt = (ROOT / "04_Root_Cause_Analysis/Baseline_Assessment.md").read_text(encoding="utf-8")
        fb_txt = (ROOT / "04_Root_Cause_Analysis/Fishbone_Analysis.md").read_text(encoding="utf-8")
        fw_txt = (ROOT / "04_Root_Cause_Analysis/Five_Whys.md").read_text(encoding="utf-8")
        rcp_txt = (ROOT / "04_Root_Cause_Analysis/Root_Cause_Prioritization.md").read_text(encoding="utf-8")
        ivp_txt = (ROOT / "04_Root_Cause_Analysis/Internal_Validation_Plan.md").read_text(encoding="utf-8")
        drawio_txt = (ROOT / "04_Root_Cause_Analysis/Fishbone_Diagram.drawio").read_text(encoding="utf-8")
        svg_txt = (ROOT / "04_Root_Cause_Analysis/Fishbone_Diagram.svg").read_text(encoding="utf-8")

        if "| Area | Kondisi Terverifikasi" not in ba_txt:
            errors.append("Baseline_Assessment.md missing mandatory 4-column audit table header")
        for term in ("DETECT", "DIAGNOSE", "PRIORITIZE", "DPD", "DPK", "NPF", "Stage 2 PSAK 109"):
            if term.lower() not in ba_txt.lower():
                errors.append(f"Baseline_Assessment.md missing required term '{term}'")

        for cat in ("Data and Metrics", "Information Design", "Analytical Process", "User and Workflow", "Governance"):
            if cat.lower() not in fb_txt.lower():
                errors.append(f"Fishbone_Analysis.md missing required Fishbone category '{cat}'")

        if "<mxGraphModel" not in drawio_txt or "<svg" not in svg_txt:
            errors.append("Editable Fishbone diagram files (.drawio / .svg) lack valid vector/XML structure")

        for rch in ("RCH-1", "RCH-2", "RCH-3"):
            if rch not in rcp_txt or rch not in ivp_txt:
                errors.append(f"Root cause hypothesis '{rch}' not consistently traced between Prioritization and Validation Plan")
        if "RCH-4" in rcp_txt:
            errors.append("Root_Cause_Prioritization.md exceeds maximum of 3 prioritized root cause hypotheses")

        if "least-privilege" not in ivp_txt.lower():
            errors.append("Internal_Validation_Plan.md missing least-privilege data confidentiality protocol")

        if "Why 1" not in fw_txt:
            errors.append("Five_Whys.md missing structured Why steps")

        print("[OK] Phase 4 (Checkpoint 3) RCA, editable Fishbone, & validation checks passed.")

    # 7. Phase 5 checks (Checkpoint 4 — Solution Development)
    if args.phase >= 5:
        sa = (ROOT / "05_Solution_Development/Solution_Alternatives.md").read_text(encoding="utf-8")
        ss = (ROOT / "05_Solution_Development/Solution_Selection.md").read_text(encoding="utf-8")
        ar = (ROOT / "05_Solution_Development/Proposed_Solution_Architecture.md").read_text(encoding="utf-8")
        sm = (ROOT / "05_Solution_Development/Statistical_Methodology.md").read_text(encoding="utf-8")
        rk = (ROOT / "05_Solution_Development/Risk_and_Mitigation_Overview.md").read_text(encoding="utf-8")
        dr = (ROOT / "05_Solution_Development/Solution_Architecture.drawio").read_text(encoding="utf-8")
        for alt in ("Alternatif A", "Alternatif B", "Alternatif C"):
            if alt not in sa:
                errors.append(f"Solution_Alternatives.md missing '{alt}'")
        for w in ("25%", "20%", "15%", "10%"):
            if w not in ss:
                errors.append(f"Solution_Selection.md missing weight '{w}'")
        for t in ("Uji Sensitivitas", "3,95", "3,30", "4,00"):
            if t not in ss:
                errors.append(f"Solution_Selection.md missing '{t}'")
        for t in ("read-only", "DETECT", "DIAGNOSE", "PRIORITIZE", "Executive View", "Operational View"):
            if t.lower() not in ar.lower():
                errors.append(f"Proposed_Solution_Architecture.md missing '{t}'")
        for t in ("roll-rate", "vintage", "persentil", "machine learning"):
            if t.lower() not in sm.lower():
                errors.append(f"Statistical_Methodology.md missing '{t}'")
        for r in ("R1", "R8", "R12"):
            if f"| {r} |" not in rk:
                errors.append(f"Risk_and_Mitigation_Overview.md missing risk '{r}'")
        if "<mxGraphModel" not in dr:
            errors.append("Solution_Architecture.drawio invalid")
        print("[OK] Phase 5 (Checkpoint 4) solution development checks passed.")

    # 8. Phase 6 checks (Checkpoint 5 — Implementation, KPI & Risk Evaluation)
    if args.phase >= 6:
        ir = (ROOT / "06_Implementation_and_Evaluation/Implementation_Roadmap.md").read_text(encoding="utf-8")
        kf = (ROOT / "06_Implementation_and_Evaluation/KPI_Framework.md").read_text(encoding="utf-8")
        rr = (ROOT / "06_Implementation_and_Evaluation/Risk_Register.md").read_text(encoding="utf-8")
        fa = (ROOT / "06_Implementation_and_Evaluation/Feasibility_Assessment.md").read_text(encoding="utf-8")
        dg = (ROOT / "06_Implementation_and_Evaluation/Dashboard_Governance.md").read_text(encoding="utf-8")
        cs = (ROOT / "06_Implementation_and_Evaluation/Checkpoint5_Summary.md").read_text(encoding="utf-8")

        for stg in ("Tahap 1", "Tahap 2", "Tahap 3", "Tahap 4", "Tahap 5", "Tahap 6", "Tahap 7", "Minimum Viable Solution"):
            if stg.lower() not in ir.lower():
                errors.append(f"Implementation_Roadmap.md missing required stage/MVS element '{stg}'")

        for kpi_id in ("KPI-A1", "KPI-A2", "KPI-A3", "KPI-A4", "KPI-A5", "KPI-B1", "KPI-B2", "KPI-B3", "KPI-B4", "KPI-C1", "KPI-C2", "KPI-C3"):
            if kpi_id not in kf:
                errors.append(f"KPI_Framework.md missing required KPI '{kpi_id}'")
        for kpi_item in ("Definisi", "Formula Matematis", "Satuan Pengukuran", "Sumber Data", "Frekuensi Pengukuran", "Cara Memperoleh Baseline", "Target Awal yang Diusulkan", "Justifikasi Target", "Keterbatasan Interpretasi"):
            if kpi_item.lower() not in kf.lower():
                errors.append(f"KPI_Framework.md missing required 9-point attribute '{kpi_item}'")

        for col in ("Risk ID", "Risk Description", "Root Cause", "Likelihood", "Impact", "Inherent Risk", "Mitigation", "Residual Risk", "Risk Owner"):
            if col not in rr:
                errors.append(f"Risk_Register.md missing required table column '{col}'")
        for rid in ("RR-01", "RR-02", "RR-03", "RR-04", "RR-05", "RR-06", "RR-07", "RR-08", "RR-09"):
            if rid not in rr:
                errors.append(f"Risk_Register.md missing prioritized risk '{rid}'")
        if "estimasi" not in rr.lower():
            errors.append("Risk_Register.md must explicitly label ratings as project/case-study estimates")

        for fdim in ("SQL", "Python", "Tableau", "Data Availability", "Read-Only Access", "Infrastruktur", "Kompetensi Intern", "Waktu Pengerjaan", "Dukungan Mentor"):
            if fdim.lower() not in fa.lower():
                errors.append(f"Feasibility_Assessment.md missing feasibility dimension '{fdim}'")
        for fscen in ("Skenario Alternatif 1", "Skenario Alternatif 2", "Skenario Alternatif 3", "Skenario Alternatif 4"):
            if fscen not in fa:
                errors.append(f"Feasibility_Assessment.md missing fallback scenario '{fscen}'")

        for gmech in ("KPI/KRI Ownership", "Threshold Approval", "Data Validation", "Dashboard Version Control", "Change Log", "Periodic Review", "User Feedback", "Data Access Control"):
            if gmech.lower() not in dg.lower():
                errors.append(f"Dashboard_Governance.md missing governance mechanism '{gmech}'")

        for tchk in ("roll-rate", "vintage", "Factoring", "Stage 2 PSAK 109", "10 hari", "30/31 hari", "n \\ge 30"):
            if tchk.lower() not in cs.lower() and tchk.replace("\\ge", ">=").lower() not in cs.lower():
                errors.append(f"Checkpoint5_Summary.md missing technical consistency check item '{tchk}'")

        print("[OK] Phase 6 (Checkpoint 5) implementation, KPI, risk, feasibility, governance & technical consistency checks passed.")

    # 9. Phase 7 checks (Checkpoint 6 — Final Presentation Development)
    if args.phase >= 7:
        from pptx import Presentation
        kf = (ROOT / "06_Implementation_and_Evaluation/KPI_Framework.md").read_text(encoding="utf-8")
        pc = (ROOT / "07_Presentation/Presentation_Content.md").read_text(encoding="utf-8")
        sc = (ROOT / "07_Presentation/Speaker_Script.md").read_text(encoding="utf-8")
        rf = (ROOT / "07_Presentation/References.md").read_text(encoding="utf-8")
        dn = (ROOT / "07_Presentation/Presentation_Design_Notes.md").read_text(encoding="utf-8")
        qa = (ROOT / "07_Presentation/Presentation_QA.md").read_text(encoding="utf-8")

        for kpi_fix in ("Count-Based Recall", "Exposure-Weighted Recall", "Relative Reconciliation Error",
                        "Exact Agreement", "Adjacent Agreement", "P1 Recall", "Changelog"):
            if kpi_fix.lower() not in kf.lower():
                errors.append(f"KPI_Framework.md missing Checkpoint 6 technical correction '{kpi_fix}'")

        for req_txt in (
            "Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF",
            "Muhammad Ad'hiya Hartono",
            "Universitas Brawijaya",
            "Statistika",
            "Risk Management Information System Intern",
            "Data Analyst Intern",
            "Illustrative Dashboard — Synthetic Data",
        ):
            if req_txt not in pc:
                errors.append(f"Presentation_Content.md missing mandatory string '{req_txt}'")

        prs = Presentation(str(ROOT / "07_Presentation/Final_Presentation.pptx"))
        if len(prs.slides) != 8:
            errors.append(f"Final_Presentation.pptx must have 8 slides (1 Cover + 6 Content + 1 References), found {len(prs.slides)}")
        for s_idx, sld in enumerate(prs.slides, start=1):
            if len(sld.shapes) < 8:
                errors.append(f"Slide {s_idx} has too few editable native shapes ({len(sld.shapes)}); must not be a single flat image")

        # Verify spoken word count < 10 minutes (<= 1280 words) and >= 900 words
        sec_parts = re.split(r"^###\s+\d+\.\s+.+$", sc, flags=re.M)[1:]
        spoken_words = 0
        for part in sec_parts:
            body = part.split("\n---\n")[0]
            body = re.sub(r"`\[[^\]]*\]`", " ", body)
            body = re.sub(r"[*_`#>-]", " ", body)
            spoken_words += len([w for w in body.split() if w.strip()])
        if not (900 <= spoken_words <= 1250):
            errors.append(f"Speaker_Script.md spoken word count ({spoken_words}) outside 8-9.5 min range (900-1250 words)")
        else:
            print(f"[OK] Speaker_Script.md verified at {spoken_words} spoken words (~{spoken_words/125:.2f}-{spoken_words/132:.2f} min < 10 min).")

        for persp in ("HR Recruiter SANF", "User Risk Management", "Atasan RMIS"):
            if persp.lower() not in qa.lower():
                errors.append(f"Presentation_QA.md missing required evaluation perspective '{persp}'")

        if "https://" not in rf or "Periode Data" not in rf:
            errors.append("References.md missing URLs or publication vs data period distinction")

        if "16:9" not in dn:
            errors.append("Presentation_Design_Notes.md missing 16:9 design specification")

        print("[OK] Phase 7 (Checkpoint 6) editable PPTX (8 slides), KPI v1.1 audit, speaker script, & QA checks passed.")

    # Summary
    print("\n=== QA AUDIT SUMMARY ===")
    print(f"Errors  : {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for w in warnings:
        print(f"  [WARN]  {w}")
    for e in errors:
        print(f"  [ERROR] {e}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
