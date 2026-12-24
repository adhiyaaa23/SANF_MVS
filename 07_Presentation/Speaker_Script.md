# Speaker Script — Naskah Video Presentasi Studi Kasus SANF (Target 9 Menit)

**Kandidat:** Muhammad Ad'hiya Hartono — Program Studi Statistika, Universitas Brawijaya  
**Posisi yang Dilamar:** Pilihan 1: *Risk Management Information System Intern* | Pilihan 2: *Data Analyst Intern*  
**Perspektif Penyampaian Studi Kasus:** Simulasi peran sebagai karyawan yang menjalankan fungsi *Risk Management Information System (RMIS)* di PT Surya Artha Nusantara Finance (SANF) *(sesuai ketentuan resmi studi kasus perusahaan)*  
**Perusahaan:** PT Surya Artha Nusantara Finance (SANF)  
**Judul Presentasi:** *Enhancing Risk Monitoring and Operational Decision-Making Through Action-Oriented RMIS Dashboards at SANF*  
**Target Durasi:** **9 Menit (`540 detik`)** — berada aman di dalam batas maksimal `10 menit` pada kecepatan bicara profesional Bahasa Indonesia (`~125–135 kata/menit`, sudah memperhitungkan jeda napas dan perpindahan slide).

---

## Ringkasan Alokasi Waktu & Estimasi Kata Bicara

| Bagian Presentasi | Slide Aktif | Alokasi Waktu | Rentang Timestamp | Jumlah Kata Diucapkan | Tujuan Utama Narasi |
|---|---|---:|---|---:|---|
| **1. Cover & Pembukaan** | Cover | `15 detik` | `00:00 – 00:15` | `36 kata` | Salam pembuka profesional & pengantar topik studi kasus. |
| **2. Slide 1 — Intro & Business Context** | Slide 1 (Isi 1/6) | `45 detik` | `00:15 – 01:00` | `124 kata` | Perkenalan pelamar, transisi perspektif fungsi RMIS, model bisnis SANF, & peran RMIS. |
| **3. Slide 2 — Background & Problem ID** | Slide 2 (Isi 2/6) | `90 detik` | `01:00 – 02:30` | `203 kata` | Bukti pergerakan lapisan pra-NPF, Inisiatif TI #6 2026, & pemisahan fakta vs hipotesis. |
| **4. Slide 3 — Problem Formulation** | Slide 3 (Isi 3/6) | `75 detik` | `02:30 – 03:45` | `145 kata` | Rumusan peluang penguatan, pertanyaan kunci, urgensi regulasi, & batasan lingkup RMIS. |
| **5. Slide 4 — Root Cause Analysis** | Slide 4 (Isi 4/6) | `90 detik` | `03:45 – 05:15` | `173 kata` | Penurunan 3 *Root Cause Hypotheses* (`RCH-1..3`) dari Fishbone/5 Whys & rencana validasi RMIS. |
| **6. Slide 5 — Proposed Solution** | Slide 5 (Isi 5/6) | `120 detik` | `05:15 – 07:15` | `248 kata` | Alur `DETECT → DIAGNOSE → PRIORITIZE`, alasan memilih Alternatif C (*A-first MVS*), metode Statistika, & batas kewenangan manusia. |
| **7. Slide 6 — Implementation, KPI & Risk** | Slide 6 (Isi 6/6) | `90 detik` | `07:15 – 08:45` | `175 kata` | Roadmap RMIS 3 vs 6 bulan, 4 KPI konsisten tanpa *baseline* rekayasa, mitigasi 5 risiko, & dampak bagi fungsi RMIS. |
| **8. Penutup & Referensi** | Slide 8 (References) | `15 detik` | `08:45 – 09:00` | `34 kata` | Rangkuman penutup yang meyakinkan & ucapan terima kasih di atas tampilan referensi. |
| **TOTAL** | **8 Slide** | **`540 detik` (`9:00`)** | **`00:00 – 09:00`** | **`1.138 kata`** | **Durasi bicara `~8,6–9,0 menit` (`126–132 kata/menit` + jeda slide), aman `< 10 menit`.** |

> **Panduan Penanda Naskah:**  
> - `[...]` = Arahan visual, klik slide, atau jeda intonasi *(tidak diucapkan)*.  
> - **Teks tebal** = Penekanan vokal pada kata kunci atau angka penting.

