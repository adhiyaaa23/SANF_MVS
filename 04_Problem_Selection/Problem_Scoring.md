# Evaluasi Enam Kandidat Permasalahan (*Weighted Scoring*) — Checkpoint 2

**Tahap:** Checkpoint 2 — *Problem Selection* (Bagian 2: Evaluasi Enam Kandidat)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Topik:** *Improving Dashboards for Operational Decision-Making*  
**Tanggal Penyusunan:** 11 Desember 2026  

> **Penegasan Metodologis (`MASTER_PROMPT_SANF_ANTIGRAVITY.md` Bagian 6 Tahap 3):**  
> *Weighted scoring* adalah **alat bantu pengambilan keputusan terstruktur untuk membandingkan kelayakan relatif antar-kandidat secara transparan, bukan fakta objektif absolut**. Kekurangan bukti empiris mengenai kondisi internal dashboard aktual SANF **tidak** ditutupi dengan pemberian skor tinggi pada kriteria lain, melainkan dinyatakan secara jujur melalui pembatasan skor pada kriteria *Kekuatan Bukti* dan diuji ketahanannya melalui analisis sensitivitas bobot.

---

## 1. Kerangka Pembobotan dan Rubrik Penilaian Tiga-Lapis Bukti

### 1.1 Bobot Kriteria Evaluasi
Sesuai ketentuan evaluasi Tahap 3, digunakan enam kriteria dengan total bobot **100%**:

| No | Kriteria Evaluasi | Bobot | Alasan Penetapan Bobot dalam Konteks Studi Kasus Rekrutmen RMIS Intern |
|---:|---|---:|---|
| 1 | **Relevansi dengan topik dan posisi** | **25%** | Bobot tertinggi karena solusi harus menjawab langsung topik *"Improving Dashboards for Operational Decision-Making"* sekaligus berada tepat di mandat fungsi **RMIS** (`Operation Risk & Information System Management`) dan kompetensi mahasiswa **Statistika**. |
| 2 | **Dampak terhadap keputusan operasional** | **20%** | Menilai seberapa langsung penanganan masalah tersebut membantu kecepatan, ketajaman prioritas, dan kualitas keputusan operasional (pemantauan risiko kredit, penanganan akun DPK/overdue di 17 KSKC, dan alokasi perhatian manajemen). |
| 3 | **Urgensi** | **15%** | Menilai ketepatan momentum masalah terhadap dinamika portofolio SANF 2025–2026, Rencana Pengembangan TI SANF 2026, serta pengetatan rezim pengawasan & SIMR OJK (`POJK 42/2024`, `PADK 45/2025`, `POJK 20–21/2026`). |
| 4 | **Kekuatan bukti** | **15%** | Menjaga kejujuran epistemik dengan memisahkan secara ketat: **(Lapis 1)** bukti kondisi bisnis SANF, **(Lapis 2)** bukti kebutuhan peningkatan sistem informasi di SANF, dan **(Lapis 3)** bukti kelemahan pada dashboard aktual SANF. |
| 5 | **Kelayakan implementasi intern** | **15%** | Memastikan ruang lingkup realistis dikerjakan oleh seorang intern (durasi magang 3–6 bulan) menggunakan tumpukan alat resmi RMIS (`Tableau`, `SQL`, `Excel`, `R`/`Python`) tanpa ketergantungan berlebih pada perombakan *core system* produksi. |
| 6 | **Kemudahan pengukuran keberhasilan** | **10%** | Memastikan perbaikan dapat dievaluasi secara objektif dengan indikator keberhasilan (KPI) yang rumusnya jelas dan *baseline*-nya mudah diukur di awal proyek. |
| | **Total** | **100%** | |

### 1.2 Aturan Khusus Penilaian Kriteria "Kekuatan Bukti" (Pemisahan 3 Lapis Bukti)
Agar tidak terjadi inflasi skor berbasis statistik industri atau rasio keuangan semata, penilaian kriteria **Kekuatan Bukti (skala 1–5)** dikunci pada matriks tiga lapis berikut:

