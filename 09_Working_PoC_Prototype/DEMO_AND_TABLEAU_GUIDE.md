# Panduan Rilis AURA RMIS v1.0.0 (*Actionable Unified Risk Analytics*), BYOD Studio, Tableau/Excel Pack, & Naskah Demo User Interview

**Nama Platform:** **`AURA RMIS — Actionable Unified Risk Analytics`**  
**Folder Rilis:** `c:\Users\HP\Downloads\SANF Study Case\09_Working_PoC_Prototype\`  
**Versi Rilis:** **`v1.0.0 — Role-Based RMIS Operational Decision Command Center`**  
**Status Data Bawaan:** `100% Synthetic RMIS Data Warehouse` (`6.820` baris *snapshot* bulanan, `535` kontrak, `165` grup korporasi, `0%` PII nasabah, akses murni *Read-Only*) + **In-Memory CSV/Excel BYOD Adapter**.

---

## 1. Kelengkapan Artefak Rilis MVS `v1.0.0`

1. **`app_rmis_poc.py`** — Aplikasi **AURA RMIS (*Actionable Unified Risk Analytics*)** bergaya *Cyber-FinTech HUD* dengan:
   - **Gerbang Login Berbasis Peran (PIN Demo: `2026`):** Memisahkan **`🏛️ Executive View`** (Direksi & Komite), **`🛠️ Operational View — Kantor Pusat`** (Analis RMIS & Credit Review), serta **`🔐 Operational View — Cabang / RLS`** (*Row-Level Security* per KSKC).
   - **Ketelitian Statistik B2B:** *Dual Roll-Rate* (`1M` & `3M Exposure-Pooled`), selang kepercayaan **95% Bootstrap & Wilson**, penanda sampel kecil (`*` bila `n < 5`), *Conditional Vintage* `MOB-6/MOB-9` bebas *Factoring*, radar *Factoring Payor*, **Mode Fallback Hidup**, klik-baris inspeksi rekam jejak 18 bulan grup debitur, serta panduan **Cara Membaca & Mengambil Keputusan** di setiap grafik.
2. **`live_data_adapter.py`** — Mesin integrasi data *Bring-Your-Own-Data* (`CSV` & `Excel .xlsx`) *in-memory* dengan pencocokan nama kolom Indonesia/Inggris otomatis, normalisasi satuan Rupiah Penuh vs Juta Rupiah, **Perisai Privasi Otomatis (*PII Auto-Shield* + *SHA-256 Masking*)**, dan perhitungan ulang *Backtest KPI* secara empiris.
3. **`mvs_v1_release/RMIS_DETECT_MVS_Management_Pack_v1.0.xlsx`** — *Workbook* **Excel 6-Sheet** berformat korporat siap audit.
4. **`mvs_v1_release/RMIS_DETECT_Standalone_MVS_v1.0.twbx` (& `.twb`)** — *Packaged Workbook* **Tableau** tervalidasi XML + 10 file ekstrak CSV di `tableau_extracts/`.
5. **`mvs_v1_release/*.md`** — Laporan Kualitas Data & Rekonsiliasi 4 Basis (`KPI-A5 = 100,00%`), Catatan Teknis Kalibrasi & *Backtest* (`Precision +18,42 pp`), serta Kamus Tata Kelola Indikator.
6. **`tests/test_mvs_detect.py`** — **8 Unit & UI Tests (`pytest`)** yang memverifikasi seluruh invarian matematis, perisai PII pada unggahan CSV/Excel, dan alur UI lintas peran.

---

## 2. Cara Menjalankan Lokal & Tautan Live Fullscreen

```powershell
# 1. Menjalankan aplikasi dashboard MVS v1.0.0 di browser lokal (http://localhost:8501):
streamlit run streamlit_app.py

# 2. Menjalankan seluruh 8 pengujian otomatis MVS (pytest):
pytest "09_Working_PoC_Prototype\tests\test_mvs_detect.py" -v
```

- **Tautan Cloud Layar Penuh (Tanpa Top Bar):** Buka `https://aura-rmis.streamlit.app/?embed=true` (atau subdomain aktifmu + `?embed=true`) dan tekan **`⚡ MASUK KE AURA RMIS`** (PIN simulasi `2026` sudah terisi otomatis).

---

## 3. Naskah *Live Demo* 90 Detik Saat User Interview SANF (Versi AURA RMIS)

### Kalimat Pembuka Izin *Share Screen*:
> "Dalam presentasi studi kasus kemarin saya merancang pemisahan **Executive View** dan **Operational View** dengan pendekatan bertahap **DETECT → DIAGNOSE → PRIORITIZE**. Untuk membuktikan bahwa konsep tersebut benar-benar realistis dan siap dioperasikan, saya telah membangun prototipe web hidup yang saya beri nama **AURA RMIS**—singkatan dari ***Actionable Unified Risk Analytics***—lengkap dengan gerbang peran, *Row-Level Security* cabang, *read-only SQL views*, hingga fitur unggah ekstrak CSV/Excel berpelindung privasi otomatis. Apabila Bapak/Ibu berkenan, bolehkah saya *share screen* sekitar 90 detik?"

### Urutan Tunjuk di Layar (90 Detik):
1. **0–20 dtk (Gerbang Login AURA RMIS → Masuk ke `🏛️ Executive View`):**  
   Tunjukkan dua kartu persona di layar login (*Strategic Oversight* vs *Tactical Workbench*), lalu klik **`⚡ MASUK KE AURA RMIS`**. Sorot 5 kartu jembatan metrik (`DPD` Bruto, `Pokok OJK`, Sinyal Dini `WATCH` & `ACTION`, `NPF & Ref Stage 2`), grafik tren `3M Pooled`, dan panduan *Cara Membaca* di bawah grafik—tanpa membebani Direksi dengan tabel mikro.
2. **20–60 dtk (Ganti Instan di Sidebar ke `🛠️ Operational View` & `🔐 Cabang RLS`):**  
   Ubah *Peran Tampilan* di *sidebar* kiri ke **`🛠️ Operational View (Kantor Pusat)`**: tunjukkan **Peta Prioritas `3×3` (`P1–P4`)** dan **klik salah satu baris grup debitur `P1`** untuk memunculkan grafik rekam jejak keterlambatan 18 bulannya secara langsung. Lalu ubah sebentar ke **`🔐 Operational View (Cabang / RLS)`** untuk memperlihatkan bagaimana sistem langsung mengunci data hanya pada satu cabang (misalnya `KSKC-Balikpapan`).
3. **60–90 dtk (Klik Tab `📥 Tambah / Unggah Data Asli (CSV / Excel Studio)` & Paket Excel/Tableau):**  
   Klik Tab 3 untuk menunjukkan bahwa dashboard ini bukan gambar statis: analis dapat mengunduh template `.xlsx`/`.csv` dan mengunggah ekstrak bulanan Data Warehouse (dilengkapi *PII Auto-Shield* yang otomatis membuang kolom Nama/NPWP dan menyamarkan nomor kontrak dengan *SHA-256* secara *in-memory*), ditambah tombol unduh paket `.xlsx` 6-*sheet* dan `.twbx` Tableau di *sidebar*.
