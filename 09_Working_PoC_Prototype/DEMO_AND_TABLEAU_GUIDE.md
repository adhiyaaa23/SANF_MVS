# Panduan Rilis MVS v1.0.0 (`Standalone DETECT`), Migrasi Tableau, Excel Pack, & Naskah Demo User Interview

**Folder Rilis:** `c:\Users\HP\Downloads\SANF Study Case\09_Working_PoC_Prototype\`  
**Versi Rilis:** **`v1.0.0 — Standalone DETECT Minimum Viable Solution`** *(sesuai Jalur 3 Bulan / 12 Minggu pada `Implementation_Roadmap.md`)*  
**Status Data:** `100% Synthetic RMIS Data Warehouse` (`6.820` baris *snapshot* bulanan, `0%` PII nasabah, akses murni *Read-Only*).

---

## 1. Kelengkapan Artefak Rilis MVS `v1.0.0` (`mvs_v1_release/`)

Seluruh *deliverable* wajib Tahap 2, Tahap 3, Tahap 6, dan Tahap 7 untuk **MVS `DETECT` Mandiri** telah terbangun dan teruji otomatis:
1. **`app_rmis_poc.py`** — Aplikasi interaktif **MVS `v1.0.0` (`Standalone DETECT`)** dilengkapi *Dual Roll-Rate* (`1M` & `3M Rolling`), selang kepercayaan **95% Wilson & Bootstrap**, penanda ukuran sel minimum (`n < 5`), *Conditional Vintage* MOB-6/MOB-9 bebas *Factoring*, panel khusus *Factoring Payor*, **Tombol Simulasi Mode Fallback** (*Aggregate Net Balance Flow & Cross-KSKC Median Benchmark*), tombol unduh artefak, serta pemisahan tegas dari ekstensi pasca-*Gate 1/2* (`DIAGNOSE` & `PRIORITIZE`).
2. **`mvs_v1_release/RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx`** — *Workbook* **Excel 6-Sheet** berformat korporat yang siap dibuka langsung di Microsoft Excel oleh manajemen/analis RMIS.
3. **`mvs_v1_release/RMIS_DETECT_Standalone_MVS_v1.0.twbx` (& `.twb`)** — *Packaged Workbook* **Tableau** tervalidasi XML yang membungkus ekstrak CSV *Roll-Rate* `1M/3M` + rumus *Calculated Fields*, dilengkapi 10 file ekstrak bersih di `tableau_extracts/`.
4. **`mvs_v1_release/Data_Quality_and_Reconciliation_Report.md`** — Laporan hasil Gerbang Kualitas Data (Pipino et al., 2002) dan tabel rekonsiliasi 4 basis metrik (`KPI-A5 = 100,00%`).
5. **`mvs_v1_release/Calibration_and_Backtest_Technical_Note.md`** — Bukti empiris *backtesting* MVS `DETECT` vs. aturan naif (`Precision +18,42 pp`, `FAR 0,62%`, `Exposure-Weighted Recall 64,83%`, `Median Lead Time 30 hari`).
6. **`mvs_v1_release/KPI_Metadata_Dictionary_and_Governance_v1.0.md`** — Kamus kepemilikan indikator, *Change Log* `v1.0.0`, dan daftar periksa *Stage Gate 1*.
7. **`tests/test_mvs_detect.py`** — *Automated Test Suite* (`pytest`) yang memverifikasi seluruh invarian matematis, batas selang kepercayaan, eksklusi *Factoring*, dan ketahanan antarmuka.

---

## 2. Cara Menjalankan MVS & Pengujian Otomatis

Buka terminal (`PowerShell`) di folder `c:\Users\HP\Downloads\SANF Study Case`:

```powershell
# 1. Menjalankan aplikasi dashboard MVS v1.0.0 di browser (http://localhost:8501):
streamlit run "09_Working_PoC_Prototype\app_rmis_poc.py"

# 2. Menjalankan seluruh unit test invarian matematis MVS (pytest):
pytest "09_Working_PoC_Prototype\tests\test_mvs_detect.py" -v
```

---

## 3. Naskah *Live Demo* MVS 90 Detik Saat User Interview SANF

### Kalimat Pembuka Izin *Share Screen*:
> "Dalam presentasi kemarin saya menekankan bahwa modul **DETECT** dirancang sebagai **Minimum Viable Solution (MVS)** yang harus bisa berdiri sendiri walaupun masa implementasi awal hanya 3 bulan. Untuk membuktikan kelayakan teknisnya, saya sudah membangun paket rilis **MVS `v1.0.0`** secara *end-to-end* di atas *synthetic data warehouse*—lengkap dengan *read-only SQL views*, selang kepercayaan 95% Wilson dan Bootstrap, laporan otomatis Excel 6-*sheet*, paket `.twbx` Tableau, serta *automated unit tests*. Apabila Bapak/Ibu berkenan, bolehkah saya *share screen* sekitar 90 detik?"

### Urutan Tunjuk di Layar (90 Detik):
1. **0–30 dtk (Halaman Utama `1. MVS v1.0.0 — Standalone DETECT`):**  
   Sorot 5 kartu *Metric Basis Bridge* (pemisahan `DPD` Bruto, `Lancar/DPK/NPF` Pokok OJK, dan referensi `Stage 2`), lalu tunjukkan *Roll-Rate Heatmap* (`1M` vs `3M Rolling`) dengan *hover* selang kepercayaan **95% Bootstrap/Wilson** serta kurva *Conditional Vintage* MOB-6/MOB-9 yang otomatis memisahkan *Factoring* ke panel *Payor* di sebelahnya.
2. **30–60 dtk (Klik Toggle `Simulasi Mode Fallback`):**  
   Klik satu tombol *Simulasi Mode Fallback* di kanan atas: *"Dan kalau saat implementasi awal ternyata akses baris kontrak dibatasi atau histori snapshot belum sampai 12 bulan, MVS ini sudah punya Mode Fallback hidup yang langsung beralih ke perbandingan rasio agregat terhadap median lintas-KSKC."*
3. **60–90 dtk (Tab `2. Data Quality, Backtest KPI & Governance` + Tombol Unduh Excel/Tableau di Sidebar):**  
   Klik Tab 2 untuk memperlihatkan skor `KPI-A5 = 100,00%`, peningkatan *Alert Precision* `+18,42 poin persentase` di atas aturan naif, kode asli `SQL Views`, serta tombol unduh `RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx` dan `.twbx` di *sidebar*.
