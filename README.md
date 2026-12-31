# SANF Recruitment Case Study — Risk Management Information System (RMIS) Intern

**Perusahaan:** PT Surya Artha Nusantara Finance (SANF)  
**Kandidat:** Muhammad Ad'hiya Hartono — Program Studi Statistika, Universitas Brawijaya  
**Pilihan Posisi:** (1) Risk Management Information System Intern | (2) Data Analyst Intern  
**Topik:** *Improving Dashboards for Operational Decision-Making*  
**Judul Presentasi Final:** *Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF*  
**Status Proyek Saat Ini:** **Checkpoint 6 + Working MVS `v1.0.0` Prototype Selesai (Siap Presentasi, Live Demo & Deploy Cloud)**  

> **Live Prototype Quickstart — `AURA RMIS` (*Actionable Unified Risk Analytics* — MVS `v1.0.0`, 100% Synthetic Default Data, PIN Demo: `2026`):**
> ```bash
> pip install -r requirements.txt
> streamlit run streamlit_app.py
> ```

---

## 1. Tujuan dan Standar Integritas Proyek

Repositori ini memuat keseluruhan rangkaian studi kasus rekrutmen PT Surya Artha Nusantara Finance (SANF)—mulai dari riset perusahaan & regulasi, eksplorasi serta seleksi masalah, analisis akar penyebab (*Fishbone & 5 Whys*), perancangan solusi konseptual, rencana implementasi, kerangka KPI, evaluasi risiko, tata kelola, hingga paket presentasi PowerPoint editable dan naskah video 9 menit—berdasarkan `MASTER_PROMPT_SANF_ANTIGRAVITY.md`.

Seluruh dokumen disusun dengan prinsip ketertelusuran penuh (*auditability*) dan pemisahan tegas antara tiga kategori klaim:
1. **`[VF]` — *Verified Facts*:** Fakta tentang SANF yang dibuktikan langsung oleh sumber primer resmi perusahaan (`S-01` s.d. `S-05`), lembaga pemeringkat kredit resmi (`S-06`, `S-07`), atau keterbukaan informasi BEI yang dicatat batasannya secara transparan (`S-08`).
2. **`[IE]` — *Industry-Level Evidence*:** Statistik resmi OJK & BPS hingga posisi terbaru 2026 (`S-09` s.d. `S-15`), regulasi aktif OJK & UU P2SK (`S-16` s.d. `S-22`), serta kerangka standar profesional dan jurnal ilmiah *peer-reviewed* (`S-23` s.d. `S-30`).
3. **`[PH]` — *Problem Hypotheses & Conceptual Proposals*:** Hipotesis permasalahan/akar penyebab internal serta usulan rancangan solusi, target awal prototipe, mockup sintetis, dan estimasi risiko proyek yang kontekstual untuk diuji di SANF tanpa diklaim sebagai kondisi aktual atau kebijakan resmi SANF.

---

## 2. Struktur Direktori Lengkap (Checkpoint 1 s.d. Checkpoint 6)

