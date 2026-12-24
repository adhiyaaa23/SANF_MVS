# Konteks Regulasi OJK dan Kerangka Standar Manajemen Risiko bagi Fungsi RMIS

**Tahap:** Tahap 1 — *Business and Company Research*  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Topik:** *Improving Dashboards for Operational Decision-Making*  
**Tanggal Penyusunan:** 11 Desember 2026  

> **Keterangan Label Integritas Klaim:**  
> Ketentuan perundang-undangan, Peraturan OJK (POJK), Surat Edaran OJK (SEOJK), Peraturan Anggota Dewan Komisioner (PADK), dan standar profesional internasional pada dokumen ini diklasifikasikan sebagai **`[IE]` (*Industry-Level Evidence* — Regulasi & Standar)**. Fakta kepatuhan dan struktur internal SANF yang tercantum dalam laporan resmi perusahaan diberi label **`[VF]` (*Verified Fact*)**.

---

## 1. Lanskap Regulasi OJK Sektor Perusahaan Pembiayaan (Pasca-UU P2SK 2023 s.d. Akhir 2026)

Sejak pengundangan **Undang-Undang Nomor 4 Tahun 2023 tentang Pengembangan dan Penguatan Sektor Keuangan (UU P2SK)** (`S-22`), Otoritas Jasa Keuangan (OJK) melakukan pembaruan menyeluruh atas arsitektur regulasi sektor Lembaga Pembiayaan, Perusahaan Modal Ventura, Lembaga Keuangan Mikro, dan Lembaga Jasa Keuangan Lainnya (**PVML**) `[IE]` (`C-22`, `C-23`, `C-25`, `S-14`, `S-22`). Sepanjang periode **Desember 2024 hingga Desember 2026**, rezim pengaturan manajemen risiko, tata kelola, pelaporan bulanan, penilaian tingkat kesehatan, dan status pengawasan perusahaan pembiayaan diperketat secara signifikan.

Tabel berikut merangkum hierarki regulasi primer OJK yang secara langsung mengatur fungsi **Risk Management Information System (RMIS / SIMR)** dan penyajian informasi pada dashboard manajemen risiko di perusahaan pembiayaan berskala aset di atas Rp1 triliun seperti SANF (Total Aset FY2025 `Rp7,73 triliun` `[VF]`, `C-08`, `S-01`):

