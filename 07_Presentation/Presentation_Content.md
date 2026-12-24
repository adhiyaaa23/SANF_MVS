# Presentation Content — Konten Lengkap Slide Studi Kasus Final

**Perusahaan:** PT Surya Artha Nusantara Finance (SANF)  
**Topik:** *Improving Dashboards for Operational Decision-Making*  
**Judul Presentasi:** **Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF**  
**Kandidat:** Muhammad Ad'hiya Hartono — Program Studi Statistika, Universitas Brawijaya  
**Pilihan Posisi:** (1) Risk Management Information System Intern | (2) Data Analyst Intern  
**Struktur Slide:** `1 Cover` (di luar isi) + `6 Slide Isi` (Slide 1 s.d. Slide 6) + `1 Slide References` (di luar isi) = **Total 8 Slide**  

> **Keterangan Label Integritas Bukti pada Slide:**  
> `[VF]` = *Verified Fact* (fakta resmi SANF terverifikasi primer) | `[IE]` = *Industry/Regulatory/Academic Evidence* | `[PH]` = *Problem Hypothesis / Improvement Opportunity* (usulan/hipotesis yang perlu divalidasi internal di SANF).

---

## COVER — TITLE SLIDE *(Di Luar Batas 6 Slide Isi)*

- **Header Tag:** `CASE STUDY PRESENTATION | PT SURYA ARTHA NUSANTARA FINANCE (SANF)`
- **Judul Utama:**  
  **Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF**
- **Subjudul Topik & Solusi:**  
  *Case Study Topic: Improving Dashboards for Operational Decision-Making | Proposed Solution: Integrated Risk Monitoring & Action Prioritization Dashboard (DETECT → DIAGNOSE → PRIORITIZE)*
- **Baris Identitas Ringkas Cover *(tanpa duplikasi tabel profil panjang — detail perkenalan lengkap berada di Slide 1)*:**  
  `Presenter: Muhammad Ad'hiya Hartono  |  Function: Risk Management Information System (RMIS)  |  PT Surya Artha Nusantara Finance`

---

## SLIDE 1 — INTRODUCTION & BUSINESS CONTEXT *(Slide Isi 1/6)*

- **Pesan Utama (*Action Title*):**  
  **Karakteristik Pembiayaan Produktif B2B SANF Menuntut Dashboard RMIS yang Menjembatani Pengawasan Eksekutif dan Keputusan Operasional**
- **Kartu 1 — Profil Kandidat, Simulasi Peran, & Kontribusi Statistika:**
  - **Muhammad Ad'hiya Hartono** | S1 **Statistika**, Universitas Brawijaya *(Pelamar Posisi Intern)*.
  - **Pilihan Posisi:** (1) *Risk Management Information System Intern* | (2) *Data Analyst Intern*.
  - **Perspektif Studi Kasus:** Simulasi peran sebagai personel fungsi **RMIS SANF** dalam mengidentifikasi tantangan fungsi & mengusulkan penguatan dashboard operasional.
  - **Relevansi Statistika bagi RMIS:** Pengukuran peluang transisi tunggakan (*roll-rate*), analisis ketahanan kohort (*vintage*), kalibrasi ambang non-parametrik (persentil distribusi menceng), serta pengendalian validitas & rekonsiliasi metrik.
- **Kartu 2 — Model Bisnis & Portofolio Pembiayaan Produktif SANF `[VF]`:**
  - Perusahaan pembiayaan produktif B2B (*Astra Financial 60% – Marubeni Group 40%*) berfokus pada ekosistem alat berat, truk komersial, dan rantai pasok `[S-01]`.
  - **`100%` saldo pokok piutang basis OJK (`Rp7.813.276 juta`)** berupa pembiayaan investasi & modal kerja; dari piutang bruto **`Rp8.818.531 juta`** (FY2025): *Finance Lease* `82,40%`, *Consumer Financing* `13,93%`, *Factoring* `3,09%` (`+70,07% YoY`), dan Modal Usaha `0,59%` `[S-01, S-02]`.
  - Struktur organisasi ramping: **`231` karyawan** di Kantor Pusat Jakarta & **`17 KSKC` (`12 kota`)** mengelola eksposur bernilai tiket besar (*high-ticket B2B*) `[S-01, S-03]`.
