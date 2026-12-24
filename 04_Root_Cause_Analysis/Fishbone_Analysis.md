# Analisis Akar Penyebab Berbasis Fishbone Diagram — Checkpoint 3

**Tahap:** Checkpoint 3 — *Root Cause Analysis* (Bagian C: *Fishbone Analysis*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Masalah Utama (*Improvement Opportunity*):** *Penguatan Kapabilitas Early-Warning, Guided Drill-Down, dan Prioritisasi Tindak Lanjut Berbasis Peran pada Dashboard RMIS Tableau untuk Mendukung Keputusan Operasional Risiko Kredit Portofolio Pembiayaan Produktif SANF* (`C-39`)  
**Alur Fokus:** **`DETECT → DIAGNOSE → PRIORITIZE`** *(ditopang prinsip desain pemisahan tampilan eksekutif vs. operasional)*  
**Tanggal Penyusunan:** 11 Desember 2026  

---

## 1. Alasan Pemilihan Framework Utama (*Fishbone Diagram + 5 Whys*)

Sesuai pedoman Bagian 6 Tahap 5 `MASTER_PROMPT_SANF_ANTIGRAVITY.md` (yang mewajibkan pemilihan **satu framework analisis akar penyebab utama** yang paling tepat dan melarang pencampuran semua framework sekaligus), studi kasus ini memilih **Fishbone Diagram (Ishikawa) yang dipertajam dengan penelusuran vertikal *5 Whys*** pada dua faktor terkuat:

1. **Kesesuaian dengan Masalah Sistem Informasi Pendukung Keputusan:** Kegagalan atau belum optimalnya sebuah dashboard dalam menggerakkan alur `DETECT → DIAGNOSE → PRIORITIZE` jarang bersumber dari satu aspek teknis tunggal, melainkan dari interaksi lintas-dimensi antara **metrik data**, **desain informasi visual**, **metodologi analitik risiko**, **alur kerja pengguna**, dan **tata kelola parameter**. *Fishbone Diagram* mampu memetakan struktur penyebab horizontal secara komprehensif tanpa kehilangan keterkaitan dengan efek utama.
2. **Mengapa Framework Lain Tidak Dijadikan Framework Utama RCA:**
   - *SWOT* lebih tepat untuk formulasi strategi bisnis tingkat korporat, bukan penelusuran mekanisme kausal kegagalan dukungan keputusan dashboard.
   - *DMAIC* memerlukan data pengukuran proses berulang (*baseline sigma/defect cycle time*) dari sistem internal yang saat ini belum terbuka bagi publik.
   - *Design Thinking* relevan untuk eksplorasi empati antarmuka pengguna pada tahap perancangan solusi nanti, tetapi kurang terstruktur untuk mengaudit dimensi definisi metrik prudensial (`DPD`, `DPK`, `NPF`, `Stage 2 PSAK 109`) dan tata kelola limit risiko (`POJK 42/2024`).

### Prinsip Selektivitas dan Kejujuran Bukti dalam Fishbone Ini
- **Tidak Semua Aspek Diasumsikan Bermasalah:** Area yang berdasarkan dokumen resmi SANF sudah memiliki fondasi kuat—seperti keberadaan *Risk Management Data Warehouse* (`S-01` hlm. 264), pengamanan siber & tata kelola TI tersertifikasi `ISO 27001:2022` (`S-01` hlm. 152, 267), serta eksistensi Komite Manajemen Risiko yang mengevaluasi *risk limit & threshold* (`S-01` hlm. 234)—**dinyatakan secara eksplisit sebagai fondasi terverifikasi (`[VF]`)** dan tidak dikarang sebagai kelemahan.
- **Pemisahan Rantai Kausal:** Setiap faktor dipilih secara selektif (`9 faktor kandidat`, `F-01` s.d. `F-09`) dan dipetakan kedudukannya agar tidak mencampuradukkan **Gejala (*Symptom*)**, **Penyebab Langsung (*Proximate Cause*)**, **Dugaan Akar Penyebab (*Root Cause Hypothesis* — `[PH]`)**, dan **Dampak Keputusan (*Decision Impact*)**.

---

## 2. Diagram Fishbone (*Editable Mermaid & File Diagram Eksternal yang Dapat Diedit*)

> **File Diagram Fishbone yang Dapat Dibuka Kembali dan Diedit Langsung:**  
> Selain kode Mermaid yang dapat diedit di bawah ini, diagram Fishbone telah disimpan dalam tiga format vektor/sumber yang dapat dibuka kembali dan dimodifikasi teks maupun bentuknya kapan saja:
> 1. [Fishbone_Diagram.drawio](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/04_Root_Cause_Analysis/Fishbone_Diagram.drawio) — File asli *diagrams.net / draw.io* (dapat dibuka & diedit penuh di `app.diagrams.net` atau ekstensi VS Code Draw.io).
> 2. [Fishbone_Diagram.svg](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/04_Root_Cause_Analysis/Fishbone_Diagram.svg) — Diagram vektor SVG dengan elemen teks (`<text>`) dan grup objek (`<g>`) asli (dapat dibuka & diedit di PowerPoint melalui *Insert -> Convert to Shape*, Figma, Inkscape, atau editor kode).
> 3. [Fishbone_Diagram.mmd](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/04_Root_Cause_Analysis/Fishbone_Diagram.mmd) — Kode sumber Mermaid murni untuk regenerasi diagram otomatis.

```mermaid
flowchart LR
    subgraph C1["1. DATA & METRICS"]
        F01["F-01 [PH]: Pemisahan & pelabelan basis metrik<br/>(DPD Kotor vs DPK Pokok OJK vs Stage 2 PSAK 109)<br/>belum tersaji berdampingan dalam 1 alur baca"]
        F02["F-02 [PH]: Atribut penggerak risiko mikro<br/>(grading Rule 96, kohort 6th/9th installment,<br/>relasi grup/payor) belum terhubung di view Tableau"]
    end

    subgraph C2["2. INFORMATION DESIGN"]
        F03["F-03 [PH]: Hierarki visual belum memisahkan tajam<br/>ringkasan pengawasan Eksekutif vs meja kerja<br/>tindakan Operasional/KSKC (cognitive fit)"]
        F04["F-04 [PH]: Penonjolan visual (salience) masih<br/>didominasi angka saldo statis dibanding pita<br/>threshold & penanda anomali leading KRI"]
    end

    subgraph C3["3. ANALYTICAL PROCESS"]
        F05["F-05 [PH]: Pemantauan tunggakan pada dashboard<br/>berfokus pada snapshot posisi akhir periode,<br/>belum memvisualisasikan laju migrasi/roll-rate"]
        F06["F-06 [PH]: Belum tertanamnya formula skor/matriks<br/>prioritisasi akun multi-dimensi (eksposur x sinyal<br/>dini x konteks proyek/jaminan)"]
    end

    subgraph C4["4. USER & WORKFLOW"]
        F07["F-07 [PH]: Alur penelusuran dari sinyal agregat<br/>ke kontrak pemicu masih terputus sehingga<br/>memerlukan ekspor & olah lanjut di Excel"]
        F08["F-08 [PH]: Pelacakan status tindak lanjut atas<br/>akun watchlist/LAR berada di luar dashboard<br/>(monitoring-to-action loop belum tertutup)"]
    end

    subgraph C5["5. GOVERNANCE"]
        F09["F-09 [PH]: Parameter risk limit/threshold tingkat<br/>komite belum sepenuhnya diterjemahkan menjadi<br/>ambang operasional mikro & kamus KRI di Tableau"]
    end

    C1 --> SPINE["ALUR KEPUTUSAN:<br/>DETECT → DIAGNOSE → PRIORITIZE"]
    C2 --> SPINE
    C3 --> SPINE
    C4 --> SPINE
    C5 --> SPINE
    SPINE --> EFFECT["EFEK / PELUANG PENINGKATAN UTAMA [C-39]:<br/>Dashboard pemantauan rutin RMIS berpotensi belum optimal<br/>memandu deteksi dini pra-NPF, diagnosis pemicu terpandu,<br/>dan prioritisasi tindak lanjut operasional berbasis peran"]
```

---

## 3. Pemisahan Gejala, Penyebab Langsung, Dugaan Akar Penyebab, dan Dampak

Sebelum merinci setiap kategori, tabel berikut memastikan tidak terjadi kerancuan antara gejala permukaan dan akar penyebab struktural:

| Tingkatan Kausal | Deskripsi pada Konteks Dashboard RMIS SANF | Status Bukti |
|---|---|---|
| **Konteks Faktual Pemicu Kebutuhan (`Fact Premise`)** | Pergerakan risiko kredit FY2025 terkonsentrasi di lapisan pra-NPF (`1–30 DPD` `+44,93%`, `DPK` `+77,82%`, *Stage 2 PSAK 109* `Rp241.365 juta` saat `NPF Gross` `0,56%`), sementara Inisiatif TI #6 Tahun 2026 menargetkan pengembangan lanjutan *management dashboard & monitoring tools* sebagai alat bantu keputusan manajemen (`S-01` hlm. 154; `S-02`). | **Verified Fact `[VF]`** |
| **Gejala Operasional yang Mungkin Teramati (*Symptoms*)** | Pengguna melihat angka agregat NPF yang rendah namun memerlukan waktu tambahan atau olahan spreadsheet terpisah untuk mengetahui segmen/kontrak mana yang mulai bergeser ke `1–10` / `11–30 DPD` dan akun mana yang harus diprioritaskan minggu ini. | **Hipotesis Gejala `[PH]`** *(diuji saat observasi pengguna)* |
| **Penyebab Langsung (*Proximate Causes*)** | Tampilan dashboard lebih menonjolkan saldo historis akhir periode (*static/lagging indicators*), jalur klik menuju konteks kontrak terbatas, dan tidak terdapat urutan prioritas tindak lanjut langsung di layar. | **Hipotesis Penyebab Langsung `[PH]`** |
| **Dugaan Akar Penyebab (*Root Cause Hypotheses*)** | Desain *data mart/view* Tableau dan spesifikasi awal dashboard berangkat dari kebutuhan **pelaporan rutin kepatuhan/strategis** (*reporting-centric design*, `S-01` hlm. 264–265), sehingga atribut risiko akuisisi-operasional (*Rule 96*, kohort angsuran ke-6/9), analitik laju migrasi (*roll-rate*), terjemahan *threshold* operasional, dan arsitektur *decision-workflow* berbasis peran belum disatukan dalam satu alur `DETECT → DIAGNOSE → PRIORITIZE`. | **Hipotesis Akar Penyebab `[PH]`** |
| **Dampak Keputusan Operasional (*Impact*)** | Jeda waktu identifikasi pemburukan dini debitur korporasi bernilai besar, alokasi kapasitas *account handling/collection* di 17 KSKC kurang tajam, dan pemanfaatan dashboard berhenti pada fungsi pelaporan pasif. | **Potensi Dampak Logis** |

---

## 4. Evaluasi Mendalam Lima Kategori Fishbone (`F-01` s.d. `F-09`)

### Kategori 1 — Data and Metrics
> **Catatan Selektivitas (`[VF]`):** SANF telah memiliki *database* pembiayaan terintegrasi dan *Risk Management Data Warehouse* (`S-01` hlm. 264). Oleh sebab itu, kategori ini **tidak** mengasumsikan ketiadaan pangkalan data, melainkan mengevaluasi kesiapan struktur metrik dan keterhubungan atribut untuk kebutuhan keputusan pra-NPF di Tableau.

#### `F-01` — Perbedaan Basis Pengukuran (`DPD` Kotor vs. `DPK/NPF` Pokok OJK vs. `Stage 2 PSAK 109`) Belum Tersaji dengan Penjembatan Definisi yang Eksplisit pada Tampilan Operasional
- **Hubungan dengan Masalah Utama (`DETECT` & `DIAGNOSE`):** Dalam pemantauan risiko kredit pembiayaan produktif, angka tunggakan dapat tampak berbeda signifikan tergantung basisnya (`31–90 DPD` piutang kotor `Rp88.032 juta` vs `DPK` pokok OJK `Rp155.167 juta` vs *Stage 2 PSAK 109* piutang kotor `Rp241.365 juta`). Tanpa pemisahan dan pelabelan basis pengukuran yang jernih di dalam dashboard, pengguna operasional dan eksekutif berisiko mengalami kebingungan interpretasi saat mendeteksi sinyal kenaikan risiko dini.
- **Bukti yang Mendukung:** Rekonsiliasi primer *Laporan Keuangan Auditan SANF 2025* (`S-02` Catatan 2c, 5–8, 32a; `C-35`, `C-36`, `C-38`) membuktikan adanya tiga kerangka pengukuran resmi dengan angka berbeda pada tanggal yang sama, ditambah ekspansi cepat skema pendek *Factoring* (`+70,07% YoY`, tenor `1–6 bulan`) dan Modal Usaha (`Rp52.084 juta`, tenor `24–36 bulan`) di samping Sewa Pembiayaan (`36–60 bulan`) (`S-01` hlm. 117). Literatur kualitas data Wang & Strong (1996) (`S-25`) menegaskan dimensi *representational consistency* sebagai penentu keandalan interpretasi keputusan.
- **Status Fakta atau Hipotesis:** Keberadaan multi-basis pengukuran di laporan resmi SANF adalah **Verified Fact (`[VF]`)**; dugaan bahwa pembedaan dan penjembatan visual ketiga basis tersebut belum tersaji eksplisit pada layar Tableau adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Diskusi rapat pemantauan risiko tersita untuk menyamakan definisi angka antara tim *Risk*, *Credit/Operation*, dan *Finance* sebelum keputusan intervensi dapat diambil.
- **Cara Memvalidasi:** Memeriksa formula *calculated fields* dan label/keterangan (*tooltip*) pada *workbook* Tableau risiko kredit eksisting terhadap definisi tabel sumber di *Risk Management Data Warehouse*.

#### `F-02` — Atribut Kontekstual Penggerak Risiko Mikro (*Grading Rule 96*, Penanda Kohort *6th/9th Installment*, Relasi Grup/*Payor*, dan Kategori Unit Agunan) Belum Terintegrasi Penuh dalam *Published Data Source* Tableau
- **Hubungan dengan Masalah Utama (`DETECT` -> `DIAGNOSE` -> `PRIORITIZE`):** Agar pengguna dapat mendeteksi deviasi performa angsuran awal (`DETECT`), menelusuri mengapa suatu segmen memburuk (`DIAGNOSE`), dan menimbang tingkat kerentanan kontrak (`PRIORITIZE`), sumber data Tableau harus memuat atribut akuisisi dan agunan berdampingan dengan tabel umur tunggakan harian/bulanan.
- **Bukti yang Mendukung:** SANF secara resmi memiliki parameter *Rule 96* (*customer & project grading*), pemantauan *first 6th/9th installment default* (`S-01` hlm. 263), portofolio multi-merek (`37%` Komatsu, `40%` merek lain; `S-01` hlm. 119), pembiayaan rantai pasok *SANF-Chain* (`S-03`), serta tugas resmi analis RMIS melakukan *data cleaning* dan perbaikan *database/data pipelines* (`S-05`).
- **Status Fakta atau Hipotesis:** Keberadaan kebijakan *Rule 96*, pantauan angsuran ke-6/9, dan tugas *data pipeline* RMIS adalah **Verified Fact (`[VF]`)**; dugaan bahwa sebagian atribut tersebut masih tersimpan di tabel akuisisi/dokumen terpisah dan belum digabungkan (*joined*) ke dalam *data source* utama Tableau RMIS adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Dashboard hanya mampu memfilter berdasarkan dimensi standar (skema produk/cabang), tetapi tidak dapat melakukan *drill-down* penyebab berdasarkan kualitas *grading* proyek awal (*Rule 96*), usia angsuran kritis (ke-6/ke-9), atau efek rambatan satu pemilik proyek (*bouwheer/payor*).
- **Cara Memvalidasi:** Mengaudit skema kolom pada *published data source* Tableau eksisting dan membandingkannya dengan daftar tabel yang tersedia di dalam *Risk Management Data Warehouse*.

---

### Kategori 2 — Information Design
> **Catatan Selektivitas (`[VF]`):** SANF telah menggunakan perangkat visualisasi modern **Tableau** (`S-05`). Tantangan desain yang relevan bukan soal ketiadaan perangkat grafik, melainkan arsitektur hierarki visual dan ketajaman penonjolan sinyal (*visual salience*) untuk dua peran pengguna yang berbeda.

#### `F-03` — Arsitektur Informasi Belum Sepenuhnya Dipisahkan Menurut Kebutuhan Kognitif Peran Eksekutif vs. Operasional (`Cognitive Fit` Lintas `DETECT → DIAGNOSE → PRIORITIZE`)
- **Hubungan dengan Masalah Utama (Prinsip Desain Pendukung `DETECT → DIAGNOSE → PRIORITIZE`):** Pengguna eksekutif (Direksi/Komite Manajemen Risiko) membutuhkan pandangan komposit berdensitas ringkas untuk mendeteksi kepatuhan *risk limit* dan arah pergeseran segmen, sedangkan pengguna operasional (analis risiko, *AR Handling*, dan `17 Business Operation Head` di `17 KSKC`) membutuhkan meja kerja interaktif yang langsung mengarahkan mereka ke daftar kontrak prioritas di wilayah/portofolionya.
- **Bukti yang Mendukung:** JD resmi *RMIS Analyst* SANF menugaskan pembuatan dashboard Tableau untuk ***executive level* dan *operational level*** (`S-05`). Selain itu, `S-01` hlm. 264 menyoroti antarmuka monitoring *pencapaian rencana strategi*, sedangkan `S-01` hlm. 265 menyebut *dashboard system* untuk *laporan rutin di masing-masing fungsi terutama core process dan manajemen*. Secara ilmiah, Few (2006) (`S-27`) dan *Cognitive Fit Theory* Yigitbasioglu & Velcu (2012) (`S-29`) membuktikan bahwa menyatukan tampilan strategis dan operasional dalam satu tata letak seragam menurunkan kecepatan ekstraksi informasi penting.
- **Status Fakta atau Hipotesis:** Mandat ganda *executive & operational level* di Tableau adalah **Verified Fact (`[VF]`)**; dugaan bahwa hierarki halaman/tampilan saat ini masih bersifat campuran (*hybrid/one-size-fits-all*) atau belum memiliki alur perpindahan terpandu antar-peran adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Beban kognitif meningkat; eksekutif terpapar tabel operasional yang terlalu rinci, sementara pengguna operasional harus menyaring banyak elemen strategis sebelum mencapai daftar tindakan hariannya.
- **Cara Memvalidasi:** Meninjau struktur *workbook/tabs* Tableau eksisting, memetakan daftar pengguna per *view*, serta mengukur waktu pencarian informasi spesifik (*task completion time*) pada perwakilan pengguna kedua level.

#### `F-04` — Penonjolan Visual (*Visual Salience & Exception Highlighting*) Kurang Menekankan Sinyal Peringatan Dini dan Kedekatan terhadap Ambang Batas (*Threshold Proximity*)
- **Hubungan dengan Masalah Utama (`DETECT`):** Ketika rasio kredit bermasalah utama sangat rendah (*NPF Gross* SANF `0,56%`), kartu KPI standar cenderung menampilkan warna/status aman secara agregat, sehingga pergeseran tajam pada indikator lapis kedua (`1–30 DPD` Sewa Pembiayaan `+80,73% YoY` atau `DPK` `+77,82% YoY`) mudah terlewat apabila tidak diberi pengkodean visual berbasis deviasi dan pita *threshold*.
- **Bukti yang Mendukung:** Data auditan `S-02` membuktikan kontras tajam antara *NPF Gross* yang rendah (`0,56%`) dan lonjakan eksposur pra-NPF (`C-10`, `C-35`, `C-36`). Literatur Few (2006) dan Yigitbasioglu & Velcu (2012) (`S-27`, `S-29`) menunjukkan bahwa ketiadaan *pre-attentive exception cues* (seperti *bullet graphs*, pita zona kuning/merah terhadap *limit*, atau lencana lonjakan *MoM/YoY*) membuat anomali dini tersembunyi di balik rata-rata portofolio.
- **Status Fakta atau Hipotesis:** Kontras angka NPF rendah vs. kenaikan DPK/`1–30 DPD` di SANF adalah **Verified Fact (`[VF]`)**; dugaan bahwa desain visual Tableau saat ini belum menonjolkan *threshold proximity* dan *early-warning exceptions* secara pre-atentif adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Sinyal pemburukan dini pada sub-segmen atau KSKC tertentu baru menarik perhatian manajemen setelah terakumulasi ke kategori kolektibilitas yang lebih berat.
- **Cara Memvalidasi:** Mengaudit jenis grafik, skema pewarnaan kondisional, dan keberadaan garis referensi *threshold* pada halaman utama dashboard Tableau RMIS saat ini.

---

### Kategori 3 — Analytical Process

#### `F-05` — Pemantauan Tunggakan pada Dashboard Berfokus pada *Static Balance Snapshot* Akhir Periode Dibandingkan Analitik Laju Transisi (*Roll-Rate*) dan Kohort Angsuran Kritis
- **Hubungan dengan Masalah Utama (`DETECT` & `DIAGNOSE`):** Saldo `DPK` pada satu titik waktu tidak memberi tahu apakah risiko sedang membaik atau memburuk secara struktural. Deteksi dini yang presisi memerlukan metrik dinamika aliran: berapa persen saldo `0 DPD` yang bergeser ke `1–10 DPD`, berapa persen `11–30 DPD` yang memburuk (*roll-forward*) ke `31–60 DPD` (*backstop Stage 2*), serta bagaimana tingkat gagal bayar kohort kontrak saat melewati angsuran ke-6 dan ke-9.
- **Bukti yang Mendukung:** SANF menyebutkan pemantauan *pergerakan overdue* dan *first 6th/9th installment default* (`S-01` hlm. 263, 266), serta mensyaratkan penguasaan teknik analisis statistik/tren pada kualifikasi *RMIS Analyst* (`S-05`). Pada data auditan 2025 (`S-02` hlm. PDF 52), saldo *Stage 2* Sewa Pembiayaan (`Rp215.313 juta`) dipengaruhi oleh dua arus berlawanan—transfer memburuk dari *Stage 1* (`Rp44.223 juta`) sekaligus transfer membaik dari *Stage 3* (`Rp95.207 juta`)—yang mustahil dipahami hanya dari angka saldo akhir tanpa visualisasi matriks aliran/migrasi.
- **Status Fakta atau Hipotesis:** Kompleksitas arus perpindahan *staging* dan adanya kebijakan pantauan *overdue* & angsuran ke-6/9 di SANF adalah **Verified Fact (`[VF]`)**; dugaan bahwa analitik *roll-rate* dan kurva *vintage* kohort belum terotomatisasi secara visual di dalam dashboard Tableau adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Pengguna sulit membedakan apakah kenaikan saldo `DPK` atau *Stage 2* disebabkan oleh memburuknya pencairan baru (*underwriting drift*) atau tertahannya pemulihan akun restrukturisasi lama, sehingga diagnosis tindakan menjadi kurang tepat.
- **Cara Memvalidasi:** Memeriksa apakah terdapat visualisasi *transition/roll-rate matrix* dan *cohort vintage curve* pada *workbook* Tableau eksisting atau apakah analisis tersebut masih dihitung secara *ad-hoc* di R/Python/Excel.

#### `F-06` — Belum Tertanamnya Logika Penentuan Prioritas Akun Multi-Dimensi (*Risk-Weighted Account Prioritization Formula*) di Lapisan Analitik Dashboard
- **Hubungan dengan Masalah Utama (`PRIORITIZE`):** Pada portofolio B2B bernilai tiket tinggi, mengurutkan akun semata-mata berdasarkan jumlah hari `DPD` tertinggi atau saldo terbesar secara terpisah dapat menyesatkan: akun `15 DPD` bersaldo `Rp25 miliar` dengan *grading Rule 96* berisiko dan agunan khusus di lokasi tambang terpencil sering kali membutuhkan intervensi jauh lebih mendesak dibandingkan akun `45 DPD` bersaldo kecil dengan jaminan likuid.
- **Bukti yang Mendukung:** Karakteristik portofolio B2B SANF (`Rp7.813.276 juta` pokok OJK dikelola oleh `231` SDM di KP & `17 KSKC`, evaluasi individual arus kas & nilai pasar jaminan oleh Manajemen Risiko pada `S-02` Catatan 3a hlm. PDF 48) serta sasaran Inisiatif TI #6 Tahun 2026 untuk menghasilkan *alat bantu mengambil keputusan yang tepat* (`S-01` hlm. 154). Literatur Pauwels et al. (2009) (`S-28`) menegaskan bahwa dashboard pendukung keputusan membutuhkan aturan penerjemahan metrik menjadi prioritas tindakan.
- **Status Fakta atau Hipotesis:** Karakteristik eksposur B2B dan evaluasi individual jaminan di SANF adalah **Verified Fact (`[VF]`)**; dugaan bahwa belum tersedia indeks/kuadran prioritisasi akun terstandar di dalam dashboard Tableau adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Penentuan urutan akun yang ditangani/dieskalasi bergantung pada intuisi subjektif masing-masing petugas/KSKC dan berisiko tidak konsisten antar-wilayah.
- **Cara Memvalidasi:** Mewawancarai mentor RMIS, tim evaluasi risiko kredit, dan perwakilan operasi KSKC mengenai kriteria aktual pengurutan daftar kerja (*watchlist*) mingguan serta memeriksa ada tidaknya skor prioritas di Tableau.

---

### Kategori 4 — User and Workflow

#### `F-07` — Alur Penelusuran dari Indikator Agregat Menuju Kontrak Pemicu (*Guided Drill-Down Path*) Terputus sehingga Masih Memerlukan Ekspor dan Olah Lanjut Manual di Spreadsheet
- **Hubungan dengan Masalah Utama (`DIAGNOSE`):** Apabila pengguna melihat lonjakan `1–30 DPD` atau `DPK` pada grafik ringkasan tetapi tidak disediakan jalur klik berurutan (*Portofolio -> Segmen/KSKC -> Grup Debitur -> Rincian Kontrak & Jaminan*), pengguna terpaksa mengunduh tabel mentah ke Excel untuk melakukan *pivot/filtering* sendiri.
- **Bukti yang Mendukung:** `S-01` hlm. 265 mendeskripsikan pengembangan *dashboard system* tahun 2025 dalam konteks penyediaan *kebutuhan laporan yang bersifat rutin*, sedangkan rencana tahun 2026 (hlm. 154) menekankan kelanjutan pengembangan agar menjadi *alat bantu mengambil keputusan yang tepat*. Prinsip visualisasi Shneiderman (1996) (`S-27`) menempatkan kesinambungan *Overview -> Zoom & Filter -> Details-on-demand* sebagai syarat penghapusan friksi penelusuran.
- **Status Fakta atau Hipotesis:** Evolusi sasaran dashboard SANF dari laporan rutin (2025) ke alat bantu keputusan langsung (2026) adalah **Verified Fact (`[VF]`)**; dugaan bahwa alur *drill-down* di *workbook* saat ini masih berhenti di level agregat/semi-agregat dan memicu ekspor Excel adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Waktu dari deteksi sinyal hingga ditemukannya akar pemicu (*time-to-diagnose*) memanjang, memicu munculnya versi olahan Excel yang berbeda-beda antar-staf.
- **Cara Memvalidasi:** Menguji langsung interaksi *Dashboard Actions* pada Tableau eksisting dan memeriksa statistik *Export/Download Crosstab* atau menanyakan kebiasaan olah lanjut Excel kepada pengguna.

#### `F-08` — Siklus Umpan Balik Pemantauan-ke-Tindakan (*Monitoring-to-Action Loop*) Belum Tertutup karena Status Tindak Lanjut Akun *Watchlist/LAR* Tercatat Terpisah dari Ekosistem Dashboard
- **Hubungan dengan Masalah Utama (`PRIORITIZE`):** Prioritisasi keputusan operasional menjadi kurang efektif apabila pada minggu berikutnya dashboard kembali menampilkan daftar akun *early-warning* yang sama tanpa keterangan apakah akun tersebut belum disentuh (*unassigned*), sedang dihubungi KSKC (*in follow-up*), dalam proses restrukturisasi/evaluasi jaminan, atau sudah memiliki janji bayar (*promise-to-pay*).
- **Bukti yang Mendukung:** SANF menerapkan pemantauan berkala atas pelanggan *Loan at Risk (LAR)* (`S-01` hlm. 265–266), koordinasi *1st Line Risk Owner* (termasuk 17 KSKC) dengan *2nd Line Risk Management* (`S-01` hlm. 264), serta pada 2026 tengah mengembangkan modul *Account Receivables Handling* dan *Process Automation* (`S-01` hlm. 153–154). `POJK 42/2024` Pasal 27 ayat (1) juga mewajibkan komunikasi eksposur risiko timbal balik antara fungsi bisnis/operasional dan satuan kerja manajemen risiko (`S-16`).
- **Status Fakta atau Hipotesis:** Struktur pemantauan *LAR* lintas lini dan pembangunan modul *AR Handling* 2026 adalah **Verified Fact (`[VF]`)**; dugaan bahwa status tindak lanjut akun prioritas belum terintegrasi visibilitasnya pada dashboard RMIS adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Risiko duplikasi pengecekan antar-unit atau sebaliknya terlewatnya akun berisiko tinggi yang diasumsikan sudah ditangani cabang, serta sulitnya meninjau efektivitas tindak lanjut dini pada rapat evaluasi risiko.
- **Cara Memvalidasi:** Memeriksa mekanisme pencatatan hasil tindak lanjut *LAR/overdue* saat ini (apakah tercatat di modul sistem/log terstruktur yang dapat dibaca *Data Warehouse* atau masih berupa catatan email/notula rapat terpisah).

---

### Kategori 5 — Governance
> **Catatan Selektivitas (`[VF]`):** SANF telah memiliki Piagam Komite Manajemen Risiko (9 Des 2024), Komite Pemantau Risiko, Komite Pengarah TI, serta sertifikasi keamanan informasi `ISO 27001:2022` (`S-01` hlm. 152, 231–237). Maka, kategori *Governance* di sini **tidak** mempersoalkan tata kelola korporat atau keamanan siber, melainkan fokus spesifik pada **tata kelola penerjemahan parameter risiko makro ke metrik operasional mikro di dalam dashboard**.

#### `F-09` — Parameter *Risk Limit & Threshold* Tingkat Korporat Belum Sepenuhnya Diterjemahkan Menjadi Ambang Peringatan Operasional Mikro (*Granular KRI Thresholds*) dan Kamus Metadata Tertanam di Dashboard
- **Hubungan dengan Masalah Utama (`DETECT` & `PRIORITIZE`):** *Risk appetite* dan *risk limit* tingkat korporat (misalnya batas *NPF Neto* `<5%` atau batas rasio tingkat perusahaan) terlalu agregat untuk memicu keputusan operasional harian di tingkat segmen/KSKC. Agar `DETECT` dan `PRIORITIZE` berfungsi tajam, limit korporat perlu dijabarkan menjadi ambang pemicu operasional (*early-warning operational triggers*, misalnya batas toleransi kenaikan *roll-rate* `1–30 DPD` per segmen atau batas eksposur *watchlist* per KSKC) lengkap dengan dokumentasi pemilik indikator dan definisi rumusnya di dalam dashboard.
- **Bukti yang Mendukung:** Komite Manajemen Risiko SANF terbukti meninjau *risk appetite, risk tolerance, risk limit*, dan *threshold* setiap parameter pada 2025 (`S-01` hlm. 234); `POJK 42/2024` Pasal 17 ayat (3b) dan Pasal 21 ayat (1h) mewajibkan pelaporan kepatuhan limit di SIMR serta kaji ulang memadai atas SIMR (`S-16`); kerangka tata kelola data Khatri & Brown (2010) (`S-30`) menekankan domain *metadata* (definisi & pemilik metrik) agar interpretasi ambang batas seragam lintas fungsi.
- **Status Fakta atau Hipotesis:** Eksistensi kaji ulang *risk limit & parameter threshold* di level Komite Manajemen Risiko SANF adalah **Verified Fact (`[VF]`)**; dugaan bahwa ambang batas tersebut belum diturunkan secara granuler ke tampilan operasional sub-segmen/KSKC beserta kamus metadatanya di Tableau adalah **Hipotesis (`[PH]`)**.
- **Dampak Apabila Benar:** Pengguna operasional di KSKC atau analis fungsi tidak memiliki patokan visual yang seragam mengenai kapan pergeseran tunggakan dini dianggap masih dalam fluktuasi normal vs. wajib segera dieskalasi.
- **Cara Memvalidasi:** Memeriksa dokumen matriks parameter KRI/*threshold* RMIS (sejauh yang diizinkan aksesnya bagi intern) dan mencocokkan ketersediaan ambang batas level segmen/cabang serta dokumentasi metadata pada *workbook* Tableau.

---

## 5. Ringkasan Pemetaan Kesembilan Faktor Fishbone terhadap Alur `DETECT → DIAGNOSE → PRIORITIZE`

| Kode | Faktor Kemungkinan Penyebab (`[PH]`) | Kategori Fishbone | Titik Alur Keputusan yang Terdampak |
|---|---|---|---|
| **F-01** | Penjembatan & pelabelan multi-basis metrik (`DPD` kotor vs `DPK/NPF` pokok OJK vs `Stage 2 PSAK 109`) belum eksplisit di tampilan | Data & Metrics | `DETECT` & `DIAGNOSE` |
| **F-02** | Atribut penggerak risiko mikro (*Rule 96*, kohort *6th/9th installment*, relasi grup/*payor*, agunan) belum terhubung penuh di *view* Tableau | Data & Metrics | `DETECT → DIAGNOSE → PRIORITIZE` |
| **F-03** | Hierarki informasi belum memisahkan tajam tampilan pengawasan Eksekutif vs. meja kerja tindakan Operasional/KSKC | Information Design | Prinsip Desain Pendukung `DETECT → DIAGNOSE → PRIORITIZE` |
| **F-04** | Penonjolan visual masih didominasi saldo agregat dibanding pita *threshold* & penanda pengecualian *leading KRI* | Information Design | `DETECT` |
| **F-05** | Analitik tunggakan di dashboard berfokus pada *static snapshot* akhir periode, belum memvisualisasikan *roll-rate* & kohort kritis | Analytical Process | `DETECT` & `DIAGNOSE` |
| **F-06** | Belum tertanamnya formula/matriks prioritisasi akun multi-dimensi (*eksposur x sinyal dini x konteks proyek/jaminan*) | Analytical Process | `PRIORITIZE` |
| **F-07** | Alur *guided drill-down* ke kontrak pemicu terputus sehingga masih memicu ekspor dan olah ulang di Excel | User & Workflow | `DIAGNOSE` |
| **F-08** | Status tindak lanjut akun *watchlist/LAR* tercatat di luar dashboard (*monitoring-to-action loop* belum tertutup) | User & Workflow | `PRIORITIZE` |
| **F-09** | *Risk limit/threshold* tingkat komite belum sepenuhnya diterjemahkan menjadi ambang pemicu operasional mikro & kamus KRI tertanam | Governance | `DETECT` & `PRIORITIZE` |