| Instrumen Regulasi | Status Keberlakuan (per Des 2026) | Ketentuan Inti yang Mengikat Perusahaan Pembiayaan | Implikasi Langsung bagi RMIS & Dashboard Operasional | Sumber |
|---|---|---|---|---|
| **UU No. 4 Tahun 2023 (UU P2SK)** | Berlaku sejak 12 Januari 2023 | Mengatur usaha jasa pembiayaan pada tingkat undang-undang untuk pertama kalinya serta mengamanatkan penguatan manajemen risiko, tata kelola, sistem informasi pelaporan, dan pelindungan konsumen PVML (`C-23`, `S-14` hlm. 6–7). | Menjadi dasar hukum peningkatan standar pengawasan berbasis risiko dan integritas pelaporan data. | `S-22` |
| **POJK Nomor 42 Tahun 2024** (*Penerapan Manajemen Risiko bagi PVML*) | **Berlaku penuh**; mencabut pemberlakuan `POJK 44/POJK.05/2020` bagi Perusahaan Pembiayaan (Pasal 45) | - Wajib mengelola **8 jenis risiko**: Strategis, Operasional, Kredit, Pasar, Likuiditas, Hukum, Kepatuhan, dan Reputasi (Pasal 4 ayat 1).<br>- Wajib menerapkan **Sistem Informasi Manajemen Risiko (SIMR)** yang andal & tepat waktu (Pasal 2 ayat 2c, Pasal 15–17).<br>- PVML beraset `>Rp250 miliar` wajib membentuk Komite Manajemen Risiko & Satuan Kerja Manajemen Risiko independen (Pasal 24–26).<br>- Wajib melakukan evaluasi berkala atas **validitas data** dan akurasi model risiko (Pasal 26 ayat 4g) serta sistem pengendalian internal yang **secara tepat waktu mendeteksi penyimpangan** (Pasal 20–21). | **Mandat utama RMIS:** Dashboard risiko wajib memantau eksposur keseluruhan/per risiko/per aktivitas fungsional, kepatuhan terhadap *risk limit*, realisasi vs target, serta mendukung deteksi dini penyimpangan. | `S-16` |
| **POJK Nomor 4/POJK.05/2021 & SEOJK Nomor 22/SEOJK.05/2021** (*Manajemen Risiko TI LJKNB*) | Berlaku sejak Maret / Agustus 2021 | - LJKNB beraset `>Rp1 triliun` wajib memiliki **Komite Pengarah TI** (Pasal 8) serta **Pusat Data & Pusat Pemulihan Bencana (DRC)** di Indonesia (Pasal 22–23).<br>- Wajib menjaga kerahasiaan, integritas, dan ketersediaan informasi serta hak akses pangkalan data sesuai wewenang (Pasal 1 angka 8, Pasal 17).<br>- `SEOJK 22/2021` (hlm. 10) mewajibkan uji akurasi migrasi data, pertimbangan *parallel run*, kepastian integritas pangkalan data, dan **melarang *patching data* langsung di server produksi**. | Menuntut kontrol rekonsiliasi data yang ketat saat SANF mengimplementasikan modul *core system* baru *Productive Financing* (2026) serta *role-based access control* pada dashboard Tableau. | `S-17` |
| **POJK Nomor 35/POJK.05/2018 jo. POJK 7/POJK.05/2022 & POJK Nomor 46 Tahun 2024** (*Penyelenggaraan Usaha, Pengembangan & Penguatan PP*) | Berlaku aktif (pembaruan Desember 2024) | Mengatur klasifikasi kegiatan usaha (Investasi, Modal Kerja, Multiguna), 5 kolektibilitas kualitas piutang (*Lancar*, *DPK*, *Kurang Lancar*, *Diragukan*, *Macet*), batas maksimum **Rasio NPF Neto `5%`**, batas maksimum ***Gearing Ratio* `10 kali`**, Batas Maksimum Pemberian Pembiayaan (BMPP), dan ekuitas minimum `Rp100 miliar`. | Definisi indikator kualitas piutang, eksposur grup (BMPP), NPF, dan *gearing* pada dashboard RMIS wajib selaras 100% dengan formula prudensial OJK. | `S-18` |
| **POJK Nomor 48 Tahun 2024** (*Tata Kelola yang Baik bagi PVML*) | Berlaku (ditetapkan 30 Desember 2024; menggantikan `POJK 30/2014` jo. `29/2020`) | Mewajibkan PVML beraset `>Rp250 miliar` membentuk Komite Audit, **Komite Pemantau Risiko**, dan Komite Remunerasi & Nominasi di bawah Dewan Komisaris (Pasal 67), pemisahan fungsi *Three Lines of Defense*, serta keterbukaan dan keandalan pelaporan manajemen internal. | Mengharuskan konsistensi informasi (*single source of truth*) antara dashboard pemantauan operasional harian dan laporan berkala ke Direksi serta Dewan Komisaris. | `S-19` |
| **PADK Nomor 45/PADK.06/2025** (*Laporan Bulanan Perusahaan Pembiayaan*) | Berlaku (ditetapkan 23 Desember 2025; menyempurnakan `SEOJK 3/2016` jo. `26/2019`) | Mewajibkan penyampaian Laporan Bulanan secara daring ke sistem pelaporan OJK (APOLO) **paling lambat tanggal 10 bulan berikutnya** (Lampiran Bab II angka 1), mencakup rincian granuler portofolio per skema, kolektibilitas, sektor ekonomi, lokasi, pendanaan, dan rasio keuangan, disertai sanksi atas keterlambatan/kesalahan. | Menciptakan siklus *cut-off* dan validasi kualitas data bulanan yang ketat (`T+10` hari kalender), sehingga anomali data harus terdeteksi dini melalui dashboard kualitas data sebelum tanggal pelaporan. | `S-20` |
| **POJK Nomor 20 Tahun 2026 & POJK Nomor 21 Tahun 2026** (*Status Pengawasan & Penilaian Tingkat Kesehatan PVML*) | Berlaku (diterbitkan tahun 2026; Siaran Pers `SP 248/DKPU/OJK/XII/2026`) | - `POJK 21/2026` menyatukan penilaian **Tingkat Kesehatan** tahunan/sewaktu-waktu atas **5 faktor**: Permodalan, Kualitas Piutang Pembiayaan, Rentabilitas, Likuiditas, dan Manajemen (terintegrasi dengan penilaian sendiri profil risiko `POJK 42/2024` Pasal 33 ayat 7).<br>- `POJK 20/2026` menetapkan pemicu kuantitatif & kualitatif eskalasi status pengawasan (*Normal*, *Intensif*, *Khusus*). | Pemburukan KRI operasional atau kelemahan tata kelola SIMR tidak hanya berdampak finansial, tetapi juga dapat menurunkan Peringkat Komposit Tingkat Kesehatan dan memicu tindakan pengawasan OJK. | `S-21` |
| **Roadmap Pengembangan dan Penguatan Perusahaan Pembiayaan 2024–2028** | Fase 2 aktif (`2026–2027`: *Konsolidasi dan Menciptakan Momentum*) | Menekankan 4 pilar penguatan (ketahanan & daya saing, pengembangan elemen ekosistem, akselerasi transformasi digital, penguatan pengaturan/pengawasan/perizinan), termasuk pembangunan **panduan *SupTech* & *RegTech***, ekosistem mitigasi risiko *ex-ante* (SLIK, Pefindo, Rapindo), dan optimalisasi pusat data internal *ex-post* untuk penagihan (`S-14` hlm. 33, 58, 80–83). | Mendorong integrasi data internal dan eksternal serta kesiapan infrastruktur RMIS menghadapi pengawasan OJK berbasis teknologi informasi (*data-driven supervision*). | `S-14` |

