# Rencana Validasi Internal & Audit *Baseline* Awal Internship — Checkpoint 3

**Tahap:** Checkpoint 3 — *Root Cause Analysis* (Bagian F: *Rencana Validasi Internal*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Hipotesis Akar Penyebab yang Diuji:** `RCH-1` (`DETECT`), `RCH-2` (`DIAGNOSE` & Prinsip Peran), dan `RCH-3` (`PRIORITIZE`) (`C-40` s.d. `C-42`)  
**Tanggal Penyusunan:** 11 Desember 2026  

---

## 1. Tujuan dan Filosofi Rencana Validasi Internal

Karena seluruh analisis akar penyebab pada studi kasus eksternal ini disusun tanpa akses ke jaringan internal PT Surya Artha Nusantara Finance (SANF), **langkah pertama yang wajib dijalankan oleh seorang RMIS Intern pada Minggu ke-1 hingga Minggu ke-3 masa magang adalah memvalidasi ketiga hipotesis akar penyebab (`RCH-1`, `RCH-2`, `RCH-3`) terhadap artefak, data, dan alur kerja aktual di SANF**—sebelum merancang perubahan apa pun pada dashboard.

Pendekatan ini memiliki dua nilai strategis:
1. **Menghindari Duplikasi atau Asumsi Keliru:** Memastikan intern tidak mengusulkan fitur yang ternyata sudah berjalan baik di *workbook* Tableau SANF, melainkan memfokuskan energi pengembangan tepat pada celah kapabilitas yang terkonfirmasi.
2. **Menunjukkan Kedewasaan Tata Kelola Risiko & Keamanan Informasi:** Menyelaraskan cara kerja intern sejak hari pertama dengan budaya pengendalian internal SANF (`Three Lines of Defense`, standar keamanan informasi `ISO 27001:2022`, *Data Loss Prevention* / DLP, serta prinsip kerahasiaan data `POJK 4/POJK.05/2021` Pasal 17) (`S-01` hlm. 152–153, 264; `S-17`).

---

## 2. Protokol Kerahasiaan Data Nasabah, Keamanan Informasi, dan *Least-Privilege Access*

Seluruh lima aktivitas audit di bawah ini tunduk pada **enam aturan pengamanan data wajib**:

1. **Prinsip *Least-Privilege & Read-Only Access*:** Intern hanya mengajukan permohonan akses baca (*read-only / viewer permission*) pada *staging views* *Risk Management Data Warehouse* dan *folder workbook* Tableau yang secara spesifik disetujui oleh Mentor RMIS, Kepala Divisi *Risk Management*, serta otorisasi *IT & Digitalization*. Intern tidak meminta akses ke lingkungan transaksi produksi (*core system*) maupun data di luar domain tugas RMIS.
2. **Perlindungan Identitas & Data Sensitif Nasabah (PII / Rahasia Komersial B2B):** Seluruh analisis eksplorasi di lingkungan kerja meminimalkan paparan identitas langsung debitur korporasi (seperti nama perusahaan nasabah, NPWP, nomor rekening, atau nilai harga khusus pemasok) dengan menggunakan kunci pengenal internal tersamarkan (`masked_obligor_id`, `masked_contract_id`).
3. **Kepatuhan Penuh pada Kebijakan *Data Loss Prevention* (DLP) & `ISO 27001:2022` SANF:** Seluruh pengolahan data asli hanya dilakukan di perangkat/lingkungan kerja resmi yang disediakan perusahaan. **Dilarang keras** menyalin, mengirim email, mengunggah ke layanan awan eksternal/AI publik, atau mengekspor baris data nasabah ke perangkat pribadi.
4. **Penggunaan Data Agregat atau Sintetis (*Synthetic / Masked Data*) untuk Prototipe & Dokumentasi Eksternal:**
   - Untuk iterasi uji ketergunaan prototipe lintas unit yang belum memiliki otorisasi penuh, digunakan **data tersamarkan (*masked/anonymized sample*)** di lingkungan *sandbox* internal.
   - Untuk keperluan laporan magang kampus, portofolio akademik, atau presentasi eksternal, **100% angka mikro wajib diganti dengan *synthetic dummy dataset*** yang meniru karakteristik distribusi statistik portofolio tanpa memuat satu pun entitas atau nilai kontrak nyata SANF (atau hanya mencantumkan angka agregat yang telah terbit di Laporan Tahunan publik).
5. **Persetujuan Rekaman/Catatan Wawancara:** Wawancara internal dicatat dalam bentuk notula poin terstruktur tanpa merekam layar yang memuat data rahasia nasabah, dan ringkasan temuannya dikonfirmasi ulang (*sign-off*) kepada mentor RMIS.
6. **Jejak Audit Kueri:** Setiap skrip SQL/Python pemeriksaan *baseline* disimpan secara terdokumentasi di repositori internal divisi *Risk Management* agar mudah ditinjau oleh mentor dan patuh pada ketentuan pengujian SIMR (`POJK 42/2024` Pasal 21 ayat 1h).

---

## 3. Rincian Lima Kegiatan Audit *Baseline* (Minggu 1 – Minggu 3 Internship)

### Kegiatan 1 — Review *Workbook* Tableau Eksisting
- **Tujuan:** Memetakan inventaris *dashboard/views* risiko kredit yang saat ini aktif di Tableau SANF serta memeriksa keberadaan fitur terkait `RCH-1` (*leading KRIs*, pita *threshold*, pemisahan label `DPD`/`DPK`/`NPF`/`Stage 2`), `RCH-2` (kedalaman *drill-down* dan pemisahan tampilan eksekutif vs. operasional), dan `RCH-3` (pengurutan prioritas akun & status tindak lanjut).
- **Metode Pelaksanaan:**
  1. Melakukan peninjauan terstruktur (*heuristic & functional checklist audit*) bersama mentor RMIS terhadap *workbook* pemantauan risiko kredit/portofolio yang sedang digunakan.
  2. Membedah struktur *Data Source pane*, daftar *Calculated Fields*, konfigurasi *Dashboard Filter/Highlight/URL Actions*, penggunaan garis referensi/*color encoding*, serta *tooltip* definisi indikator.
  3. Meninjau telemetri penggunaan dasar (*Tableau Admin/Usage Views*, bila diizinkan) untuk melihat halaman mana yang paling sering dibuka vs. diunduh sebagai *crosstab* Excel.
- **Data / Dokumen yang Diperlukan:** Akses *Viewer/Explorer* (atau salinan struktur `.twb` tanpa ekstrak data sensitif di *sandbox*) atas *workbook* pemantauan portofolio RMIS; statistik ringkas jumlah kunjungan/*export* per *view*.
- **Output Konkret:** *Matriks Inventaris & Gap Fitur Workbook Tableau Eksisting* (memetakan 7 area *Baseline Assessment* dalam status: *Sudah Tersedia Penuh / Tersedia Sebagian / Belum Tersedia*).
- **Keterbatasan & Mitigasi:** Beberapa *workbook* tingkat Direksi mungkin memiliki pembatasan akses ketat; mitigasinya adalah meminta mentor RMIS mendemonstrasikan struktur tata letak tanpa membuka detail debitur rahasia atau meninjau templat metadata `.twb`.

---

### Kegiatan 2 — Pemeriksaan Ketersediaan dan Definisi Indikator dalam *Risk Management Data Warehouse*
- **Tujuan:** Menguji kelayakan data untuk `RCH-1`, `RCH-2`, dan `RCH-3`—khususnya memastikan ketersediaan histori *snapshot* bulanan/harian untuk perhitungan *roll-rate* `DPD`, keterhubungan atribut *Rule 96*, kohort angsuran ke-6/ke-9, relasi grup/*payor* (*SANF-Chain*), kategori unit agunan alat berat, serta konsistensi rumus `DPD` kotor vs. `DPK/NPF` pokok OJK vs. `Stage 2 PSAK 109`.
- **Metode Pelaksanaan:**
  1. Menelaah dokumentasi skema tabel (*Entity-Relationship Diagram* / kamus kolom) pada *Risk Management Data Warehouse*.
  2. Menjalankan skrip *read-only SQL profiling* (mengacu pada metrik kelengkapan dan konsistensi Pipino et al., 2002 `[S-26]`) untuk menghitung `% kelengkapan atribut* (`% non-null`), keunikan kunci penggabungan (`contract_id`, `customer_id`, `group_id`), rentang histori *snapshot* yang tersedia, serta frekuensi *refresh* aktual (`T+1` harian, mingguan, atau bulanan).
  3. Melakukan uji rekonsiliasi agregat atas angka kueri *Data Warehouse* terhadap angka laporan resmi akhir bulan guna memastikan kesamaan basis pembilang dan penyebut.
- **Data / Dokumen yang Diperlukan:** Kamus data *Risk Management Data Warehouse*, akses *read-only SQL* ke *analytical/staging views* keempat skema pembiayaan (*Finance Lease*, *Consumer Financing*, *Factoring*, Modal Usaha), dan jadwal *batch ETL* RMIS.
- **Output Konkret:** *Laporan Data Readiness & Metric Definition Mapping* (memuat tabel ketersediaan kolom, rasio kelengkapan `%`, jadwal *refresh*, serta spesifikasi rekonsiliasi `DPD`–`DPK`–`NPF`–`Stage 2`).
- **Keterbatasan & Mitigasi:** Apabila ditemukan ketidaksinkronan kualitas data hulu yang berat lintas keempat skema pembiayaan (misalnya banyak atribut sektor/grup kosong atau definisi saldo tidak konsisten), temuan ini menjadi dasar objektif untuk menyesuaikan lingkup atau mengaktifkan *pivot* ke **Masalah Alternatif (Kandidat 1)**.

---

### Kegiatan 3 — Wawancara Terstruktur dengan Mentor RMIS dan Pengguna Terkait
- **Tujuan:** Memahami kebutuhan keputusan nyata, titik friksi alur kerja (*pain points*), dan ekspektasi pengguna terhadap Inisiatif Pengembangan TI #6 Tahun 2026 lintas peran eksekutif-pendukung dan operasional (`RCH-1`, `RCH-2`, `RCH-3`).
- **Metode Pelaksanaan:**
  Melaksanakan wawancara semi-terstruktur berdurasi `25–30 menit` dengan sampel terarah (`4–6 responden` atas persetujuan mentor):
  1. **Mentor & Analis RMIS (`Operation Risk & Information System Management`):** Fokus pada alur penyiapan laporan rutin, beban permintaan *ad-hoc*, dan kendala teknis *workbook* Tableau.
  2. **Analis / Kepala Departemen di `Enterprise Risk` & `Credit`:** Fokus pada penggunaan parameter *Rule 96*, evaluasi kohort angsuran ke-6/9, pantauan konsentrasi sektor/grup, dan penerjemahan *risk limit* Komite Manajemen Risiko.
  3. **Perwakilan Pengguna Operasional (`Account Receivables Handling` / `Business Operation Head` dari 1–2 KSKC representatif):** Fokus pada keputusan harian/mingguan penentuan akun prioritas yang harus dihubungi/dikunjungi serta informasi konteks kontrak/agunan apa yang paling dibutuhkan.
- **Data / Dokumen yang Diperlukan:** Panduan daftar pertanyaan terstruktur (berpusat pada alur `DETECT → DIAGNOSE → PRIORITIZE`, tanpa pertanyaan mengarahkan/*leading questions*) dan jadwal sesi singkat yang difasilitasi mentor.
- **Output Konkret:** *Matriks Kebutuhan Keputusan per Persona Pengguna (User Decision & Friction Map)* yang membedakan kebutuhan layar pengawasan Eksekutif/Komite dari layar tindakan Operasional/KSKC.
- **Keterbatasan & Mitigasi:** Keterbatasan waktu responden manajerial/KSKC di luar Jakarta dimitigasi dengan wawancara daring singkat (Microsoft Teams/Zoom internal) menggunakan daftar 6–7 pertanyaan inti yang dikirim lebih awal.

---

### Kegiatan 4 — Pengujian Kemampuan Pengguna Menemukan Informasi Risiko dan Mengidentifikasi Akun Prioritas (*Baseline Task Walkthrough*)
- **Tujuan:** Mengukur secara objektif kondisi *baseline* kecepatan dan ketepatan alur `DETECT → DIAGNOSE → PRIORITIZE` pada dashboard/proses kerja saat ini (menguji `RCH-1`, `RCH-2`, dan `RCH-3` secara perilaku, sekaligus menghasilkan angka *baseline* KPI proyek sebelum intervensi dirancang).
- **Metode Pelaksanaan:**
  Menjalankan *task-based walkthrough* singkat (`15 menit`, *think-aloud protocol*) bersama `3–5 pengguna internal` menggunakan dashboard eksisting pada tiga skenario tugas standar:
  - **Tugas A (`DETECT`):** *"Dari tampilan saat ini, identifikasi segmen/skema atau wilayah KSKC mana yang mengalami percepatan tunggakan dini paling menonjol mendekati batas perhatian bulan ini."*
  - **Tugas B (`DIAGNOSE`):** *"Telusuri faktor pemicu kenaikan pada segmen tersebut (apakah terkait kohort pencairan tertentu, kelas Rule 96, atau grup debitur tertentu)."*
  - **Tugas C (`PRIORITIZE`):** *"Tentukan 5 akun/kontrak prioritas teratas yang perlu ditindaklanjuti lebih dulu minggu ini beserta status penanganannya saat ini."*
  Dicatat empat ukuran kuantitatif *baseline*: (1) tingkat keberhasilan menjawab tanpa keluar dari Tableau (*in-dashboard completion rate*), (2) waktu penyelesaian per tugas (*time-to-insight* dalam detik/menit), (3) jumlah langkah klik/unduh Excel (*clicks & Excel export dependency*), dan (4) titik kebingungan definisi metrik.
- **Data / Dokumen yang Diperlukan:** *Workbook* Tableau aktif di lingkungan kerja pengguna yang berwenang dan lembar pencatatan observasi waktu/langkah (tanpa mencatat nama nasabah pada lembar hasil uji).
- **Output Konkret:** *Baseline Usability & Decision-Efficiency Benchmark* (angka dasar terukur untuk dibandingkan dengan hasil pengujian prototipe pada akhir proyek).
- **Keterbatasan & Mitigasi:** Ukuran sampel pengguna kecil (`n = 3–5`) tidak dimaksudkan untuk inferensi uji hipotesis populasi besar, melainkan evaluasi ketergunaan formatif (*formative usability testing*) yang lazim pada lingkungan enterprise B2B ramping (`231` karyawan total).

---

### Kegiatan 5 — Pemeriksaan Proses Tindak Lanjut Berdasarkan Prosedur Perusahaan
- **Tujuan:** Memvalidasi `RCH-1` (aspek aturan eskalasi *threshold*) dan `RCH-3` (bagaimana daftar akun *Loan at Risk / LAR* dan tunggakan dini ditindaklanjuti serta dicatat statusnya antara fungsi *Risk Management*, *AR Handling*, dan `17 KSKC`).
- **Metode Pelaksanaan:**
  1. Menelaah SOP/pedoman internal pemantauan risiko kredit, kriteria *Loan at Risk (LAR)*, aturan peninjauan parameter *threshold* yang diizinkan untuk dipelajari intern, serta alur pelaporan dari Lini 1 (*Risk Owner* / KSKC) ke Lini 2 (*Risk Management*).
  2. Memeriksa format artefak pemantauan tindak lanjut yang berjalan saat ini (misalnya tabel *watchlist* mingguan/bulanan atau antarmuka modul baru *Account Receivables Handling* 2026) untuk melihat apakah terdapat kolom status tindak lanjut terstruktur yang dapat diintegrasikan secara *read-only* ke *Risk Management Data Warehouse*.
- **Data / Dokumen yang Diperlukan:** Dokumen SOP pemantauan *overdue/LAR* yang relevan (akses ruang baca internal), templat laporan *watchlist* kosong (tanpa data nasabah), dan penjelasan alur kerja dari mentor RMIS.
- **Output Konkret:** *Peta Alur Monitoring-to-Action & Spesifikasi Keterhubungan Status Tindak Lanjut* (menentukan batas realistis fitur prioritisasi di Tableau agar selaras dengan SOP resmi SANF).
- **Keterbatasan & Mitigasi:** Dokumen kebijakan tingkat tinggi mungkin bersifat terbatas (*restricted*); intern cukup mengonfirmasi aturan operasional yang relevan untuk logika tampilan dashboard melalui panduan langsung mentor RMIS.

---

## 4. Jadwal Ringkas & Gerbang Keputusan Pasca-Validasi (*Validation Decision Gate*)

| Minggu Magang | Kegiatan Audit yang Dijalankan | Tonggak Keluaran (*Deliverable*) |
|---|---|---|
| **Minggu 1** | Orientasi keamanan data (`ISO 27001` / DLP), **Kegiatan 1** (Review Tableau), & **Kegiatan 2** (Audit *Risk Management DW*) | Inventaris fitur Tableau eksisting & Laporan Kesiapan Data / Pemetaan Definisi `DPD`–`DPK`–`NPF`–`Stage 2` |
| **Minggu 2** | **Kegiatan 3** (Wawancara mentor & pengguna lintas peran) & **Kegiatan 5** (Pemeriksaan SOP eskalasi & tindak lanjut *LAR*) | Peta Kebutuhan Keputusan Eksekutif vs. Operasional & Spesifikasi Alur Tindak Lanjut |
| **Minggu 3** | **Kegiatan 4** (*Task Walkthrough* pengukuran *baseline*) & Lokakarya Penyelarasan ruang lingkup bersama Mentor RMIS | *Baseline Efficiency Benchmark* & Keputusan Akhir Konfirmasi Akar Penyebab (*Sign-off Mentor*) |

### Gerbang Keputusan Adaptif Berdasarkan Hasil Validasi Internal:
- **Skenario 1 — `RCH-1`, `RCH-2`, dan `RCH-3` Terkonfirmasi Penuh/Sebagian Besar:** Melanjutkan pengembangan solusi penguatan dashboard RMIS sepanjang alur `DETECT → DIAGNOSE → PRIORITIZE` dengan memfokuskan pembangunan hanya pada komponen yang terbukti belum optimal.
- **Skenario 2 — Sebagian Hipotesis Tidak Terbukti (Misalnya Fitur *Early-Warning* Sudah Matang, tetapi *Drill-Down* & Prioritisasi Operasional KSKC Masih Manual):** Menyempitkan fokus intervensi secara tajam pada `RCH-2` dan `RCH-3` agar memberikan dampak nyata tanpa mengulang pekerjaan yang sudah ada.
- **Skenario 3 — Tampilan Keputusan Sudah Matang, namun Ditemukan Kendala Serius Konsistensi/Kelengkapan Data Hulu Lintas 4 Skema Pembiayaan pada Kegiatan 2:** Mengaktifkan rencana kontinjensi yang telah ditetapkan pada Checkpoint 2, yakni melakukan *pivot* terukur bersama mentor RMIS menuju **Masalah Alternatif (Kandidat 1: *Standardisasi Definisi Metrik & Otomasi Pemeriksaan Kualitas Data Pra-Dashboard*)**.
