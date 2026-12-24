# CHECKPOINT 6 PROGRESS LOG — Final Presentation Development

**Proyek:** SANF Case Study — Risk Management Information System (RMIS) Intern  
**Kandidat:** Muhammad Ad'hiya Hartono — Statistika, Universitas Brawijaya  
**Pilihan Posisi:** (1) Risk Management Information System Intern | (2) Data Analyst Intern  
**Judul Presentasi:** *Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF*  
**Solusi Utama:** *Integrated Risk Monitoring & Action Prioritization Dashboard* (`DETECT → DIAGNOSE → PRIORITIZE`)  
**Pembaruan Terakhir:** 2026-12-11 14:00 WIB  
**Status Keseluruhan Checkpoint 6:** **COMPLETED (SELURUH DELIVERABLE SELESAI & LULUS QA)**

---

## 1. Status Penyelesaian Tahap & Deliverable

| No | Tahap / File Deliverable | Lokasi Path | Status | Catatan Penyelesaian |
|---:|---|---|---|---|
| 0 | Pembacaan Dokumen CP1–CP5 & Inisiasi Progres | `01_Company_Research/` s.d. `06_Implementation_and_Evaluation/` | **COMPLETED** | Seluruh dokumen CP1–CP5 digunakan secara konsisten tanpa mengulang riset atau mengubah keputusan utama. |
| 1 | Audit & Koreksi Teknis 4 KPI Pra-Slide | `06_Implementation_and_Evaluation/KPI_Framework.md` | **COMPLETED** | Diperbarui ke `v1.1` + Changelog: `KPI-A2` (*Count vs Exposure-Weighted Recall* berbasis episode), `KPI-A4` (*Median Lead Time* operasional `DPD >= 31 hari` terpisah dari *Stage 2 PSAK 109*), `KPI-A5` (*Relative Reconciliation Error* `<= 0,01%` & aturan saldo nol), `KPI-C2` (*Exact*, *Adjacent*, *P1 Agreement*, & $\kappa_w$). |
| 2 | Log Progres Checkpoint 6 | `07_Presentation/CHECKPOINT6_PROGRESS.md` | **COMPLETED** | Mencatat seluruh keputusan desain, teknis, dan riwayat penyelesaian. |
| 3 | Konten Lengkap Presentasi (Cover + 6 Slide Isi + References) | `07_Presentation/Presentation_Content.md` | **COMPLETED** | Memuat substansi lengkap 8 slide beserta sitasi `[S-xx]` dan pembedaan `[VF]/[IE]/[PH]`. |
| 4 | Daftar Pustaka Terpilih & Terverifikasi | `07_Presentation/References.md` | **COMPLETED** | Memuat 16 sumber terverifikasi dari `bibliography.md` dengan pemisahan tahun publikasi vs periode data dan URL/DOI aktif. |
| 5 | Catatan Desain Visual & Tujuan Analitis Slide | `07_Presentation/Presentation_Design_Notes.md` | **COMPLETED** | Dokumentasi sistem desain 16:9 tema terang korporat, palet Navy-Blue-Teal, tipografi, dan fungsi analitis per slide. |
| 6 | Naskah Video Presentasi (*Speaker Script* 9 Menit) | `07_Presentation/Speaker_Script.md` | **COMPLETED** | `1.080` kata bicara Bahasa Indonesia natural (`~8,2–8,9 menit` pada `122–132 kata/menit`, mengikuti alokasi `540 detik` < `10 menit`). |
| 7 | File PowerPoint Editable + Ekspor PDF & PNG Preview | `07_Presentation/Final_Presentation.pptx`, `Final_Presentation.pdf`, `slide_previews/Slide_01..08.png` | **COMPLETED** | `8` slide 16:9 berstruktur objek PowerPoint asli yang dapat diedit + *speaker notes* tertanam + 3 aset visual 300 DPI (termasuk mockup berlabel *"Illustrative Dashboard — Synthetic Data"*), telah dipoles pasca-inspeksi visual PNG. |
| 8 | Pemeriksaan Kualitas Akhir (14 Butir + Evaluasi 3 Perspektif) | `07_Presentation/Presentation_QA.md` | **COMPLETED** | Memuat verifikasi 14 kriteria QC, log perbaikan nyata v1.0→v1.1, dan evaluasi kritis dari perspektif HR Recruiter SANF, User Risk Management, dan Atasan RMIS. |

---

## 2. File Pendukung & Skrip Pembangkit yang Disimpan

- `tools/generate_visual_assets.py` — Pembangkit grafik analitis Slide 2, kerangka Fishbone Slide 4, mockup konseptual sintetis Slide 5 (`300 DPI`), dan pengaudit jumlah kata naskah bicara.
- `tools/build_presentation.py` — Pembangkit `Final_Presentation.pptx` berbasis objek *native* PowerPoint (`python-pptx`) beserta penyematan *speaker notes*.
- `tools/export_ppt_previews.ps1` — Skrip otomasi COM Microsoft PowerPoint untuk mengekspor `Final_Presentation.pdf` dan `Slide_01.png` s.d. `Slide_08.png` (`1920 × 1080`).
- `tools/qa_check.py` — Diperbarui ke `--phase 7` untuk memvalidasi keseluruhan proyek dari Checkpoint 1 hingga Checkpoint 6.
- `07_Presentation/Employee_Perspective_Revision_Report.md` & `07_Presentation/backup_pre_employee_perspective/` — Dokumentasi revisi terarah penyelarasan perspektif simulasi peran fungsi RMIS SANF (`v1.2`) beserta cadangan penuh seluruh file pra-revisi.