- **Kartu 3 — Peran Strategis RMIS & Kebutuhan Dashboard Dua Level `[VF]` / `[IE]`:**
  - Unit *Operation Risk & Information System Management* (*Risk Management Division*) mengelola ***Risk Management Data Warehouse***, pembersihan & alur data, analisis pola statistik, serta dashboard **Tableau** (`SQL`, `Python`/`R`, `Excel`) `[S-01, S-03, S-05]`.
  - Mandat ganda SIMR (`POJK 42/2024` Pasal 15 & 17 `[S-16]`; JD RMIS `[S-05]`):
    - **Executive Level:** Memantau posisi *risk limit*, arah konsentrasi portofolio, dan kepatuhan komite/Direksi.
    - **Operational Level:** Mendeteksi pergeseran keterlambatan dini, menelusuri segmen/KSKC pemicu, dan memprioritaskan tinjauan akun.
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025 (Publ. Feb 2026, Data FY2025); `[S-02]` LK Auditan SANF 2025 (Publ. 20 Feb 2026, Data FY2024–2025); `[S-03]` Profil & Struktur Organisasi SANF (Data Sep 2026); `[S-05]` JD Resmi RMIS Analyst SANF (2026); `[S-16]` POJK 42/2024.

---

## SLIDE 2 — BACKGROUND & PROBLEM IDENTIFICATION *(Slide Isi 2/6)*

- **Pesan Utama (*Action Title*):**  
  **Dinamika Risiko Kredit SANF Bergerak pada Lapisan Pra-NPF di Tengah Momentum Pengembangan Management Dashboard Tahun 2026**
- **4 Bukti Kuantitatif & Kualitatif Utama (Sumber & Periode Data Terpisah):**
  1. **Konsentrasi Sektor B2B `[VF]`:** Dari piutang pembiayaan bruto **`Rp8,82 triliun`** (`+7,71% YoY`), **`59%`** berada di sektor **Pertambangan** (`45%` batu bara, `14%` non-batu bara) dan **`23%`** di **Transportasi & Logistik** (`[S-01]` Publ. Feb 2026, Data FY2025). *(Konteks lingkungan eksternal non-kausal `[IE]`: PDB Pertambangan nasional `-0,66%` FY2025 & `-0,94% c-to-c` 9M2026 `[S-12, S-13]`).*
  2. **Kenaikan Lapisan Tunggakan Dini / Pra-NPF `[VF]`:** Saldo pokok **`DPK` (`11–90 DPD` + kualitatif OJK) naik `+77,82% YoY`** (`Rp87.261 juta` → **`Rp155.167 juta`** atau `1,99%` pokok), seiring kenaikan piutang bruto **`1–30 DPD` `+44,93% YoY`** (`Rp260.471 juta` → **`Rp377.488 juta`**; pada *Finance Lease* `+80,73% YoY`) (`[S-02]` Publ. 20 Feb 2026, Data 31 Des 2024 vs 31 Des 2025). *(Referensi akuntansi terpisah: `Stage 2 PSAK 109` bruto `Rp241.365 juta`).*
  3. **Kontras Indikator *Lagging* `NPF` `[VF]` vs `[IE]`:** **`NPF Gross` SANF tetap sangat terjaga di `0,56%`** per akhir 2025 (`0,33%` FY2024 `[S-02]`), jauh di bawah **`NPF Gross` industri pembiayaan `2,94%`** per Oktober 2026 (`2,51%` Des 2025; `[S-09, S-11]` Publ. 2026) — menunjukkan bahwa ruang keputusan paling bernilai berada pada **fase pencegahan dini sebelum akun melewati 10, 30, atau 90 DPD**.
  4. **Kapabilitas Eksisting & Agenda TI 2026 `[VF]`:** SANF telah memiliki *Risk Management Data Warehouse*, Tableau, kontrol *Rule 96*, pantauan *first 6th/9th installment* & *Loan at Risk (LAR)*, serta menetapkan **Inisiatif TI #6 Tahun 2026**: *melanjutkan pengembangan management dashboard & monitoring tools sebagai alat bantu keputusan manajemen secara langsung* (`[S-01]` hlm. 154, 263–266; `[S-05]`).