---

## 2. Bedah Mandat Spesifik Sistem Informasi Manajemen Risiko (SIMR) dalam POJK Nomor 42 Tahun 2024

Sebagai regulasi inti yang paling relevan dengan posisi **Risk Management Information System Intern**, **POJK Nomor 42 Tahun 2024** (`S-16`) merumuskan standar fungsional dan tata kelola yang wajib dipenuhi oleh sistem informasi dan dashboard risiko perusahaan pembiayaan `[IE]` (`C-23`):

1. **Keandalan, Akurasi, dan Ketepatan Waktu SIMR (Pasal 15 ayat 2):**
   Pelaksanaan proses identifikasi, pengukuran, pengendalian, dan pemantauan risiko wajib didukung oleh:
   - *(huruf a)* **Sistem informasi Manajemen Risiko yang tepat waktu**; dan
   - *(huruf b)* **Laporan yang akurat dan informatif mengenai kondisi keuangan, kinerja aktivitas fungsional, dan eksposur Risiko PVML**.
2. **Evaluasi Sumber Data dan Penyesuaian Sistem Pelaporan saat Kegiatan Usaha Berubah (Pasal 16 ayat 2 & ayat 4):**
   - Dalam pengukuran risiko, perusahaan wajib melakukan **evaluasi secara berkala terhadap kesesuaian asumsi, sumber data, dan prosedur** yang digunakan (Pasal 16 ayat 2a) serta menyesuaikan pengukuran bila terjadi perubahan kegiatan usaha atau faktor risiko yang material (Pasal 16 ayat 2b).
   - Dalam pemantauan risiko, perusahaan wajib melakukan evaluasi eksposur risiko dan **penyesuaian proses pelaporan apabila terdapat perubahan material pada kegiatan usaha, faktor risiko, teknologi informasi, dan/atau SIMR** (Pasal 16 ayat 4b). Ketentuan ini sangat relevan dengan ekspansi SANF pada tahun 2026 ke modul *core system* baru *Productive Financing* (`C-16`, `S-01`).
3. **Kompetensi SDM dan Tiga Cakupan Minimum Laporan SIMR (Pasal 17 ayat 1, ayat 3, dan ayat 4):**
   - SIMR wajib didukung oleh SDM yang memiliki kompetensi di bidang sistem informasi manajemen risiko (Pasal 17 ayat 1).
   - Laporan atau informasi yang dihasilkan SIMR **paling sedikit wajib mencakup**:
     1. **Eksposur Risiko** (baik secara komposit maupun per jenis risiko dan aktivitas fungsional);
     2. **Kepatuhan terhadap kebijakan dan prosedur Manajemen Risiko serta penetapan limit Risiko**; dan
     3. **Realisasi pelaksanaan Manajemen Risiko dibandingkan dengan target yang ditetapkan**.
   - Informasi dari SIMR wajib disampaikan secara rutin kepada Direksi (Pasal 17 ayat 4) dan menjadi basis laporan profil risiko kepada Komite Manajemen Risiko serta OJK yang wajib memuat materi yang konsisten/sama (Pasal 34 ayat 2).
