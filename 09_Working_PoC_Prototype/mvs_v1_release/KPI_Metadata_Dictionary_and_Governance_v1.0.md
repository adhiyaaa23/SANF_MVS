# Kamus Metadata KPI/KRI, Tata Kelola Rilis, & Daftar Periksa Serah Terima — MVS `DETECT` v1.0.0

**Deliverable Tahap 7 (`Implementation_Roadmap.md` & `Dashboard_Governance.md`):** *Documentation, Metadata Dictionary, Version Control Change Log, & Stage Gate 1 Readiness Checklist*  
**Versi Rilis:** `v1.0.0 — Standalone DETECT Minimum Viable Solution`  
**Status Data Lingkungan Pengembangan:** `100% Synthetic Data Sandbox` (`RMIS_Sandbox_PoC`, akses murni *Read-Only*, `0%` PII nasabah)  

---

## 1. Mengapa Rilis `v1.0.0` Ini Memenuhi Syarat Penuh *Minimum Viable Solution* (MVS)?

Sesuai komitmen pada *Implementation Roadmap* (Jalur 3 Bulan / 12 Minggu), rilis **MVS `v1.0.0` (`DETECT`)** ini berdiri sendiri (*standalone*) tanpa ketergantungan pada terbukanya atribut mikro `DIAGNOSE` maupun log `PRIORITIZE`:
1. **Hanya Membutuhkan Tabel Snapshot Umur Piutang Dasar:** Seluruh perhitungan bekerja di atas tabel `fact_contract_monthly_snapshot` dan master tenor skema pembiayaan secara **100% *read-only***.
2. **Menyelesaikan Masalah Inti `RCH-1` Secara Tuntas:** Menghilangkan kebingungan empat basis angka (`DPD` Bruto vs `Lancar/DPK/NPF` Pokok OJK vs referensi `Stage 2 PSAK 109`), menyajikan laju migrasi *Roll-Rate* `1M` & `3M Bergulir` berpenyebut saldo asal $E_k(t)$ yang konsisten `100%` beserta selang kepercayaan **95% Wilson & Bootstrap**, memisahkan kurva *Conditional Vintage* MOB-6/MOB-9 dari *Factoring* (`1–6 bulan`), serta memberikan penanda pita persentil *Watch (P75)* dan *Action (P90)* yang telah diuji *backtesting* (`Precision +18,42 pp` di atas aturan naif, `FAR 0,62%`, `KPI-A5 = 100,00%`).
3. **Dilengkapi Mode Fallback Operasional Hidup:** Apabila pada saat dihubungkan ke *Data Warehouse* aktual ditemukan riwayat *snapshot* `< 12 bulan` atau pembatasan baris kontrak, rilis `v1.0.0` ini sudah menyertakan mode **Aggregate Net Balance Flow & Cross-KSKC Median Benchmark (*Mode Pemantauan Awal*)** yang dapat diaktifkan dalam satu klik.

---

## 2. Kamus Metadata Indikator MVS `DETECT` (`v1.0.0`)