- **Pemisahan Epistemik Tegas (Tanpa Asumsi Kelemahan & Tanpa Klaim Kausal Semu):**
  - **Fakta Perusahaan `[VF]`:** Pergerakan `1–30 DPD` & `DPK` FY2025, infrastruktur *Data Warehouse* + Tableau, serta agenda Inisiatif TI #6 2026.
  - **Bukti Industri & Regulasi `[IE]`:** Tren `NPF` industri `2,94%`, volatilitas PDB sektor *(tidak diklaim sebagai penyebab kenaikan DPK SANF)*, mandat deteksi dini `POJK 42/2024`, dan riset DSS dashboard `[S-27..S-29]`.
  - **Peluang Peningkatan & Hipotesis `[PH]`:** Tanpa mengasumsikan konfigurasi rinci *workbook* berjalan sebelum audit internal fungsi RMIS, fokus diarahkan pada **peluang penguatan kapabilitas pendukung keputusan operasional**, bukan mengklaim dashboard eksisting tidak efektif.
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025 (Publ. Feb 2026, Data FY2025 & Rencana 2026); `[S-02]` LK Auditan SANF 2025 (Publ. 20 Feb 2026, Data FY2024–2025); `[S-05]` JD RMIS SANF (2026); `[S-09, S-11]` OJK (Publ. 2026, Data Des 2025–Okt 2026); `[S-12, S-13]` BPS (Publ. Feb & Nov 2026, Data FY2025–9M2026).

---

## SLIDE 3 — PROBLEM FORMULATION & URGENCY *(Slide Isi 3/6)*

- **Pesan Utama (*Action Title*):**  
  **Merumuskan Peluang Penguatan Rantai Deteksi Dini, Penelusuran Penyebab, dan Prioritisasi Tinjauan Berbasis Peran pada Dashboard RMIS**
