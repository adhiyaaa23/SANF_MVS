# Catatan Teknis Kalibrasi Persentil & Evaluasi Backtest Historis — MVS `DETECT` v1.0.0

**Deliverable Tahap 3 & Tahap 6 (`Implementation_Roadmap.md`):** *Threshold Calibration Sensitivity & Analytical KPI Backtesting*  
**Disclaimer:** Seluruh angka di bawah dihitung secara terprogram pada *Synthetic Data Warehouse* untuk memvalidasi kelayakan penuh MVS `DETECT` sebelum dihubungkan ke tabel internal SANF.

---

## 1. Perbandingan Hasil Backtesting MVS `DETECT` vs. Aturan Naif (*Baseline*)

| Kode KPI | Indikator Evaluasi (`KPI_Framework.md v1.1`) | Aturan Naif (*Flag Semua 1–30 DPD*) | **MVS `DETECT` v1.0.0** | Selisih / Evaluasi |
|---|---|---:|---:|---|
| **`KPI-A1`** | *Alert Precision* (`TP / (TP + FP)`) | `15.55%` | **`33.96%`** | **`+18.42 pp`** *(melampaui target kenaikan >= +10 pp)* |
| **`KPI-A2a`** | *Exposure-Weighted Recall* (Episode Tunggal, Bobot Pokok $w_e$) | — | **`64.83%`** | Menangkap materialitas pokok lebih tinggi dr *count recall* |
| **`KPI-A2b`** | *Count-Based Recall* (Episode Tunggal `TP / (TP + FN)`) | — | **`64.29%`** | `28` episode transisi pertama ke `DPD >= 31 hari` |
| **`KPI-A3`** | *False Alarm Rate* (`FP / (FP + TN)`) | `3.55%` | **`0.62%`** | Beban alarm palsu ditekan drastis (`<= 15%`) |
| **`KPI-A4`** | *Median Lead Time* (Menuju `DPD >= 31 Hari` Operasional) | — | **`1.0 Bulan` (`~30 Hari`)** | Memberi ruang intervensi >= 1 siklus angsuran penuh |
| **`KPI-A5`** | *Roll-Rate Monitoring Consistency* (`RRE <= 0,01%`) | — | **`100.00%`** | `100%` sel lolos rekonsiliasi saldo & identitas baris |

---

## 2. Uji Sensitivitas Multi-Jendela Pita Ambang Persentil (*Analytical Reference Bands*)

| indicator | calibration_basis | baseline_12m_P70_watch | baseline_12m_P75_watch_primary | baseline_12m_P85_action | baseline_12m_P90_action_primary | full_window_P75_watch | full_window_P90_action | latest_observed_pct | latest_signal_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| new_delinq_0_to_1_10_pct | 1M_SINGLE (n>=400/bln) | 3.32 | 3.42 | 3.67 | 3.87 | 3.38 | 3.8 | 3.73 | WATCH (P75–<P90) |
| roll_1_10_to_11_30_pct | 3M_POOLED (n>=5 Guard) | 20.5 | 21.21 | 23.53 | 24.77 | 20.7 | 23.64 | 12.47 | NORMAL (<P75) |
| roll_11_30_to_31_60_pct | 3M_POOLED (n>=5 Guard) | 40.64 | 41.02 | 42.77 | 46.12 | 44.37 | 52.78 | 56.31 | ACTION (>=P90) |

> **Pagar Tata Kelola:** Seluruh pita `P75 (Watch)` dan `P90 (Action)` di atas berstatus **`[Analytical Reference Band — Internal RMIS Aid]`** dan wajib ditampilkan berdampingan dengan **`[Official Policy Limit]`** dari Komite Manajemen Risiko.
