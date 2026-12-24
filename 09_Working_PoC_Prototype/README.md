# RMIS MVS `v1.0.0` — Standalone `DETECT` & Operational Decision-Support Prototype

> **Disclaimer:** **100% Synthetic Data Warehouse (`0%` PII Nasabah)**. Proyek ini merupakan *Working Minimum Viable Solution (MVS) Prototype* untuk studi kasus **Risk Management Information System (RMIS)** di **PT Surya Artha Nusantara Finance (SANF)** dengan topik *"Improving Dashboards for Operational Decision-Making"*. Bukan merupakan dashboard aktual, kebijakan resmi, maupun data nasabah SANF.

---

## 1. Arsitektur Solusi (`DETECT` sebagai MVS Mandiri + Ekstensi Bergerbang)

```text
Synthetic RMIS Data Warehouse (Read-Only, 6.820 Monthly Snapshots, 535 Contracts, 165 Corporate Groups)
   │
   ▼  sql/rmis_analytical_views.sql (5 Pure Read-Only SQL Views, Zero Core-System Mutation)
   ├── vw_metric_basis_bridge        → Rekonsiliasi 4 Basis: DPD (Bruto) vs Lancar/DPK/NPF (Pokok OJK) vs Ref Stage 2 PSAK 109
   ├── vw_detect_roll_rate           → Matriks Transisi Markov Kalender-Eksak (1M & 3M Exposure-Pooled)
   ├── vw_detect_conditional_vintage → Kohort MOB-1..12 (Tenor ≥ 9 Bulan, Tonggak MOB-6/9, Tersensor Kanan, Bebas Factoring)
   ├── vw_detect_factoring_aging     → Pemantau Khusus Anjak Piutang (Tenor 1–6 Bulan) & Konsentrasi Payor
   └── vw_group_one_obligor_base     → Agregasi Grup Korporasi untuk Ekstensi Pasca-Gate (v2.0 DIAGNOSE & v3.0 PRIORITIZE)
```

### Fitur Unggulan MVS `v1.0.0`
1. **Self-Bootstrapping Pipeline:** Apabila dijalankan pada hasil *clone* segar atau di *cloud* tanpa berkas `.db` lokal, `app_rmis_poc.py` otomatis membangun *Synthetic Data Warehouse*, menjalankan *SQL Views*, dan mengekspor artefak `.xlsx`/`.twbx`.
2. **Ketelitian Statistik Portofolio B2B *High-Ticket*:**
   - **Dual Roll-Rate (`1M_SINGLE` & `3M_ROLLING` Exposure-Pooled)** dilengkapi selang kepercayaan **Bootstrap 95% CI** (basis saldo pokok) dan **Wilson Score 95% CI** (basis cacah kontrak) serta penanda sel kecil (`*` bila `n < 5`).
   - **Kalibrasi Ambang Persentil Non-Degenerat (`P75 Watch` / `P90 Action`)** dengan pagar ukuran sampel `n >= 5` serta **Simulator What-If Kuantil Interaktif**.
   - **Pemisahan Metodologis *Factoring* (`1–6 Bulan`)** dari kurva *Conditional Vintage* `MOB-6/MOB-9` agar bebas dari bias penyusutan penyebut.
3. **Mode Fallback Hidup (*Graceful Degradation*):** Satu tombol *toggle* untuk mensimulasikan skenario apabila akses baris kontrak atau histori `<12 bulan` dibatasi pada awal implementasi (otomatis beralih ke rasio agregat `1–30 DPD` dan pembanding median lintas-KSKC).
4. **Paket Serah Terima Siap Audit:**
   - `mvs_v1_release/RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx` (6 *sheet* terformat korporat).
   - `mvs_v1_release/RMIS_DETECT_Standalone_MVS_v1.0.twbx` (*Tableau Packaged Workbook* tervalidasi XML + 10 ekstrak CSV di `tableau_extracts/`).
   - *Unit Test Suite* otomatis (`tests/test_mvs_detect.py`) yang menguji invarian matematis, rekonsiliasi `KPI-A5 = 100,00%`, privasi `0% PII`, dan *headless UI test*.

---

## 2. Quickstart Lokal

Jalankan dari *root* repositori:

```bash
# 1. Instal dependensi
pip install -r requirements.txt

# 2. Jalankan aplikasi interaktif (http://localhost:8501)
streamlit run streamlit_app.py

# 3. Jalankan pengujian otomatis (pytest)
pytest 09_Working_PoC_Prototype/tests/test_mvs_detect.py -v
```