- **Lapis 1 — Bukti Kondisi Bisnis SANF (`[VF]`):** Fakta portofolio, konsentrasi segmen (`59%` pertambangan), pergerakan umur tunggakan (`1–30 DPD` `+44,93% YoY`), lonjakan saldo pokok `DPK` (`+77,82% YoY`), kenaikan saldo *Stage 2 PSAK 109 (eks PSAK 71)*, ekspansi skema baru (*Factoring* & Modal Usaha), serta jaringan `17 KSKC`.
- **Lapis 2 — Bukti Kebutuhan Peningkatan Sistem Informasi di SANF (`[VF]`):** Pernyataan eksplisit dalam dokumen resmi perusahaan mengenai arah pengembangan sistem informasi/dashboard (seperti Inisiatif TI #6 Tahun 2026 pada `S-01` hlm. 154, ruang lingkup monitoring pada `S-01` hlm. 264–266, dan mandat teknis pembuatan dashboard Tableau eksekutif & operasional pada JD *RMIS Analyst* `S-05`).
- **Lapis 3 — Bukti Kelemahan pada Dashboard Aktual SANF (`[VF]` vs `[PH]`):** Bukti langsung atas cacat/kekurangan spesifik pada antarmuka *workbook* Tableau atau tabel *Data Warehouse* internal SANF saat ini.

**Konsekuensi Skala Skor Kekuatan Bukti:**
- **Skor `5`:** Terbukti primer pada Lapis 1, Lapis 2, **dan** Lapis 3. *(Mustahil dicapai oleh kandidat mana pun dari data publik karena artefak internal Tableau SANF tertutup bagi publik).*
- **Skor `4`:** Terbukti primer kuat pada Lapis 1 dan Lapis 2, **ditambah** indikasi tidak langsung yang terverifikasi dari pengungkapan kendala sistem spesifik oleh perusahaan. *(Tidak diberikan karena Laporan Tahunan SANF 2025 hlm. 266–267 menyatakan sistem manajemen risiko dan TI berjalan memadai/efektif tanpa mengungkap kegagalan dashboard).*
- **Skor `3` (Batas Maksimum Jujur Data Publik):** Terbukti primer sangat kuat pada **Lapis 1** (kondisi bisnis SANF) **dan Lapis 2** (agenda resmi peningkatan sistem informasi/dashboard SANF + mandat regulasi SIMR OJK), namun **Lapis 3 masih berstatus hipotesis (`[PH]`)** yang harus divalidasi di awal magang.
- **Skor `2`:** Lapis 1 terverifikasi secara umum, tetapi Lapis 2 lemah atau sebagian berlawanan dengan klaim kesiapan sistem eksisting SANF (misalnya sistem pembiayaan & keamanan TI ISO 27001 sudah dinyatakan mapan), sementara Lapis 3 murni spekulatif (`[PH]`).
- **Skor `1`:** Hanya bertumpu pada opini atau statistik industri umum tanpa pijakan Lapis 1 dan Lapis 2 di SANF.

---

## 2. Pemetaan Tiga Lapis Bukti pada Keenam Kandidat

| Kandidat Masalah | Lapis 1: Bukti Kondisi Bisnis SANF (`[VF]`) | Lapis 2: Bukti Kebutuhan Peningkatan Sistem Informasi SANF (`[VF]` + Regulasi `[IE]`) | Lapis 3: Bukti Kelemahan Dashboard Aktual SANF | Skor Kekuatan Bukti (1–5) |
|---|---|---|---|---:|
| **Kandidat 1:** *Data Quality* (Inkonsistensi Definisi & Ketidaklengkapan Atribut Lintas Skema) | **Kuat:** 4 skema pembiayaan dengan laju tumbuh timpang (*Factoring* `+70,07%`, Modal Usaha `Rp52.084 juta`); adanya perbedaan basis sah antara piutang kotor akuntansi (`Rp8.818.531 juta`), tahapan ECL `PSAK 109`, dan saldo pokok OJK (`Rp7.813.276 juta`) (`S-01`, `S-02`). | **Kuat-Moderat:** JD *RMIS Analyst* menugaskan *"Perform data cleaning on data that will be used as analysis material"* (`S-05`); `POJK 42/2024` Pasal 26(4g) mewajibkan evaluasi validitas data (`S-16`). Namun Rencana TI 2026 tidak menyoroti krisis kualitas data dashboard. | **Belum Terverifikasi (`[PH]`):** Tingkat `% missing values* atau inkonsistensi formula antar-view di Tableau SANF tidak diketahui publik. | **3** |
| **Kandidat 2:** *Data Integration* (Fragmentasi *Pipeline* & Rekonsiliasi Selama Ekspansi *Core System*) | **Moderat:** Ekspansi lini *Productive Financing* dan pembiayaan rantai pasok *SANF-Chain* (`S-01`, `S-03`). | **Campuran:** Rencana TI 2026 (#1–#4) membangun modul baru *core system* & JD RMIS menyebut *improvement projects related to database development and data pipelines* (`S-01`, `S-05`), **tetapi** `S-01` hlm. 264 menyatakan SANF *sudah* memiliki sistem informasi, *database* pembiayaan terintegrasi, dan *data warehouse* risiko. | **Belum Terverifikasi (`[PH]`):** Tidak ada bukti publik bahwa alur ETL ke Tableau saat ini terputus atau dijembatani secara manual via spreadsheet. | **2** |
| **Kandidat 3:** *Dashboard Design & Usability* (Hierarki Informasi & *One-Size-Fits-All* Eksekutif vs 17 KSKC) | **Moderat:** Organisasi ramping `231` karyawan yang terbagi antara Direksi/Komite di Kantor Pusat dan `17 Business Operation Head` + `146 Officer` di `17 KSKC` (`12 kota`) (`S-01` hlm. 59, 96–97). | **Moderat:** JD RMIS menugaskan pembuatan dashboard Tableau untuk *executive level* dan *operational level* (`S-05`), serta `S-01` hlm. 264–265 menyebut antarmuka rencana strategis & laporan rutin *core process*/manajemen. | **Belum Terverifikasi (`[PH]`):** Tidak ada satu pun tangkapan layar publik atau bukti keluhan pengguna mengenai kepadatan visual (*clutter*) pada Tableau SANF. | **2** |
| **Kandidat 4:** *Risk Monitoring & Early Warning* (Visibilitas *Leading KRIs* Pra-NPF, *Threshold*, & Tindak Lanjut) | **Sangat Kuat:** `59%` portofolio di sektor tambang (`S-01` hlm. 118); pergerakan konsisten seluruh lapisan pra-NPF pada FY2025: umur `1–30 DPD` naik `+44,93%` (`+80,73%` pada *Finance Lease*), saldo pokok `DPK` (`11–90 DPD` OJK) naik `+77,82%` ke `Rp155.167 juta`, dan saldo *Stage 2 PSAK 109* naik ke `Rp241.365 juta` sementara *NPF Gross* masih `0,56%` (`S-02`); adanya instrumen *Rule 96*, *first 6th/9th installment default*, pantauan *LAR/overdue*, dan *parameter threshold* Komite MR (`S-01` hlm. 234, 263–266). | **Kuat:** Rencana TI 2026 Inisiatif #3 (pengembangan lanjutan monitoring pelanggan multi-faktor internal/eksternal) & Inisiatif #6 (pengembangan lanjutan *management dashboard & monitoring tools* secara langsung) (`S-01` hlm. 153–154), diperkuat mandat eksplisit `POJK 42/2024` Pasal 17(3) (laporan limit risiko) & Pasal 20 (deteksi dini penyimpangan) (`S-16`). | **Belum Terverifikasi (`[PH]`):** Meskipun SANF terbukti memantau *overdue/LAR* dan memiliki *Rule 96* serta *threshold* parameter, apakah elemen tersebut sudah divisualisasikan sebagai *proactive leading KRI & alert band* di Tableau belum dapat diverifikasi dari luar. *(Dibatasi ketat pada skor 3).* | **3** |
| **Kandidat 5:** *Operational Decision-Making* (Kesenjangan Data Deskriptif vs *Guided Drill-Down* & Prioritisasi Tindakan) | **Kuat:** Pembiayaan korporasi B2B bernilai tiket besar per debitur dengan variasi merek unit (`37%` Komatsu, `40%` merek lain) di `17 KSKC` dan evaluasi individual pemulihan arus kas/jaminan oleh Manajemen Risiko (`S-01` hlm. 119; `S-02` Cat. 3a hlm. PDF 48). | **Sangat Kuat (Paling Eksplisit):** `S-01` hlm. 264 menyatakan antarmuka RMIS mendukung monitoring *rencana strategi*, `S-01` hlm. 265 menyebut *dashboard system* menyediakan *laporan yang bersifat rutin*, dan **Inisiatif TI #6 Tahun 2026 (`S-01` hlm. 154)** secara eksplisit menetapkan agenda melanjutkan pengembangan *management dashboard dan monitoring tools* agar dapat digunakan manajemen **sebagai alat bantu untuk mengambil keputusan yang tepat**. | **Belum Terverifikasi (`[PH]`):** Kedalaman fitur *drill-down* interaktif, matriks prioritisasi akun, atau seberapa sering pengguna masih mengekspor ke Excel pada Tableau SANF saat ini belum diketahui publik. *(Dibatasi ketat pada skor 3).* | **3** |
| **Kandidat 6:** *Dashboard Performance & Governance* (Kamus KPI, Latensi *Real-Time*, Hak Akses, & Evaluasi Terstruktur) | **Moderat:** Koordinasi lintas divisi (*Risk*, *Credit & IT*, *Finance*, `17 KSKC`) (`S-01`, `S-03`). | **Campuran:** Inisiatif TI #6 menargetkan informasi *secara langsung (real-time)* (`S-01` hlm. 154) & `POJK 42/2024` Pasal 21 mewajibkan kaji ulang SIMR (`S-16`), **namun** `S-01` hlm. 152–154 & 267 menunjukkan tata kelola keamanan dan kontrol akses TI SANF sudah tersertifikasi `ISO 27001:2022` dengan DLP, SOC 24/7, dan hasil uji celah keamanan *insignificant*. | **Belum Terverifikasi (`[PH]`):** Tidak ada bukti publik mengenai lambatnya *loading time* Tableau, ketiadaan kamus KPI internal, ataupun kelemahan pembatasan akses cabang. | **2** |

---

## 3. Matriks *Weighted Scoring* Enam Kandidat (Perhitungan Terverifikasi)

| Kandidat Permasalahan | Relevansi Topik & Posisi (25%) | Dampak Keputusan Operasional (20%) | Urgensi Bisnis & Regulasi (15%) | Kekuatan Bukti 3-Lapis (15%) | Kelayakan Proyek Intern (15%) | Kemudahan Pengukuran KPI (10%) | **Total Skor Berbobot (Maks 5,00)** | **Peringkat** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Kandidat 4 — Risk Monitoring & Early Warning** (*Aspek D*) | 5 (`1,25`) | 5 (`1,00`) | 5 (`0,75`) | 3 (`0,45`) | 4 (`0,60`) | 4 (`0,40`) | **`4,45`** | **#1** |
| **Kandidat 5 — Operational Decision-Making** (*Aspek E*) | 5 (`1,25`) | 5 (`1,00`) | 4 (`0,60`) | 3 (`0,45`) | 4 (`0,60`) | 4 (`0,40`) | **`4,30`** | **#2** |
| **Kandidat 1 — Data Quality & Metric Standardization** (*Aspek A*) | 4 (`1,00`) | 4 (`0,80`) | 4 (`0,60`) | 3 (`0,45`) | 4 (`0,60`) | 5 (`0,50`) | **`3,95`** | **#3** |
| **Kandidat 3 — Dashboard Design & Usability** (*Aspek C*) | 4 (`1,00`) | 3 (`0,60`) | 3 (`0,45`) | 2 (`0,30`) | 5 (`0,75`) | 4 (`0,40`) | **`3,50`** | **#4** |
| **Kandidat 2 — Data Integration Pipeline** (*Aspek B*) | 3 (`0,75`) | 3 (`0,60`) | 4 (`0,60`) | 2 (`0,30`) | 2 (`0,30`) | 4 (`0,40`) | **`2,95`** | **#5 (Seri)** |
| **Kandidat 6 — Dashboard Performance & Governance** (*Aspek F*) | 3 (`0,75`) | 3 (`0,60`) | 3 (`0,45`) | 2 (`0,30`) | 3 (`0,45`) | 4 (`0,40`) | **`2,95`** | **#5 (Seri)** |

---

## 4. Justifikasi Rinci Setiap Skor per Kandidat

### 4.1 Kandidat 4 — *Risk Monitoring and Early Warning* (Total: `4,45` — Peringkat #1)
- **Relevansi (`5/5`):** Berada tepat di inti mandat fungsi **RMIS / SIMR** (`POJK 42/2024` Pasal 17 & Pasal 20: pemantauan eksposur, kepatuhan limit risiko, dan deteksi dini penyimpangan) sekaligus memanfaatkan keahlian **Statistika** secara proporsional dan aplikatif (matriks peluang transisi *roll-rate*, analisis kohort *first 6th/9th installment*, dan kalibrasi pita peringatan KRI) di atas platform resmi **Tableau** (`S-05`, `S-16`).
- **Dampak Keputusan (`5/5`):** Pada pembiayaan alat berat korporasi B2B bernilai besar per debitur, pergeseran satu akun dari `1–10 DPD` (*Lancar*) ke `DPK` (`11–90 DPD`) atau *Stage 2 PSAK 109* (`lifetime ECL`) membawa konsekuensi pencadangan dan kompleksitas penagihan lapangan yang besar. Sinyal peringatan dini langsung mengubah keputusan dari reaktif (menangani akun macet) menjadi preventif (intervensi penagihan/restrukturisasi dini).
- **Urgensi (`5/5`):** Didukung konvergensi fakta FY2025–2026: kenaikan serentak saldo `1–30 DPD` (`+44,93% YoY`, Sewa Pembiayaan `+80,73%`), saldo pokok `DPK` (`+77,82% YoY` ke `Rp155.167 juta`), dan saldo *Stage 2 PSAK 109* (`Rp9.928 juta` ke `Rp241.365 juta`) di saat *NPF Gross* agregat masih tampak tenang (`0,56%`), ditambah eksposur `59%` pada sektor tambang yang berfluktuasi serta berlakunya rezim Tingkat Kesehatan & Pengawasan `POJK 20–21/2026` (`S-01`, `S-02`, `S-12`, `S-13`, `S-21`).
- **Kekuatan Bukti (`3/5`):** Sangat kuat pada Lapis 1 dan Lapis 2, namun ditahan secara disiplin pada skor `3` karena Lapis 3 (sejauh mana visualisasi *leading KRI* dan *threshold* saat ini sudah tampil di Tableau SANF) belum dapat diverifikasi dari luar.
- **Kelayakan Intern (`4/5`):** Seluruh indikator dini dapat dihitung dari tabel transaksi/umur piutang historis dan *grading Rule 96* di *Risk Management Data Warehouse* menggunakan SQL/Python/R dan divisualisasikan di Tableau; skor `4` (bukan `5`) karena pengesahan ambang batas resmi (*official risk limit thresholds*) tetap membutuhkan persetujuan Manajer/Komite Manajemen Risiko.
- **Kemudahan Pengukuran (`4/5`):** Keberhasilan teknis dan operasional dapat diukur secara jelas melalui *backtesting* historis (*% akun DPK/Stage 2 yang terdeteksi lebih awal oleh sinyal KRI*), waktu identifikasi pelanggaran ambang pantau, dan ketepatan pemicu *alert* (*precision / false-alarm rate*), meskipun dampak terhadap penurunan NPF aktual baru terlihat dalam horison multi-kuartal.

### 4.2 Kandidat 5 — *Operational Decision-Making* (Total: `4,30` — Peringkat #2)
- **Relevansi (`5/5`):** Menjawab secara paling harfiah tema studi kasus **"Improving Dashboards for Operational Decision-Making"** dan selaras langsung dengan tujuan Inisiatif TI #6 Tahun 2026 SANF (*alat bantu mengambil keputusan yang tepat*, `S-01` hlm. 154).
- **Dampak Keputusan (`5/5`):** Mentransformasi dashboard dari sekadar *laporan rutin* (`S-01` hlm. 265) menjadi instrumen penentu tindakan operasional—menghubungkan deviasi portofolio langsung ke daftar akun prioritas, konteks proyek/*Rule 96*, eksposur grup/*SANF-Chain*, dan karakteristik jaminan alat berat bagi tim *Risk*, *Credit*, dan `17 KSKC`.
- **Urgensi (`4/5`):** Sangat relevan dengan agenda pengembangan dashboard 2026 dan pertumbuhan pesat *Productive Financing* (*Account Receivables Handling*), sedikit di bawah skor urgensi risiko kredit dini Kandidat 4 (`5/5`) apabila berdiri sendiri tanpa pemicu *early warning*.
- **Kekuatan Bukti (`3/5`):** Memiliki bukti Lapis 2 terkuat dalam Laporan Tahunan SANF (`S-01` hlm. 154, 264, 265), namun tetap diberi skor `3` karena Lapis 3 (kedalaman fitur *drill-down* aktual di Tableau SANF dan frekuensi ekspor Excel pengguna) masih berupa hipotesis (`[PH]`).
- **Kelayakan Intern (`4/5`):** Perancangan hierarki *guided drill-down*, atribusi varians antarperiode, dan matriks kuadran prioritisasi akun di Tableau sangat layak dikerjakan intern menggunakan atribut kontrak eksisting di *Risk DW* (skor `4` karena penyelarasan SOP tindak lanjut operasional memerlukan kesepakatan lintas unit).
- **Kemudahan Pengukuran (`4/5`):** Dapat diukur secara objektif melalui jumlah langkah/waktu klik untuk mengisolasi akun pemicu deviasi (*time-to-actionable-list*), penurunan ketergantungan olah ulang spreadsheet pra-rapat, dan evaluasi skenario keputusan pengguna.

### 4.3 Kandidat 1 — *Data Quality & Metric Standardization* (Total: `3,95` — Peringkat #3)
- **Relevansi (`4/5`):** Sangat relevan dengan tugas pertama JD *RMIS Analyst* (*data cleaning*, `S-05`) dan latar belakang Statistika, namun berfokus pada kesiapan data di hulu (*pre-dashboard hygiene*) sehingga kontribusinya terhadap mekanisme *pengambilan keputusan operasional di dalam dashboard* bersifat tidak langsung dibandingkan Kandidat 4 dan 5.
- **Dampak Keputusan (`4/5`):** Meningkatkan kepercayaan terhadap konsistensi angka lintas skema (*Finance Lease*, *Consumer*, *Factoring*, Modal Usaha) dan memangkas perdebatan rekonsiliasi basis saldo (akuntansi vs pokok OJK).
- **Urgensi (`4/5`):** Didorong oleh ekspansi cepat produk baru *Factoring* (`+70,07% YoY`) dan Modal Usaha (`Rp52.084 juta`) serta tenggat pelaporan bulanan OJK APOLO setiap tanggal 10 (`PADK 45/PADK.06/2025`, `S-20`).
- **Kekuatan Bukti (`3/5`):** Lapis 1 (multi-skema & multi-basis angka resmi) dan Lapis 2 (tugas eksplisit *data cleaning* RMIS) terverifikasi primer, tetapi Lapis 3 (tingkat *error/inconsistency* aktual di *Risk DW* SANF) belum diketahui publik.
- **Kelayakan Intern (`4/5`):** Pembuatan skrip audit kualitas data otomatis (SQL/Python) dan panel *Data Quality Scorecard* di Tableau sangat layak bagi intern Statistika, walaupun perbaikan validasi input di *core system* berada di wewenang divisi *Credit & IT*.
- **Kemudahan Pengukuran (`5/5`):** Paling mudah dan presisi diukur secara matematis menggunakan metrik kualitas data objektif Pipino et al. (2002) (`% completeness`, *discrepancy count*, dan durasi pembersihan data).

### 4.4 Kandidat 3 — *Dashboard Design and Usability* (Total: `3,50` — Peringkat #4)
- **Relevansi (`4/5`):** Relevan langsung dengan mandat pembuatan dashboard Tableau untuk *executive level* dan *operational level* (`S-05`), namun bila berdiri sendiri tanpa peningkatan substansi indikator risiko (K4) atau dukungan prioritisasi tindakan (K5), masalah ini menyempit menjadi pembenahan tata letak visual semata.
- **Dampak Keputusan (`3/5`):** Memperbaiki kenyamanan baca dan kecepatan pencarian visual, tetapi tata letak yang estetis tidak otomatis menghasilkan keputusan mitigasi risiko yang lebih tajam jika indikator yang ditampilkan tetap bersifat *lagging* atau agregat.
- **Urgensi (`3/5`):** Bermanfaat bagi produktivitas pengguna di Kantor Pusat dan 17 KSKC, tetapi tidak memiliki daya desak risiko/regulasi setinggi Kandidat 4, 5, atau 1.
- **Kekuatan Bukti (`2/5`):** Tidak ada bukti publik sama sekali bahwa tampilan *workbook* Tableau SANF saat ini berantakan atau sulit dipakai; Lapis 2 hanya menyebut adanya dua level pengguna, bukan keluhan *usability*.
- **Kelayakan Intern (`5/5`):** Penataan ulang hierarki visual dan halaman *workbook* Tableau sepenuhnya berada dalam kendali teknis seorang intern RMIS tanpa ketergantungan sistem eksternal.
- **Kemudahan Pengukuran (`4/5`):** Dapat diukur melalui uji *task completion time* dan kuesioner ketergunaan (*System Usability Scale*) pada sampel pengguna internal.

### 4.5 Kandidat 2 — *Data Integration Pipeline* (Total: `2,95` — Peringkat #5 Seri)
- **Relevansi (`3/5`):** Lebih menitikberatkan rekayasa pipa data (*data engineering / ETL*) lintas modul TI ketimbang fungsi analitik risiko dan desain keputusan pada dashboard RMIS.
- **Dampak Keputusan (`3/5`):** Menjaga keselarasan *cut-off* antar-modul, namun merupakan prasyarat infrastruktur di belakang layar.
- **Urgensi (`4/5`):** Cukup urgen mengingat pembangunan modul *core system* baru *Productive Financing* sepanjang 2026 (`S-01` hlm. 153).
- **Kekuatan Bukti (`2/5`):** `S-01` hlm. 264 secara tegas menyatakan SANF telah memiliki sistem informasi dan *database* pembiayaan terintegrasi serta *data warehouse* risiko; dugaan fragmentasi *pipeline* manual ke Tableau murni hipotesis (`[PH]`).
- **Kelayakan Intern (`2/5`):** Skor kelayakan terendah karena integrasi modul *core system* produksi (*Account Acquisition*, *AR Handling*, *Treasury*, `SANFIND`) merupakan proyek lintas-divisi berskala enterprise di bawah otoritas *IT & Digitalization* (*Credit & IT Division*).
- **Kemudahan Pengukuran (`4/5`):** Dapat diukur melalui frekuensi *sync* otomatis, selisih *control total*, dan pengurangan langkah penggabungan file manual.

### 4.6 Kandidat 6 — *Dashboard Performance and Governance* (Total: `2,95` — Peringkat #5 Seri)
- **Relevansi (`3/5`):** Mendukung kepatuhan tata kelola SIMR, namun kurang berfokus pada pemecahan masalah keputusan operasional spesifik bagi seorang intern.
- **Dampak Keputusan (`3/5`):** Dampak tidak langsung melalui peningkatan kejelasan dokumentasi dan kepastian hak akses.
- **Urgensi (`3/5`):** Meskipun Inisiatif TI #6 menyebut informasi *real-time*, SANF sudah memiliki kerangka tata kelola dan pengamanan TI yang matang (`ISO 27001:2022`, DLP, SOC 24/7, Komite Pengarah TI; `S-01` hlm. 152–154, 237, 267).
- **Kekuatan Bukti (`2/5`):** Tidak ada indikasi publik mengenai lambatnya *server rendering* Tableau, absennya kamus KPI, ataupun celah otorisasi data antar-KSKC.
- **Kelayakan Intern (`3/5`):** Intern dapat menyusun draf kamus metadata KPI dan menguji performa *workbook*, tetapi penetapan *data owner* lintas divisi serta konfigurasi keamanan *Tableau Server* produksi berada di luar kewenangan intern.
- **Kemudahan Pengukuran (`4/5`):** Mudah diukur melalui `% cakupan dokumentasi KPI`, *dashboard load time* (detik), dan pemenuhan SLA jadwal *refresh*.

---

## 5. Uji Sensitivitas Bobot (*Sensitivity Analysis*)

Untuk memastikan bahwa peringkat teratas tidak bergantung pada rekayasa bobot subjektif, dilakukan pengujian empat skenario pergeseran bobot (`±5%` hingga `+10%`), termasuk skenario yang menaikkan bobot **Kekuatan Bukti** menjadi `25%` dan menaikkan bobot **Kelayakan Intern** menjadi `25%`:

| Skenario Uji Sensitivitas (Total Bobot = 100%) | Skor K4 (*Early Warning*) | Skor K5 (*Operational DM*) | Skor K1 (*Data Quality*) | Skor K3 (*Usability*) | Skor K6 (*Governance*) | Skor K2 (*Integration*) | Urutan 3 Besar |
|---|---:|---:|---:|---:|---:|---:|---|
| **Baseline Utama** (`Rel 25%, Dam 20%, Urg 15%, Buk 15%, Kel 15%, Ukur 10%`) | **`4,45`** | **`4,30`** | **`3,95`** | `3,50` | `2,95` | `2,95` | **K4 > K5 > K1** |
| **Skenario A — Penekanan Ketat Kekuatan Bukti** (`Buk 25% [+10%]`, `Rel 20% [-5%]`, `Urg 10% [-5%]`, lainnya tetap) | **`4,25`** | **`4,15`** | **`3,85`** | `3,30` | `2,85` | `2,75` | **K4 > K5 > K1** |
| **Skenario B — Penekanan Kelayakan Intern** (`Kel 25% [+10%]`, `Dam 15% [-5%]`, `Urg 10% [-5%]`, lainnya tetap) | **`4,35`** | **`4,25`** | **`3,95`** | `3,70` | `2,95` | `2,75` | **K4 > K5 > K1** |
| **Skenario C — Penekanan Dampak Keputusan** (`Dam 25% [+5%]`, `Rel 20% [-5%]`, lainnya tetap) | **`4,45`** | **`4,30`** | **`3,95`** | `3,45` | `2,95` | `2,95` | **K4 > K5 > K1** |
| **Skenario D — Penekanan Kemudahan Pengukuran** (`Ukur 20% [+10%]`, `Rel 20% [-5%]`, `Urg 10% [-5%]`, lainnya tetap) | **`4,35`** | **`4,25`** | **`4,05`** | `3,50` | `3,05` | `2,95` | **K4 > K5 > K1** |

### Kesimpulan Evaluasi Skor
1. **Ketahanan Peringkat Sangat Stabil (*Robust*):** Pada seluruh skenario sensitivitas, **Kandidat 4 (`4,25–4,45`)** dan **Kandidat 5 (`4,15–4,30`)** secara konsisten menempati posisi **#1 dan #2**, diikuti oleh **Kandidat 1 (`3,85–4,05`)** yang kokoh di posisi **#3**.
2. **Implikasi bagi Pemilihan Masalah (`Problem_Selection.md`):** Kedekatan skor serta komplementaritas fungsional antara **Kandidat 4** dan **Kandidat 5**—yang ditopang oleh elemen penataan tampilan berbasis peran dari **Kandidat 3**—menuntut analisis khusus apakah ketiganya dapat dirangkai menjadi **satu permasalahan utama yang terfokus dan berbatas tegas**, sementara **Kandidat 1 (*Data Quality & Metric Standardization*)** yang berdiri independen pada lapisan hulu data menjadi kandidat paling ideal sebagai **Masalah Alternatif**.