4. **Deteksi Dini Penyimpangan, Validasi Data Model, dan Pengujian SIMR (Pasal 20, Pasal 21, Pasal 26, Pasal 27):**
   - Sistem pengendalian internal paling sedikit wajib **mampu secara tepat waktu mendeteksi kelemahan dan penyimpangan yang menyebabkan atau memengaruhi eksposur Risiko** serta memastikan tersedianya informasi keuangan dan manajemen yang **lengkap, akurat, tepat guna, dan tepat waktu** (Pasal 20 ayat 1 & ayat 2c).
   - Satuan Kerja Manajemen Risiko berwenang dan bertanggung jawab **mengevaluasi akurasi model dan validitas data yang digunakan untuk mengukur Risiko** serta memberikan rekomendasi kepada fungsi bisnis dan operasional (Pasal 26 ayat 4g–h), sementara fungsi bisnis dan operasional **wajib menginformasikan eksposur risiko** kepada Satuan Kerja Manajemen Risiko (Pasal 27 ayat 1).
   - Fungsi audit internal wajib melakukan **pengujian dan kaji ulang yang memadai terhadap SIMR** (Pasal 21 ayat 1h & ayat 2).
5. **Konsekuensi Sanksi Administratif (Pasal 18):**
   Pelanggaran atas kewajiban SIMR (Pasal 15 ayat 1–2, Pasal 16, Pasal 17 ayat 1) diancam sanksi administratif mulai dari peringatan tertulis, pembatasan/pembekuan kegiatan usaha, penurunan hasil penilaian tingkat risiko/tingkat kesehatan, pencatatan rekam jejak pihak utama, hingga denda administratif. Ketatnya penegakan OJK terlihat dari pengenaan sanksi administratif pada `11` hingga `24` perusahaan pembiayaan setiap kali rilis pengawasan bulanan RDKB sepanjang Desember 2025 – November 2026 `[IE]` (`C-22`, `S-09`, `S-10`).

---

## 3. Keselarasan dengan Kerangka Standar Profesional Internasional

Selain kepatuhan regulasi domestik OJK, perancangan dashboard RMIS yang baik merujuk pada tiga kerangka standar profesional internasional (di mana Laporan Tahunan SANF 2025 hlm. 257 juga menyatakan perujukan pada standar manajemen risiko yang berlaku `[VF]`, `S-01`):

1. **COSO *Enterprise Risk Management — Integrating with Strategy and Performance* (2017) (`S-23`):**
   Komponen kelima COSO ERM (*Information, Communication, and Reporting*, Prinsip 18–20) menekankan bahwa organisasi harus memanfaatkan sistem informasi dan teknologi untuk menangkap data terstruktur/tidak terstruktur dari sumber internal maupun eksternal, serta menyajikannya dalam pelaporan risiko dan kinerja yang disesuaikan dengan kebutuhan pengambil keputusan di setiap tingkatan `[IE]` (`C-26`).
2. **ISO 31000:2018 (*Risk Management — Guidelines*) (`S-23`):**
   Menempatkan *Monitoring and Review* serta *Recording and Reporting* sebagai mekanisme umpan balik berkelanjutan yang melekat langsung pada proses operasional—bukan sekadar aktivitas kepatuhan dokumentasi di akhir tahun `[IE]` (`C-26`). *(Catatan transparansi: rujukan ISO 31000 terbatas pada struktur pedoman standar publik yang terverifikasi tanpa mengklaim kutipan halaman teks berbayar).*
