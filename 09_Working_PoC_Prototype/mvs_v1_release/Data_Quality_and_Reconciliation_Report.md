# Laporan Profil Kualitas Data & Rekonsiliasi Multi-Basis — MVS `DETECT` v1.0.0

**Deliverable Tahap 2 (`Implementation_Roadmap.md`):** *Data Preparation, Data Quality Gate (Pipino et al., 2002), & Basis Reconciliation*  
**Status Data:** `100% Synthetic RMIS Data Warehouse` (`6,820` baris *snapshot*, `535` kontrak, `165` grup korporasi)  
**Posisi Cut-Off Terakhir:** `2026-06-30`  

---

## 1. Hasil Gerbang Kualitas Data & Privasi Otomatis (*Schema, Completeness & Privacy Gate*)

| Pemeriksaan Kontrol Kualitas (`Dashboard_Governance.md` §2.3) | Hasil Observasi | Ambang Lulus | Status |
|---|---:|---:|---|
| Duplikasi Kunci `(snapshot_date, masked_contract_id)` | `0` baris | `0` baris | **LULUS** |
| Duplikasi Kunci Master `masked_contract_id` | `0` baris | `0` baris | **LULUS** |
| Nilai Negatif / Tidak Valid pada `DPD` atau Saldo Piutang | `0` baris | `0` baris | **LULUS** |
| Paparan Kolom Identitas Langsung Nasabah (Nama / NPWP / NIK) | `0` kolom | `0` kolom | **LULUS (`0%` PII)** |
| Kebocoran Skema *Factoring* (`1–6 bulan`) pada View *Vintage* MOB-6/9 | `0` baris | `0` baris | **LULUS** |
| **`KPI-A5` — *Roll-Rate Monitoring Consistency* (`RRE <= 0,01%` & Baris `100%`)** | **`100.00%`** (`Max RRE = 0.000000%`) | `100,00%` | **LULUS** |

---

## 2. Tabel Rekonsiliasi Empat Konsep Risiko Kredit (`2026-06-30`)

| Basis Pengukuran & Konsep (`C-38`) | Saldo Teragregasi (Rp Juta) | Porsi thd Basisnya | Aturan Perlakuan pada MVS `DETECT` |
|---|---:|---:|---|
| **Total Piutang Pembiayaan Bruto (Basis Umur `DPD`)** | **`Rp8,804,280.21`** | `100,00%` Bruto | Penyebut tabel analisis umur `DPD` laporan keuangan. |
| — Umur `0 DPD` (*Current* — Bruto) | `Rp8,118,717.00` | `92.21%` Bruto | Populasi asal indikator arus tunggakan baru (`0 → 1–10 DPD`). |
| — Umur `1–30 DPD` (Bruto) | `Rp412,770.42` | `4.69%` Bruto | Mencakup `1–10 DPD` (masih Lancar OJK) + `11–30 DPD` (awal DPK). |
| — Umur `31–90 DPD` (Bruto) | `Rp208,970.96` | `2.37%` Bruto | Ambang kejadian pemburukan operasional (`DPD >= 31 hari`). |
| — Umur `>90 DPD` (Bruto) | `Rp63,821.83` | `0.72%` Bruto | Tunggakan lanjut kontraktual. |
| **Total *Outstanding Principal* (Basis Kolektibilitas OJK)** | **`Rp7,973,724.97`** | `100,00%` Pokok | Penyebut rasio `Lancar`, `DPK`, dan `NPF Gross` (`POJK 35/2018`). |
| — Kolektibilitas *Lancar* (`0–10 DPD` Pokok) | `Rp7,690,301.69` | `96.45%` Pokok | Keterlambatan `1–10 hari` masih berstatus *Lancar* di OJK. |
| — Perkiraan `DPK` Berbasis DPD (`11–90 DPD` Pokok) | `Rp222,945.58` | `2.80%` Pokok | Diberi label *"Perkiraan Berbasis DPD"* (di luar kualitatif Ps. 93). |
| — `NPF Gross` (`>90 DPD` Pokok) | `Rp60,477.70` | `0.76%` Pokok | Indikator *lagging* pembanding *Official Risk Limit*. |
| **Referensi `Stage 2 PSAK 109` (Basis Bruto — *Read-Only*)** | **`Rp335,281.44`** | `3.81%` Bruto | **Tidak disamakan dengan `31–90 DPD` (`Rp208,970.96`)** karena memuat *SICR* kualitatif & masa pantau restrukturisasi. |