- **Alur Konseptual Visual:**  
  **`Business Context [VF/IE]`** *(Portofolio B2B Rp8,82T di 17 KSKC; kenaikan lapisan dini 1–30 DPD & DPK; Inisiatif TI #6 2026)*  
  **`→ Improvement Opportunity [PH / C-39]`** *(Integrasi sinyal peringatan dini, guided drill-down, & prioritisasi tinjauan sesuai peran di Tableau)*  
  **`→ Operational Decision Challenge [IE/PH]`** *(Mencegah jeda identifikasi akun berisiko pra-DPK/31 DPD & mengurangi olah ulang manual di luar dashboard)*
- **Problem Statement (`C-39`):**  
  Terdapat peluang peningkatan yang perlu divalidasi secara internal pada dashboard RMIS Tableau SANF untuk menghubungkan secara utuh **indikator peringatan dini risiko kredit & pita ambang pemantauan**, **jalur penelusuran penyebab terpandu (*guided drill-down*)**, serta **prioritisasi tinjauan akun dan visibilitas tindak lanjut** yang disesuaikan menurut peran pengguna eksekutif dan operasional.
- **Research Question:**  
  *Bagaimana merancang penguatan kapabilitas dashboard RMIS berbasis Tableau di SANF—melalui integrasi leading credit-risk indicators, guided drill-down, dan matriks prioritisasi tinjauan berbasis peran—agar mendukung kecepatan serta konsistensi keputusan operasional risiko kredit portofolio pembiayaan produktif dalam ruang lingkup fungsi RMIS SANF?*
- **Urgensi & Potensi Konsekuensi Operasional:**
  - **Urgensi:** (1) Titik intervensi paling efektif berada sebelum kontrak melewati `10 DPD` (*batas Lancar OJK*) dan `31 DPD` `[S-02, S-18]`; (2) Keselarasan langsung dengan Inisiatif TI #6 SANF 2026 `[S-01]`; (3) Kepatuhan SIMR & deteksi penyimpangan tepat waktu `POJK 42/2024` Pasal 15, 17, 20 `[S-16]`.
  - **Potensi Konsekuensi Bila Belum Terintegrasi `[IE]`:** Sinyal agregat berhenti sebagai pelaporan pasif, pengguna masih perlu mengekspor tabel mentah ke *spreadsheet* untuk mencari pemicu, dan urutan peninjauan akun besar menjadi kurang seragam lintas analis/KSKC `[S-27, S-28, S-29]`.
- **Batasan Ruang Lingkup Inisiatif Fungsi RMIS (*Scope Guardrails*):**
  - **In-Scope (Fokus Fungsi RMIS):** Risiko kredit pembiayaan produktif; akses *read-only* ke *Risk Management Data Warehouse* & *sandbox* Tableau; pemisahan ketat definisi `DPD`, `DPK`, `NPF`, dan referensi `Stage 2 PSAK 109`. *(Masalah alternatif bila audit fase awal menunjukkan kendala di hulu data: Standardisasi definisi & otomasi pemeriksaan kualitas data pra-dashboard).*
  - **Out-of-Scope:** Modifikasi *core system*, pembangunan sistem tiket *write-back*, penetapan *risk limit* resmi komite, dan keputusan kredit otomatis.
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025; `[S-02]` LK Auditan SANF 2025; `[S-05]` JD RMIS SANF; `[S-16]` POJK 42/2024; `[S-18]` POJK 35/2018 jo. POJK 46/2024; `[S-27]` Few (2006) & Shneiderman (1996); `[S-28]` Pauwels et al. (2009); `[S-29]` Yigitbasioglu & Velcu (2012).

---

## SLIDE 4 — ROOT CAUSE ANALYSIS *(Slide Isi 4/6)*

- **Pesan Utama (*Action Title*):**  
  **Analisis Fishbone dan 5 Whys Mengidentifikasi Tiga Hipotesis Akar Penyebab Utama pada Alur DETECT → DIAGNOSE → PRIORITIZE**
- **Ringkasan Kerangka Analisis (5 Kategori Fishbone → 2 Jalur *5 Whys* → 3 *Root Cause Hypotheses*):**
  - Evaluasi terstruktur atas 5 dimensi (*Data & Metrics*, *Information Design*, *Analytical Process*, *User & Workflow*, dan *Governance*) menyaring penyebab utama yang berada dalam jangkauan fungsi RMIS tanpa mengasumsikan seluruh kategori bermasalah:
  1. **`RCH-1` — *Early-Warning Indicator Specification* (Tahap `DETECT` | Status: Hipotesis `[PH]`, `C-40`):**  
     Spesifikasi metrik dan tampilan rutin berpotensi masih berfokus pada posisi saldo akhir periode (*static/lagging balance*), sehingga belum menstandarkan laju migrasi *roll-rate* `DPD` dini, kurva *vintage* angsuran ke-6/ke-9, penjembatan multi-basis (`DPD` kotor, `DPK/NPF` pokok OJK, referensi `Stage 2 PSAK 109`), serta pita ambang peringatan mikro (*Watch/Action*).
  2. **`RCH-2` — *Analytical Data Model and Guided Drill-Down* (Tahap `DIAGNOSE` & Peran | Status: Hipotesis `[PH]`, `C-41`):**  
     Model sumber data analitik dan tata letak halaman Tableau berpotensi masih berorientasi laporan agregat (*report-centric*), sehingga atribut penggerak risiko (*skema, sektor, KSKC, kohort, kelas Rule 96, grup/payor, kategori objek*) belum terhubung dalam jalur *guided drill-down* yang memisahkan tampilan **Eksekutif** dari meja kerja **Operasional**.
  3. **`RCH-3` — *Account Prioritization and Follow-Up Visibility* (Tahap `PRIORITIZE` | Status: Hipotesis `[PH]`, `C-42`):**  
     Dashboard pemantauan berpotensi belum menanamkan aturan pengurutan prioritas tinjauan multi-dimensi (kombinasi sinyal pergeseran `DPD` dini dan materialitas eksposur pokok grup) beserta pembacaan *read-only* atas status pemantauan *watchlist/LAR*, sehingga penyusunan daftar kerja masih dilakukan terpisah.
- **Rencana Validasi Internal Fungsi RMIS (Fase Awal Minggu 1–2):**
  - Ketiga `RCH` **belum diklaim terbukti** dan wajib diuji oleh fungsi RMIS melalui: (1) audit *workbook* Tableau berjalan, (2) pemeriksaan skema & kelengkapan atribut di *Risk Management Data Warehouse*, serta (3) penyelarasan pimpinan/pemilik proses & uji tugas (*task walkthrough*) bersama perwakilan pengguna lintas unit (dengan akses *least-privilege read-only* & data tersamarkan).
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025 (hlm. 152–154, 234, 263–266); `[S-02]` LK Auditan SANF 2025; `[S-05]` JD RMIS SANF; `[S-16]` POJK 42/2024; `[S-17]` POJK 4/2021; `[S-26]` Pipino et al. (2002); `[S-27]` Shneiderman (1996); `[S-29]` Yigitbasioglu & Velcu (2012); `[S-30]` Khatri & Brown (2010).

---

## SLIDE 5 — PROPOSED SOLUTION & ALTERNATIVES *(Slide Isi 5/6 — Slide Inti)*

- **Pesan Utama (*Action Title*):**  
  **Solusi Utama: Integrated Risk Monitoring & Action Prioritization Dashboard dengan Pendekatan Modular DETECT → DIAGNOSE → PRIORITIZE**
- **Arsitektur Tiga Modul Bertahap (di atas *Risk Management Data Warehouse* & Tableau *Read-Only*):**
  1. **`DETECT` — *Minimum Viable Solution (MVS) Mandiri* (Menjawab `RCH-1`):**
     - **Roll-Rate Monitoring:** Peluang transisi antar-*bucket* `DPD` (`0`, `1–10`, `11–30`, `31–60`, `61–90`, `>90`, *Lunas*) berpenyebut eksposur periode asal $E_k(t)$ yang seragam (disajikan versi saldo & jumlah kontrak).
     - **Early-Warning & Jembatan Basis:** Arus tunggakan baru (`0 → 1–10 DPD`) dan pemisahan label `DPD` bruto, perkiraan `DPK`/`NPF` pokok OJK, serta referensi resmi `Stage 2 PSAK 109`.
     - **Conditional Vintage Analysis:** Kurva keterlambatan kumulatif tonggak angsuran ke-6 & ke-9 (versi jumlah kontrak & pokok awal $E_{k,0}$) **khusus skema bertenor $\ge 9$ bulan** (*Finance Lease*, Modal Usaha, Konsumen memadai); ***Factoring* (`1–6 bulan`) dikecualikan** dan dipantau lewat umur jatuh tempo faktur.
     - **Watch / Action Indicators:** Pita rujukan persentil historis non-parametrik sebagai pelengkap *Official Risk Limit*.
  2. **`DIAGNOSE` — *Tahap Lanjutan 1 Pasca-Gerbang Data* (Menjawab `RCH-2`):**
     - **Guided Drill-Down & Risk Segmentation:** Penelusuran `Portofolio → Skema/Sektor/KSKC → Kohort & Kelas Rule 96 → Grup/Kontrak Tersamarkan`.
     - **Analisis Sumber Perubahan:** Dekomposisi kontribusi perubahan indikator secara deskriptif (tanpa inferensi kausal makro).
     - **Dua Persona Tampilan:** **Executive View** (ringkas, kepatuhan limit & konsentrasi) vs. **Operational View** (penelusuran kerja sesuai *Row-Level Security* wilayah).
  3. **`PRIORITIZE` — *Tahap Lanjutan 2 Pasca-Gerbang Validasi* (Menjawab `RCH-3`):**
     - **Matriks Aturan 3×3 (*Sinyal Risiko × Eksposur Grup*):** Sinyal `S1 (1–10 DPD)`, `S2 (11–30 DPD)`, `S3 (31–90 DPD)` disilangkan dengan kuantil eksposur grup debitur (`E1 <P50`, `E2 P50–P80`, `E3 >=P80` untuk sampel grup aktif $n \ge 30$; *fallback* pita nominal tetap bila $n < 30$) → menghasilkan urutan tinjauan **`P1–P4`** yang 100% transparan tanpa bobot arbitrer dan tanpa *machine learning*.
     - **Follow-Up Visibility:** Pembacaan *read-only* status pantauan *LAR/watchlist* bila tersedia di *Data Warehouse*.
- **Perbandingan Singkat Alternatif Solusi (*Weighted Scoring* Skala 1–5):**
  - **Alternatif A — *Early-Warning Dashboard Enhancement* (Skor `3,95`):** Kelayakan teknis tertinggi (`5/5`), namun hanya menjawab `RCH-1` (berisiko berhenti sebagai sinyal pasif).
  - **Alternatif B — *Guided Risk Diagnosis Dashboard* (Skor `3,30`):** Konsisten terendah; penelusuran reaktif tanpa pemicu dini & tanpa urutan prioritas.
  - **Alternatif C — *Integrated Risk Monitoring & Action Prioritization* (Skor `4,00` — Terpilih):** Satu-satunya yang menutup rantai penuh `RCH-1..3`; dieksekusi dengan ***A-First Gating*** sehingga Tahap 1 mengamankan hasil Alternatif A (`DETECT` MVS) secara utuh sebelum membuka `DIAGNOSE` dan `PRIORITIZE`.
- **Mockup Konseptual & Lima Pagar Batasan Wajib:**
  - Disertai panel visual konseptual bertanda jelas: **`Illustrative Dashboard — Synthetic Data`** *(bukan dashboard aktual SANF)*.
  - **Pagar Tata Kelola:** (1) `DETECT` adalah MVS mandiri; (2) `DIAGNOSE` & `PRIORITIZE` adalah tahap lanjutan bergerbang kesiapan data & persetujuan pemilik proses/pimpinan RMIS; (3) Matriks 3×3 adalah heuristik bantu, **bukan kebijakan resmi SANF**; (4) **Tidak ada *automated credit decision***; (5) Keputusan kredit & tindak lanjut aktual tetap wewenang pejabat SANF yang berwenang.
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025; `[S-02]` LK Auditan SANF 2025 (Cat. 2c, 5–8, 32a); `[S-05]` JD RMIS SANF; `[S-16]` POJK 42/2024; `[S-18]` POJK 35/2018 Pasal 92; `[S-27]` Few (2006) & Shneiderman (1996); `[S-29]` Yigitbasioglu & Velcu (2012).

---

## SLIDE 6 — IMPLEMENTATION, KPI & RISK MITIGATION *(Slide Isi 6/6)*

- **Pesan Utama (*Action Title*):**  
  **Roadmap Bergerbang 3–6 Bulan, Empat KPI Analitik Konsisten, dan Mitigasi Risiko Menjamin Kelayakan Implementasi RMIS**
- **A. Implementation Roadmap Fungsi RMIS (3–6 Bulan, Read-Only Sandbox):**
  - **Jalur 3 Bulan (`12 Minggu` — Fokus MVS Mandiri):** *Baseline Audit* (Mgg 1–2) → *Data Prep & Masking* (Mgg 3–4) → **`DETECT` Development [MVS]** (Mgg 5–8) → *Testing* (Mgg 9–10) → *Documentation & Operational Handover* (Mgg 11–12).
  - **Jalur 6 Bulan (`24 Minggu` — Cakupan Penuh Bergerbang):** Pasca-MVS `DETECT` (Mgg 8) → **Decision Gate 1** *(kesiapan atribut kontrak & persetujuan pemilik proses/pimpinan RMIS)* → **`DIAGNOSE`** (Mgg 9–13) → **Decision Gate 2** *(validitas sinyal & persetujuan aturan matriks)* → **`PRIORITIZE`** (Mgg 14–17) → *Testing & Evaluation* (Mgg 18–21) → *Operational Rollout & Handover* (Mgg 22–24). *(Dilengkapi fallback agregat segmen/proksi MOB/data sintetis).*
- **B. Empat KPI Evaluasi Utama (+ Indikator Lanjutan; *Zero Fabricated Baselines*):**
  1. **Alert Precision (`KPI-A1`):** $\frac{TP}{TP+FP}\times 100\%$ — ketepatan sinyal peringatan dini terhadap kejadian pemburukan operasional.
  2. **Exposure-Weighted Recall (`KPI-A2`):** $\frac{\sum (w_e\cdot TP_e)}{\sum (w_e\cdot TP_e)+\sum (w_e\cdot FN_e)}\times 100\%$ — cakupan bobot *Outstanding Principal* pra-kejadian berbasis episode tunggal (dipantau bersama *Count-Based Recall* $\frac{TP}{TP+FN}\times 100\%$).
  3. **Median Lead Time (`KPI-A4`):** $\operatorname{Median}_{e\in TP}(t_{\text{event,op},e}-t_{\text{alert},e})$ — jeda waktu peringatan mendahului ambang operasional `DPD >= 31 hari` *(terpisah dari klasifikasi akuntansi `Stage 2 PSAK 109`)*.
  4. **Roll-Rate Monitoring Consistency (`KPI-A5`):** `%` sel dengan *Relative Reconciliation Error* $\text{RRE}_{i,m} \le 0{,}01\%$ terhadap saldo *Data Warehouse* (termasuk aturan saldo nol) & jumlah baris `100% ± 0,01%` (target `100%`).
  - *Indikator Pengembangan Lanjutan:* *Task Completion Rate/Time*, *Drill-Down Success*, *User Satisfaction (SUS)*, *Time to Identify P1*, *Prioritization Consistency* (*Exact*, *Adjacent*, *P1 Agreement*, & $\kappa_w$), serta *Follow-Up Visibility*. *(Seluruh baseline dikumpulkan saat audit/backtest prototipe).*
- **C. Risiko Utama & Mitigasi *(Estimasi Proyek Studi Kasus)*:**
  - **Data Quality:** *SQL profiling* `% completeness`, pemisahan ketat basis `DPD`/`DPK`/`NPF`/referensi `Stage 2`, dan validasi otomatis `KPI-A5`.
  - **False Positive / False Negative:** Pita dua tingkat (*Watch/Action*), evaluasi berpasangan *Precision–Weighted Recall*, ukuran sel minimum, & penyandingan dengan daftar *LAR* resmi.
  - **Threshold Miscalibration:** Penangguhan persentil bila histori $<12$ bulan, syarat sampel kuantil eksposur $n \ge 30$, & label *"Rujukan Analitik — Bukan Limit Resmi"*.
  - **Data Privacy:** Akses *least-privilege read-only*, `masked_id`, RLS per KSKC, kepatuhan `ISO 27001:2022`/DLP/`POJK 4/2021`, & 100% data sintetis untuk dokumentasi eksternal.
  - **User Adoption (& Scope Creep):** Ko-desain bersama pengguna sejak Minggu 1–2, pemisahan *Executive vs Operational View*, & disiplin penguncian MVS lewat *Decision Gates*.
- **D. Expected Impact bagi Fungsi RMIS & Keputusan Operasional SANF *(Potensi Manfaat Fungsional untuk Diuji)*:**
  - Memperkuat kapabilitas fungsi RMIS dalam menyajikan informasi risiko kredit dini secara terstruktur & konsisten lintas basis pelaporan; perubahan laju *roll-rate* dan kohort lebih cepat dikenali; penelusuran sumber risiko lebih sistematis bagi analis & KSKC; prioritas tinjauan akun lebih transparan; mendukung keputusan operasional perusahaan secara tepat waktu.
- **Sitasi Bawah Slide:** `[S-01]` AR-SR SANF 2025; `[S-16]` POJK 42/2024 (Ps. 15–17, 20–21, 26); `[S-17]` POJK 4/2021 & SEOJK 22/2021; `[S-26]` Pipino et al. (2002); `[S-29]` Yigitbasioglu & Velcu (2012); `[S-30]` Khatri & Brown (2010).

---

## REFERENCES SLIDE *(Di Luar Batas 6 Slide Isi — Slide 8)*

Menampilkan daftar lengkap 16 referensi terverifikasi dari `bibliography.md` yang digunakan pada slide (`[S-01]`, `[S-02]`, `[S-03]`, `[S-05]`, `[S-09]`, `[S-11]`, `[S-12]`, `[S-13]`, `[S-16]`, `[S-17]`, `[S-18]`, `[S-26]`, `[S-27]`, `[S-28]`, `[S-29]`, `[S-30]`) lengkap dengan tahun publikasi, periode data, judul dokumen, dan URL/DOI resmi sebagaimana dirinci pada `07_Presentation/References.md`.