---

## Naskah Lengkap per Bagian

### 1. COVER DAN PEMBUKAAN (`00:00 – 00:15` | Durasi: `15 detik`)
`[Tampilkan Cover Slide. Senyum tenang, kontak mata ke kamera]`

Selamat pagi Bapak dan Ibu tim rekrutmen serta divisi *Risk Management* **PT Surya Artha Nusantara Finance**. Pada kesempatan ini, saya akan memaparkan studi kasus mengenai penguatan dashboard **RMIS** untuk mendukung pengambilan keputusan operasional di SANF. `[Jeda 1 detik, klik ke Slide 1]`

---

### 2. SLIDE 1 — INTRODUCTION & BUSINESS CONTEXT (`00:15 – 01:00` | Durasi: `45 detik`)
`[Slide 1 tampil — arahkan perhatian singkat dari kartu kiri ke kanan]`

Perkenalkan, saya **Muhammad Ad'hiya Hartono**, mahasiswa **Statistika Universitas Brawijaya**, pelamar posisi pertama **Risk Management Information System Intern** dan posisi kedua **Data Analyst Intern**. Sesuai ketentuan studi kasus, pembahasan berikut saya sampaikan dengan mengambil perspektif peran pada fungsi **Risk Management Information System** di SANF.

SANF memiliki model bisnis pembiayaan produktif yang khas: **seratus persen** pokok piutang basis OJK sebesar **7,81 triliun rupiah** disalurkan untuk investasi dan modal kerja—didominasi sewa pembiayaan alat berat serta truk komersial, ditambah anjak piutang yang tumbuh **70 persen**. `[Jeda singkat]`

Portofolio **8,82 triliun rupiah** bruto ini dikelola oleh **231 karyawan** di Kantor Pusat dan **17 KSKC**. Karena itu, fungsi **RMIS** berperan vital menghubungkan *Risk Management Data Warehouse* melalui **Tableau** untuk pengawasan **level eksekutif** sekaligus keputusan **level operasional**. `[Klik ke Slide 2]`

---

### 3. SLIDE 2 — BACKGROUND & PROBLEM IDENTIFICATION (`01:00 – 02:30` | Durasi: `90 detik`)
`[Slide 2 tampil — sorot kartu statistik kiri lalu grafik perbandingan di kanan]`

Mengapa penguatan dashboard operasional ini relevan sekarang? Ada empat bukti primer dari Laporan Tahunan dan Laporan Keuangan Auditan 2025 yang terbit Februari 2026.

Pertama, portofolio SANF bernilai tiket besar dan terkonsentrasi **59 persen** di sektor pertambangan serta **23 persen** di transportasi-logistik—sektor dengan dinamika makro berbeda, meski kita **tidak** menarik klaim sebab-akibat langsung ke portofolio internal tanpa data rincian sektor.

Kedua, pada akhir 2025 rasio **NPF Gross** atau tunggakan di atas 90 hari milik SANF sangat terjaga di **0,56 persen**, jauh di bawah industri Oktober 2026 sebesar **2,94 persen**. `[Tekankan intonasi]` Namun, di balik NPF yang rendah, pergerakan risiko terjadi pada **lapisan peringatan dini**: tunggakan **1 sampai 30 hari** atau *DPD* naik **44,93 persen**, dan saldo pokok **Dalam Perhatian Khusus** atau *DPK*—tunggakan 11 sampai 90 hari beserta kriteria kualitatif OJK—naik **77,82 persen** menjadi **155,17 miliar rupiah**.

Ketiga, SANF telah memiliki *Data Warehouse* risiko, Tableau, *grading* **Rule 96**, serta pantauan angsuran keenam dan kesembilan, dan pada **Inisiatif TI keenam tahun 2026** melanjutkan pengembangan *management dashboard* untuk keputusan manajemen. Dari perspektif fungsi RMIS, tanpa mengasumsikan konfigurasi rinci layar yang belum diaudit, isu ini kami posisikan bukan sebagai klaim kelemahan, melainkan **peluang penguatan kapabilitas** yang selaras dengan agenda 2026 SANF. `[Klik ke Slide 3]`