3. **BCBS 239 — *Principles for Effective Risk Data Aggregation and Risk Reporting* (2013 & *Progress Report* d559, November 2023) (`S-24`):**
   > **Penegasan Konteks Sektoral:** BCBS 239 diterbitkan oleh *Basel Committee on Banking Supervision* untuk perbankan sistemik, sehingga **bukan regulasi yang mengikat secara hukum bagi perusahaan pembiayaan nonbank**. Namun, 14 prinsip BCBS 239 digunakan secara luas sebagai **tolok ukur praktik terbaik lintas-sektor (*cross-sector best-practice benchmark*)** untuk arsitektur RMIS `[IE]` (`C-26`):
   - **Kapabilitas Agregasi Data Risiko (Prinsip 3–6):** *Accuracy and Integrity* (data teragregasi secara otomatis dengan ketergantungan minimal pada proses manual dan terekonsiliasi dengan data akuntansi), *Completeness* (mencakup seluruh eksposur material termasuk konsentrasi grup/sektor), *Timeliness* (frekuensi pembaruan mampu memenuhi kebutuhan keputusan normal maupun kondisi tekanan siklikal), dan *Adaptability* (kemampuan kustomisasi, pemfilteran, dan *drill-down* sesuai kebutuhan pengguna).
   - **Praktik Pelaporan Risiko (Prinsip 7–11):** *Accuracy* (validasi silang otomatis), *Comprehensiveness*, *Clarity and Usefulness* (menyeimbangkan data kuantitatif, batas *risk appetite/limit*, dan konteks tindakan yang dipersonalisasi menurut peran penerima laporan), *Frequency*, dan *Distribution* (distribusi aman sesuai kewenangan akses).

---

## 4. Sintesis: Penerjemahan Regulasi Menjadi Kebutuhan Fungsional Dashboard RMIS SANF

Berdasarkan pemetaan regulasi OJK dan standar profesional di atas terhadap fakta bisnis SANF `[VF/IE]`, sebuah dashboard RMIS yang patuh regulasi sekaligus efektif bagi pengambilan keputusan operasional harus memenuhi enam kapabilitas desain:

1. **Konsistensi Definisi (*Single Source of Truth*):** Setiap indikator risiko pada dashboard (misalnya *outstanding* pembiayaan, *aging bucket* DPK/NPF, eksposur sektor, *gearing*) harus memiliki definisi rumus dan sumber tabel yang jelas agar konsisten antara analisis operasional, laporan Komite Manajemen Risiko (`POJK 42/2024` Pasal 34 ayat 2), laporan keuangan (`PSAK 109`), dan pelaporan bulanan APOLO (`PADK 45/PADK.06/2025`).
2. **Kontrol Validasi & Rekonsiliasi Lintas Sistem:** Memiliki indikator kesehatan kualitas data (*data completeness & reconciliation checks*) tanpa manipulasi/*patching* manual di lingkungan produksi (`SEOJK 22/SEOJK.05/2021`), terlebih saat SANF mengintegrasikan modul baru *Productive Financing* pada 2026 (`C-16`, `S-01`).
3. **Visibilitas Kepatuhan Limit Risiko & Realisasi vs Target:** Menampilkan posisi eksposur aktual berdampingan secara visual dengan ambang batas *risk appetite / risk limit* dan target kinerja sesuai mandat eksplisit `POJK 42/2024` Pasal 17 ayat (3).
4. **Kemampuan Deteksi Dini (*Early Warning*):** Menonjolkan pergeseran kualitas piutang sebelum jatuh ke NPF (seperti pergerakan *bucket* DPK dan kohort angsuran ke-6/ke-9 di tengah siklus sektor tambang) guna memenuhi mandat deteksi penyimpangan tepat waktu pada `POJK 42/2024` Pasal 20 ayat (1).
5. **Pemisahan Hierarki Informasi & Hak Akses Berbasis Kewenangan:** Mengatur tampilan dan otorisasi data berdasarkan peran jabatan dan cakupan wilayah KSKC (*row-level security*) sesuai ketentuan keamanan pangkalan data `POJK 4/POJK.05/2021` Pasal 1 angka 8 dan Pasal 17.
6. **Jejak Audit & Evaluasi Berkala SIMR:** Menyediakan dokumentasi metadata, tanggal/waktu pembaruan terakhir (*data freshness timestamp*), serta log pemanfaatan yang mendukung pengujian dan kaji ulang SIMR oleh fungsi pengendalian dan audit internal (`POJK 42/2024` Pasal 21 ayat 1h).
