# AURA RMIS (`v1.0.0`) — Actionable Unified Risk Analytics & Operational Decision Command Center

> **Makna Nama Platform:** **AURA RMIS** merupakan akronim dari ***A**ctionable **U**nified **R**isk **A**nalytics — **R**isk **M**anagement **I**nformation **S**ystem*, melambangkan pancaran sinyal peringatan dini (*leading risk indicators*) yang menyatukan berbagai basis data risiko menjadi prioritas tindakan operasional yang jernih.  
> **Disclaimer:** **100% Synthetic Data Warehouse (`0%` PII Nasabah)**. Proyek ini merupakan *Working Minimum Viable Solution (MVS) Prototype* untuk studi kasus **RMIS** di **PT Surya Artha Nusantara Finance (SANF)** dengan topik *"Improving Dashboards for Operational Decision-Making"*. Bukan merupakan dashboard aktual, kebijakan resmi, maupun data nasabah SANF.

---

## 1. Arsitektur Solusi (`DETECT` sebagai MVS Mandiri + Pemisahan Peran + Integrasi BYOD)

```text
Synthetic RMIS Data Warehouse (Read-Only, 6.820 Monthly Snapshots, 535 Contracts, 165 Corporate Groups)
   │   ▲
   │   └── live_data_adapter.py (BYOD CSV/Excel Upload Studio + PII Auto-Shield + SHA-256 ID Masking)
   │
   ▼  sql/rmis_analytical_views.sql (5 Pure Read-Only SQL Views, Zero Core-System Mutation)
   ├── vw_metric_basis_bridge        → Rekonsiliasi 4 Basis: DPD (Bruto) vs Lancar/DPK/NPF (Pokok OJK) vs Ref Stage 2 PSAK 109
   ├── vw_detect_roll_rate           → Matriks Transisi Markov Kalender-Eksak (1M & 3M Exposure-Pooled + 95% CI)
   ├── vw_detect_conditional_vintage → Kohort MOB-1..12 (Tenor ≥ 9 Bulan, Tonggak MOB-6/9, Tersensor Kanan, Bebas Factoring)
   ├── vw_detect_factoring_aging     → Pemantau Khusus Anjak Piutang (Tenor 1–6 Bulan) & Konsentrasi Payor
   └── vw_group_one_obligor_base     → Agregasi Grup Korporasi untuk Ekstensi Pasca-Gate (v2.0 DIAGNOSE & v3.0 PRIORITIZE)
   │
   ▼  Role-Based Access Gate (Cognitive Fit Architecture — Vessey, 1991; PIN Demo: 2026)
   ├── 🏛️ EXECUTIVE VIEW             → Direksi, Komite Manajemen Risiko & Kepala Divisi (Radar Makro Nasional, Tanpa Tabel Mikro)
   ├── 🛠️ OPERATIONAL VIEW (PUSAT)   → Analis RMIS & Credit Review (Drill-Down, Matriks 3×3 P1–P4, Inspeksi 18 Bln, Upload Data)
   └── 🔐 OPERATIONAL VIEW (RLS)     → Kepala Cabang / KSKC (Row-Level Security mengunci data hanya pada cabang wewenangnya)
```

### Fitur Unggulan MVS `v1.0.0`
1. **Gerbang Login Berbasis Peran (*Role-Based Access Gate*, PIN Demo: `2026`):** Memisahkan tampilan strategis **`🏛️ Executive View`** dari meja kerja taktis **`🛠️ Operational View`** serta mendemokan **Row-Level Security (`USERNAME() ↔ KSKC`)** untuk cabang daerah.
2. **Studio Unggah Data Asli / Kustom (`CSV` & `Excel .xlsx` — `live_data_adapter.py`):**
   - Mendukung unduh template kosong maupun contoh data uji 12 bulan (`.xlsx` & `.csv`), pencocokan alias nama kolom Bahasa Indonesia/Inggris otomatis, dan normalisasi satuan **Juta Rupiah** vs **Rupiah Penuh**.
   - **Perisai Privasi Otomatis (*PII Auto-Shield* — `UU PDP 27/2022`):** Berjalan 100% *in-memory* (tanpa simpan ke disk/GitHub), otomatis membuang kolom identitas pribadi (`nama`, `nik`, `npwp`, `alamat`, `telepon`), menyamarkan ID kontrak/grup via *SHA-256 hashing*, serta menghitung ulang seluruh metrik, selang kepercayaan 95% Bootstrap/Wilson, dan *Backtest KPI* secara empiris.
3. **Antarmuka Futuristik *Cyber-FinTech HUD* & Pemandu Baca Terpadu:**
   - Layar *boot* telemetri radar beranimasi GPU, kartu kaca *glassmorphism* responsif, grafik *dark-glass* berzona warna `WATCH/ACTION`, serta kotak **`👁️ Cara Membaca Grafik` & `⚡ Cara Mengambil Keputusan`** tepat di bawah setiap visualisasi.
4. **Mode Fallback Hidup & Paket Serah Terima Siap Audit:**
   - Tombol *toggle* **Simulasi Mode Fallback** apabila akses baris kontrak atau histori `<12 bulan` dibatasi pada awal implementasi.
   - `mvs_v1_release/RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx` (6 *sheet* terformat korporat) & `RMIS_DETECT_Standalone_MVS_v1.0.twbx` (*Tableau Packaged Workbook* tervalidasi XML).
   - *Automated Test Suite* (`tests/test_mvs_detect.py` — **8 modul pengujian `pytest`**) yang memverifikasi invarian matematis, rekonsiliasi `KPI-A5 = 100,00%`, perisai `0% PII` pada unggahan CSV/Excel, dan alur UI lintas peran.

---

## 2. Quickstart Lokal & Tautan Live Fullscreen

Jalankan dari *root* repositori:

```bash
# 1. Instal dependensi
pip install -r requirements.txt

# 2. Jalankan aplikasi interaktif (http://localhost:8501 — PIN Demo Login: 2026)
streamlit run streamlit_app.py

# 3. Jalankan 8 pengujian otomatis (pytest)
pytest 09_Working_PoC_Prototype/tests/test_mvs_detect.py -v
```

Untuk membuka versi *cloud* **AURA RMIS** secara **100% layar penuh tanpa *top bar* eksternal Streamlit Cloud**, tambahkan parameter `?embed=true` pada URL aplikasi (contoh: `https://aura-rmis.streamlit.app/?embed=true`).