---

### 4. SLIDE 3 — PROBLEM FORMULATION & URGENCY (`02:30 – 03:45` | Durasi: `75 detik`)
`[Slide 3 tampil — ikuti alur panah Business Context -> Improvement Opportunity -> Operational Decision Challenge]`

Melalui seleksi terstruktur atas enam kandidat, fungsi RMIS merumuskan satu masalah utama: **peluang penguatan kapabilitas peringatan dini, penelusuran terpandu atau *guided drill-down*, serta prioritisasi tinjauan akun berbasis peran pada dashboard RMIS Tableau SANF**.

Pertanyaan utamanya adalah bagaimana mengintegrasikan ketiganya agar tim risiko dan operasional dapat bertindak **sebelum** keterlambatan kontrak melewati batas **10 hari** kategori Lancar OJK atau melampaui **31 hari** tunggakan. `[Jeda 1 detik]`

Urgensinya didorong oleh pergerakan eksposur pra-NPF, momentum Inisiatif TI 2026, serta **POJK Nomor 42 Tahun 2024** yang mewajibkan Sistem Informasi Manajemen Risiko memantau limit dan mendeteksi penyimpangan secara tepat waktu. Literatur pendukung keputusan menunjukkan bahwa tampilan yang hanya menyajikan saldo agregat berisiko memperlambat isolasi pemicu dan memicu olah ulang manual di *spreadsheet*. Ruang lingkup inisiatif fungsi RMIS pun dikunci selaras pemisahan tugas: akses **baca-saja** di *Data Warehouse* dan *sandbox* Tableau, tanpa mengubah *core system* maupun keputusan kredit resmi. `[Klik ke Slide 4]`

---

### 5. SLIDE 4 — ROOT CAUSE ANALYSIS (`03:45 – 05:15` | Durasi: `90 detik`)
`[Slide 4 tampil — tunjuk kerangka Fishbone di kiri lalu 3 kartu RCH di kanan]`

Selanjutnya, analisis **Fishbone** lima kategori dan penelusuran **5 Whys** sepanjang alur **DETECT, DIAGNOSE, dan PRIORITIZE** menghasilkan tiga **hipotesis akar penyebab**.

Pertama, **RCH-1** pada tahap *Detect*: spesifikasi indikator rutin berpotensi masih berfokus pada saldo akhir periode yang bersifat *lagging*, sehingga laju transisi tunggakan dini atau *roll-rate*, kohort angsuran keenam dan kesembilan, penjembatan definisi antara *DPD* kotor, *DPK* pokok OJK, dan referensi akuntansi *Stage 2 PSAK 109*, serta pita ambang mikro belum terstandar.

Kedua, **RCH-2** pada tahap *Diagnose*: struktur sumber data Tableau berpotensi masih berorientasi laporan agregat, sehingga atribut pendorong seperti skema, KSKC, kelas *Rule 96*, dan grup debitur belum menyatu dalam *guided drill-down* yang memisahkan tampilan **Eksekutif** dari meja kerja **Operasional**.

Ketiga, **RCH-3** pada tahap *Prioritize*: belum tertanamnya aturan pengurutan akun berisiko multi-dimensi dan visibilitas status tindak lanjut *Loan at Risk* di dashboard. `[Tekankan]` Ketiganya berstatus **hipotesis** yang wajib divalidasi fungsi RMIS pada dua minggu pertama inisiatif melalui audit *workbook* berjalan, pemeriksaan skema *Data Warehouse*, dan uji tugas pengguna. `[Klik ke Slide 5]`

---

### 6. SLIDE 5 — PROPOSED SOLUTION & ALTERNATIVES (`05:15 – 07:15` | Durasi: `120 detik`)
`[Slide 5 tampil — jelaskan tiga modul, perbandingan A-B-C, lalu tunjuk panel Illustrative Mockup di kanan]`

Sebagai usulan penguatan kapabilitas fungsi RMIS, kami mengevaluasi tiga alternatif solusi: Alternatif A fokus deteksi dini dengan skor **3,95**, Alternatif B fokus diagnosis dengan skor **3,30**, dan **Alternatif C—Integrated Risk Monitoring and Action Prioritization Dashboard**—dengan skor **4,00**. Kami memilih **Alternatif C secara bertahap**, dengan **DETECT sebagai Minimum Viable Solution** mandiri pada tahap pertama. Strategi ini mengamankan kepastian rilis tahap awal milik Alternatif A sekaligus menyiapkan penutupan rantai keputusan operasional secara penuh.