```text
c:\Users\HP\Downloads\SANF Study Case\
|-- MASTER_PROMPT_SANF_ANTIGRAVITY.md          # Instruksi utama proyek studi kasus
|-- README.md                                  # Indeks proyek & panduan navigasi
|-- decision_log.md                            # Jejak keputusan metodologi D-01 s.d. D-18
|-- 01_Company_Research/
|   |-- Company_Profile.md                     # [CP1] Profil SANF, bisnis, RMIS & kebutuhan informasi
|   |-- Industry_Overview.md                   # [CP1] Statistik multifinance OJK & makro sektoral BPS
|   `-- Regulatory_Context.md                  # [CP1] Analisis POJK 42/2024 (SIMR), TI, APOLO & standar
|-- 02_Problem_Brainstorming/
|   `-- Problem_Candidates.md                  # [CP1] 6 kandidat masalah (Aspek A-F, 8 butir + tabel 10 kolom)
|-- 03_Data_and_References/
|   |-- Research_Log.md                        # [CP1] Log 30 sumber terverifikasi (10 kolom wajib)
|   |-- claim_register.md                      # Register klaim C-01 s.d. C-50 berlabel VF / IE / PH
|   |-- evidence_table.md                      # Pemetaan matriks bukti VF, IE, PH per kandidat masalah
|   `-- bibliography.md                        # Daftar pustaka format APA 7th Edition (S-01 s.d. S-30)
|-- 04_Problem_Selection/
|   |-- Source_Validation.md                   # [CP2] Validasi sumber primer, DPD/DPK/NPF/Stage 2 & kutipan
|   |-- Problem_Scoring.md                     # [CP2] Evaluasi 6 kandidat (3-lapis bukti + uji sensitivitas)
|   `-- Problem_Selection.md                   # [CP2] Sintesis K3-K5, Masalah Utama & Masalah Alternatif
|-- 04_Root_Cause_Analysis/
|   |-- Baseline_Assessment.md                 # [CP3] Pemetaan 7 area audit pada alur DETECT-DIAGNOSE-PRIORITIZE
|   |-- Fishbone_Analysis.md                   # [CP3] Analisis Fishbone 5 kategori (F-01 s.d. F-09)
|   |-- Fishbone_Diagram.drawio / .svg / .mmd  # [CP3] Diagram Fishbone vektor editable
|   |-- Five_Whys.md                           # [CP3] Penelusuran 5 Whys pada 2 jalur faktor terkuat
|   |-- Root_Cause_Prioritization.md           # [CP3] Penetapan 3 Root Cause Hypotheses prioritas (RCH-1..3)
|   `-- Internal_Validation_Plan.md            # [CP3] Rencana baseline audit Minggu 1-3 & protokol keamanan data
|-- 05_Solution_Development/
|   |-- Solution_Alternatives.md               # [CP4] Evaluasi 3 alternatif solusi (Alternatif A, B, C)
|   |-- Solution_Selection.md                  # [CP4] Weighted scoring, uji sensitivitas & pemilihan Alternatif C
|   |-- Proposed_Solution_Architecture.md      # [CP4/CP5] Alur data read-only, DETECT-DIAGNOSE-PRIORITIZE & 2 persona
|   |-- Statistical_Methodology.md             # [CP4/CP5] Roll-rate, dual vintage, kuantil persentil & matriks 3x3
|   |-- Risk_and_Mitigation_Overview.md        # [CP4] Ikhtisar awal risiko & mitigasi
|   `-- Solution_Architecture.drawio / .mmd    # [CP4] Diagram arsitektur sistem editable
|-- 06_Implementation_and_Evaluation/
|   |-- Implementation_Roadmap.md              # [CP5] Roadmap 7 tahap (3-6 bulan) dengan DETECT sebagai MVS mandiri
|   |-- KPI_Framework.md                       # [CP5/CP6 v1.1] 12 KPI konsisten matematis (0 fabricated baselines)
|   |-- Risk_Register.md                       # [CP5] Risk register 9 kolom (RR-01..RR-12, estimasi proyek)
|   |-- Feasibility_Assessment.md              # [CP5] Kelayakan 9 dimensi & 4 skenario alternatif (fallback)
|   |-- Dashboard_Governance.md                # [CP5/CP6] 8 mekanisme tata kelola SIMR & batas kewenangan manusia
|   `-- Checkpoint5_Summary.md                 # [CP5/CP6] Ringkasan eksekutif, audit konsistensi teknis & traceability
|-- 07_Presentation/
|   |-- Final_Presentation.pptx                # [CP6] PowerPoint editable 16:9 (1 Cover + 6 Isi + 1 References)
|   |-- Final_Presentation.pdf                 # [CP6] Pratinjau PDF hasil ekspor langsung Microsoft PowerPoint
|   |-- slide_previews/Slide_01..08.png        # [CP6] Pratinjau gambar 1920x1080 setiap slide untuk inspeksi visual
|   |-- assets/                                # [CP6] Grafik analitis 300 DPI & mockup konseptual berlabel sintetis
|   |-- Presentation_Content.md                # [CP6] Konten lengkap seluruh slide beserta sitasi sumber
|   |-- Speaker_Script.md                      # [CP6] Naskah video 9 menit (1.080 kata bicara + penanda intonasi)
|   |-- References.md                          # [CP6] Daftar pustaka slide (tahun publikasi vs periode data + URL/DOI)
|   |-- Presentation_Design_Notes.md           # [CP6] Spesifikasi sistem desain & tujuan analitis setiap slide
|   |-- Presentation_QA.md                     # [CP6] Audit 14 kriteria QC & evaluasi 3 perspektif penilai SANF
|   `-- CHECKPOINT6_PROGRESS.md                # [CP6] Log penyelesaian tahap & keputusan teknis presentasi
|-- 09_Working_PoC_Prototype/
|   |-- app_rmis_poc.py                        # [AURA RMIS v1.0.0] Role-Based Command Center (Executive vs Operational + Cabang RLS)
|   |-- live_data_adapter.py                   # [MVS v1.0.0] Mesin unggah CSV/Excel in-memory + PII Auto-Shield & SHA-256 Masking
|   |-- 01_generate_synthetic_dw.py            # [MVS v1.0.0] Pembangkit Synthetic RMIS Data Warehouse (0% PII)
|   |-- 02_sql_views_and_backtest.py           # [MVS v1.0.0] Mesin SQL Views, 95% Wilson/Bootstrap CI, & Backtest KPI v1.1
|   |-- 03_build_mvs_tableau_and_excel.py      # [MVS v1.0.0] Pembangkit Excel Management Pack 6-sheet & Tableau .twbx
|   |-- sql/rmis_analytical_views.sql          # [MVS v1.0.0] 5 Read-Only SQL Analytical Views
|   |-- mvs_v1_release/                        # [MVS v1.0.0] Paket rilis (.xlsx, .twbx, laporan DQ, Backtest, Governance)
|   |-- tableau_extracts/                      # [MVS v1.0.0] 10 ekstrak CSV tervalidasi untuk Tableau / BI
|   `-- tests/test_mvs_detect.py               # [MVS v1.0.0] Unit test invarian matematis & Streamlit AppTest
|-- streamlit_app.py                           # Entrypoint utama Streamlit Community Cloud
|-- requirements.txt                           # Daftar dependensi Python terpin untuk reproduktibilitas & deploy
|-- GITHUB_DEPLOYMENT_GUIDE.md                 # Panduan langkah demi langkah upload GitHub & deploy Streamlit Cloud
`-- tools/
    |-- generate_visual_assets.py              # Skrip pembangkit grafik analitis, mockup sintetis & audit durasi naskah
    |-- build_presentation.py                  # Skrip pembangkit Final_Presentation.pptx editable
    |-- export_ppt_previews.ps1                # Skrip ekspor PDF & PNG 1080p melalui Microsoft PowerPoint COM
    `-- qa_check.py                            # Skrip pemeriksaan kualitas, sitasi, & integritas seluruh fase (--phase 7)
```

---

## 3. Cara Menjalankan Aplikasi MVS & Pemeriksaan Kualitas Otomatis

```powershell
# 1. Menjalankan live dashboard MVS v1.0.0 di browser (http://localhost:8501)
streamlit run streamlit_app.py

# 2. Menjalankan unit test invarian matematis & UI MVS v1.0.0
pytest 09_Working_PoC_Prototype/tests/test_mvs_detect.py -v

# 3. Menjalankan audit integritas studi kasus menyeluruh (Checkpoint 1-6)
python tools/qa_check.py --phase 7
```