| Kode KRI | Nama Indikator di Layar | Rumus & Basis Saldo | Sumber View SQL | Status Ambang Batas | Usulan *Business Metric Owner* | *Technical RMIS Steward* |
|---|---|---|---|---|---|---|
| **`KRI-D1`** | *New Delinquency Flow* (`0 → 1–10 DPD`) | $\frac{\sum_{k \in B_0(t), k \in B_{1-10}(t+1)} E_k(t)}{\sum_{k \in B_0(t)} E_k(t)}$ (Basis Pokok Asal $t$ & Jumlah Kontrak $n$) | `vw_detect_roll_rate` | `[Analytical Reference Band: P75 Watch / P90 Action]` | *Enterprise Risk & Business Process Management* | *Operation Risk & Information System Management* (RMIS) |
| **`KRI-D2`** | *Early DPK Migration* (`1–10 → 11–30 DPD`) | Proporsi saldo pokok asal `1–10 DPD` (*Lancar* OJK) yang melewati batas hari ke-11 masuk `DPK` pada $t+1$ | `vw_detect_roll_rate` | `[Analytical Reference Band: P75 Watch / P90 Action]` | *Enterprise Risk & Credit Risk* | RMIS Steward |
| **`KRI-D3`** | *Operational Deterioration Roll-Rate* (`11–30 → 31–60 DPD`) | Proporsi saldo pokok asal `11–30 DPD` yang menembus ambang operasional `DPD >= 31 hari` pada $t+1$ | `vw_detect_roll_rate` | `[Analytical Reference Band: P75 Watch / P90 Action]` | *Enterprise Risk & Operation* | RMIS Steward |
| **`KRI-D4`** | *Conditional Vintage MOB-6 & MOB-9* (`Ever >= 11 DPD`) | $\frac{\sum_{k \in C_v} E_{k,0}\mathbb{1}[\max_{u \le m}\text{DPD}_k(u) \ge 11]}{\sum_{k \in C_v} E_{k,0}}$ (**Tenor $\ge 9$ bln; *Factoring* dikecualikan**) | `vw_detect_conditional_vintage` | Pembanding median kohort historis matang | *Credit & Risk Management* | RMIS Steward |
| **`KRI-D5`** | *Factoring Past-Due Invoice & Payor Concentration* | Saldo pokok faktur lewat jatuh tempo (`1–10`, `11–30`, `>=31 hari`) per *Payor* tersamarkan | `vw_detect_factoring_aging` | Pemantauan konsentrasi *Payor* rantai pasok | *Productive Financing / Risk Management* | RMIS Steward |
| **`KRI-D6`** | *Metric Basis Bridge* (`DPD` / `DPK` / `NPF` / Ref. `Stage 2`) | Rekonsiliasi paralel Piutang Bruto vs *Outstanding Principal* OJK vs Referensi `Stage 2 PSAK 109` | `vw_metric_basis_bridge` | `[Official Policy Limit: NPF Net OJK <= 5,00%]` | Direksi & *Risk Management Committee* | RMIS & *Finance/Accounting* |

---

## 3. Catatan Perubahan Versi (*Semantic Change Log*)

| Versi | Tanggal | Status Lingkungan | Ringkasan Komponen Rilis | Pembuat | Status Persetujuan |
|---|---|---|---|---|---|
| **`v1.0.0`** | `2026-12-18` | `RMIS_Sandbox_PoC` *(100% Synthetic Data)* | Rilis lengkap **Standalone `DETECT` MVS**: 5 *Read-Only SQL Views*, *Data Quality & Basis Reconciliation Gate* (`KPI-A5 = 100%`), *Dual Roll-Rate* `1M` & `3M` + `95% CI` (*Wilson & Bootstrap*), *Conditional Vintage* non-factoring, *Factoring Payor Monitor*, Mode *Fallback*, *Excel Management Pack* (`.xlsx`), *Tableau Workbook* (`.twb`/`.twbx`), aplikasi *Streamlit*, dan *unit test* otomatis. | Fungsi RMIS (PoC Kandidat) | Siap ditinjau pada *Stage Gate 1* |

---

## 4. Daftar Periksa Keputusan *Stage Gate 1* (Syarat Membuka `v2.0 DIAGNOSE` & `v3.0 PRIORITIZE`)

- [x] **Kriteria MVS 1:** Modul `DETECT` berjalan mandiri tanpa bergantung pada tabel/modul `DIAGNOSE` dan `PRIORITIZE`.
- [x] **Kriteria MVS 2:** Seluruh baris matriks *roll-rate* memenuhi identitas `100,00% ± 0,01%` dan `Relative Reconciliation Error <= 0,01%` (`KPI-A5 = 100,00%`).
- [x] **Kriteria MVS 3:** Kontrak *Anjak Piutang / Factoring* (`1–6 bulan`) terverifikasi `0` baris bocor ke dalam perhitungan *Vintage* MOB-6/MOB-9.
- [x] **Kriteria MVS 4:** `0%` kolom identitas langsung nasabah terekspos; seluruh pengenal tersamarkan dan tanpa keputusan kredit otomatis.
- [ ] **Keputusan Pemilik Proses Internal SANF (Saat Implementasi Aktual):** Konfirmasi ketersediaan kunci penggabungan atribut mikro (`Rule 96`, grup/*payor*, kategori unit) di *Risk Management Data Warehouse* untuk membuka pengembangan `v2.0 DIAGNOSE`.