Metode **Statistika** diterapkan secara terukur pada tiga modul:

Pada **DETECT**, dihitung peluang transisi **roll-rate** antar-*bucket* hari tunggakan berpenyebut saldo periode asal yang seragam—disajikan dalam versi saldo dan jumlah kontrak. Analisis kohort **vintage** angsuran keenam dan kesembilan dihitung berbasis jumlah kontrak serta pokok awal pencairan khusus skema bertenor minimal sembilan bulan, sehingga **anjak piutang** bertenor satu sampai enam bulan dikecualikan agar bebas bias. Penanda **Watch** dan **Action** memakai **persentil historis** non-parametrik pendamping *risk limit* resmi.

Pada **DIAGNOSE**, disediakan jalur klik berjenjang dari portofolio hingga grup dan kontrak tersamarkan pada dua persona: **Executive View** dan **Operational View** sesuai kewenangan wilayah.

Pada **PRIORITIZE**, kami menghindari *machine learning* dan bobot arbitrer, lalu menggunakan **matriks aturan tiga kali tiga** yang menyilangkan sinyal tunggakan dini dengan kuantil eksposur grup debitur untuk sampel minimal tiga puluh grup aktif. Keluarannya adalah urutan tinjauan **P1 sampai P4** seperti pada mockup konseptual berbasis **data sintetis** di kanan. Matriks ini **bukan** kebijakan resmi SANF, tidak ada keputusan kredit otomatis, dan keputusan akhir tetap di tangan pejabat berwenang. `[Klik ke Slide 6]`

---

### 7. SLIDE 6 — IMPLEMENTATION, KPI & RISK MITIGATION (`07:15 – 08:45` | Durasi: `90 detik`)
`[Slide 6 tampil — bahas kuadran A, B, C, dan D secara berurutan dan lugas]`

Untuk rencana implementasi fungsi RMIS, disiapkan **roadmap dua jalur**: pada cakupan **3 bulan**, pengembangan dikunci hingga MVS **DETECT** tuntas diuji dan diserahterimakan operasional; pada cakupan **6 bulan**, modul **DIAGNOSE** dan **PRIORITIZE** dibuka melalui dua *decision gates* persetujuan pimpinan RMIS dan pemilik proses, dilengkapi skenario cadangan data agregat atau sintetis.

Evaluasi keberhasilan menggunakan **empat KPI analitik konsisten** tanpa rekayasa *baseline*: **Alert Precision**; **Exposure-Weighted Recall** berbasis episode tunggal tanpa hitung ganda yang didampingi *Count-Based Recall*; **Median Lead Time** menuju ambang tunggakan operasional 31 hari yang terpisah dari klasifikasi akuntansi *Stage 2*; serta **Roll-Rate Monitoring Consistency** dengan batas galat rekonsiliasi relatif maksimal **0,01 persen**.

Lima risiko utama juga dikendalikan: pemeriksaan kualitas data SQL, kalibrasi alarm palsu bersama daftar *LAR* resmi, syarat sampel minimum persentil, proteksi privasi **read-only** ber-ID tersamarkan sesuai **ISO 27001** dan regulasi TI OJK, serta keterlibatan pengguna sejak awal. Dengan penguatan kapabilitas fungsi RMIS ini, informasi risiko dini SANF tersaji lebih terstruktur, pemicu lebih cepat ditelusuri, dan dukungan keputusan operasional menjadi lebih transparan. `[Klik ke Slide 8 — References]`

---

### 8. PENUTUP (`08:45 – 09:00` | Durasi: `15 detik`)
`[Slide References tampil]`

 Seluruh analisis dalam presentasi ini merujuk pada sumber resmi dan literatur terverifikasi yang tercantum berikut. Terima kasih atas perhatian Bapak dan Ibu; saya siap berdiskusi dan berkontribusi di tim **RMIS SANF**. Selamat pagi. `[Senyum tenang, tahan 2 detik sebelum menghentikan rekaman]`
