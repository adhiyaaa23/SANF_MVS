# Presentation Design Notes — Spesifikasi Visual dan Tujuan Analitis Setiap Slide

**Proyek:** SANF Case Study — Risk Management Information System (RMIS) Intern  
**File Presentasi:** `07_Presentation/Final_Presentation.pptx`  
**Rasio & Resolusi Kanvas:** Widescreen `16:9` (`13,333 inci × 7,500 inci` / `1920 × 1080 px` untuk rekaman video)  

---

## 1. Sistem Desain Korporat (*Corporate Financial Design System*)

1. **Tema & Latar Belakang Dominan Terang:**
   - Slide Isi (`Slide 1` s.d. `Slide 6`) dan `References` menggunakan latar belakang terang bersih **`#F8FAFC` (Cool Off-White)** dengan kartu konten **`#FFFFFF` (Pure White)** berbingkai tipis **`#CBD5E1`**, sehingga kontras keterbacaan sangat tinggi pada rekaman video kompresi *screen-recording* (Zoom/OBS).
   - *Cover Slide* menggunakan aksen struktural *Navy Header Band* terukur di atas kanvas terang modern agar tetap konsisten bernuansa korporat jasa keuangan yang bersih.
2. **Palet Warna Proporsional & Terkendali (Tanpa Warna Risiko Berlebihan):**
   - **Primary Corporate Navy (`#0F294A`):** Header utama, *action title*, identitas merek korporat, dan kerangka struktural.
   - **Financial Royal Blue (`#1D5B9B`):** Tahap `DIAGNOSE`, elemen analitik sekunder, dan grafik batang pembanding.
   - **Analytical Teal (`#0D8A8A`):** Tahap `DETECT` (*Minimum Viable Solution*), lencana bukti terverifikasi `[VF]`, dan indikator konsistensi.
   - **Controlled Risk Accents (Hanya 2 tingkat peringatan agar bebas kebisingan visual):** Warm Amber **`#D97706`** untuk pita *Watch / Hipotesis `[PH]`* dan Deep Crimson-Slate **`#B91C1C`** secara hemat khusus penanda prioritas tinjauan tertinggi (`P1` / *Action*).
   - **Neutral Slate Typography:** `#1E293B` (teks utama), `#475569` (sub-poin), dan `#64748B` (catatan kaki sitasi `[S-xx]`).
3. **Tipografi & Keterbacaan Video:**
   - Keluarga huruf konsisten: **Segoe UI / Calibri Corporate Sans** (tersedia *native* di Microsoft PowerPoint Windows sehingga tidak terjadi pergeseran huruf saat dibuka oleh penguji).
   - Hirarki ukuran huruf: Judul Cover `26–28 pt Bold`; *Action Title* tiap slide `17–18 pt Bold`; Subjudul Kartu `11,5–13 pt Bold`; Isi poin ringkas `9,5–11 pt Regular`; Catatan kaki sitasi `7,5–8,5 pt` (khusus daftar URL lengkap pada slide *References* `7,5–8 pt` dua kolom rapi).
4. **Kepatuhan Logo & Keaslian Objek Editable:**
   - **Tanpa Logo Tidak Resmi:** Tidak memasang file logo SANF karena aset vektor resmi berlisensi tidak disertakan dalam paket studi kasus; identitas disajikan lewat tipografi korporat bersih `PT SURYA ARTHA NUSANTARA FINANCE`.
   - **Struktur Editable Asli PowerPoint:** Seluruh kartu, *action title*, tabel perbandingan, diagram alur panah, kotak KPI, matriks, dan catatan kaki dibangun menggunakan objek *native PowerPoint shapes, text frames, dan tables* (`python-pptx`) sehingga dapat diklik dan diedit langsung per teks/kotak—bukan gambar penuh satu slide. Grafik kuantitatif dan panel *illustrative mockup* disematkan sebagai komponen visual beresolusi tinggi (`300 DPI`) berdampingan dengan komponen teks PowerPoint yang dapat diedit.

---

## 2. Tujuan Analitis & Tata Letak per Slide

| Slide | Pesan Utama Satu Kalimat | Komponen Visual & Analitis | Tujuan bagi Penilai (HR, User Risk, Atasan RMIS) |
|---|---|---|---|
| **Cover** *(Di luar isi)* | Judul utama & identitas ringkas studi kasus RMIS SANF. | Pita aksen vertikal Navy–Teal, judul utama yang tegas, subjudul topik & alur `DETECT → DIAGNOSE → PRIORITIZE`, 3 kartu ringkas tahapan solusi, serta baris identitas ringkas (*Nama, Fungsi RMIS, & SANF* — tanpa tabel profil panjang agar tidak berulang dengan Slide 1). | Memberikan tampilan pembuka eksekutif yang bersih tanpa duplikasi perkenalan dengan Slide 1. |
| **Slide 1** *(Isi 1/6)* | Bisnis pembiayaan produktif B2B SANF menuntut dashboard RMIS yang melayani level eksekutif dan operasional. | Tata letak **3 Kolom Kartu Setara**: (1) Profil & Perangkat Statistika Kandidat, (2) Arsitektur Portofolio Produktif SANF (`Rp8,82T` bruto; `100%` investasi & modal kerja pada pokok OJK; `17 KSKC`), (3) Mandat RMIS (*Data Warehouse* + Tableau *Executive vs Operational*). | Membuktikan kandidat tidak menghafal profil umum, melainkan mengaitkan langsung skala B2B *high-ticket* dan struktur `231` SDM dengan fungsi RMIS. |
| **Slide 2** *(Isi 2/6)* | Pergerakan risiko kredit SANF terkonsentrasi di lapisan pra-NPF di tengah momentum Inisiatif TI #6 2026. | **Kiri:** 4 Kartu Bukti Terpilih (`59%` Tambang & `23%` Transportasi; `DPK +77,82%` & `1–30 DPD +44,93%`; `NPF Gross 0,56%` vs Industri `2,94%`; Inisiatif TI #6 2026). **Kanan:** Grafik analitis perbandingan pertumbuhan eksposur dini FY24–FY25 (`300 DPI`) + Tabel Pemisahan Epistemik (`[VF]`, `[IE]`, *Improvement Opportunity*, `[PH]`). | Memperlihatkan ketajaman membaca laporan keuangan auditan (`DPD` bruto vs `DPK/NPF` pokok OJK vs referensi `Stage 2`) tanpa klaim kausal semu maupun tuduhan negatif. |
| **Slide 3** *(Isi 3/6)* | Merumuskan satu peluang penguatan spesifik beserta batasan ruang lingkup proyek intern. | **Atas:** Diagram panah horizontal **`Business Context → Improvement Opportunity → Operational Decision Challenge`**. **Tengah:** Kotak *Problem Statement* & *Research Question* berdampingan. **Bawah:** 2 Kartu ringkas (*Urgensi & Potensi Konsekuensi* vs *Batasan In-Scope / Out-of-Scope Intern*). | Menunjukkan kedisiplinan perumusan masalah, pemahaman regulasi `POJK 42/2024`, dan kesadaran batas wewenang mahasiswa magang. |
| **Slide 4** *(Isi 4/6)* | Tiga *Root Cause Hypotheses* (`RCH-1..3`) diturunkan sistematis melalui *Fishbone* dan *5 Whys*. | **Kiri:** Visual ringkas *Simplified Fishbone Spine* (5 kategori → kepala masalah) yang menyoroti faktor relevan saja. **Kanan:** 3 Kartu berjenjang (`RCH-1` `DETECT`, `RCH-2` `DIAGNOSE`, `RCH-3` `PRIORITIZE`) berlabel **`[HIPOTESIS — PERLU VALIDASI]`** + pita bawah *Rencana Baseline Audit Minggu 1–2*. | Membuktikan solusi tidak muncul tiba-tiba, melainkan berakar pada analisis sistematis yang jujur membedakan fakta dari hipotesis internal. |
| **Slide 5** *(Isi 5/6 — Inti)* | Solusi *Integrated Risk Monitoring & Action Prioritization Dashboard* menutup rantai keputusan secara modular & aman. | **Kiri-Atas:** 3 Kolom Modul `DETECT [MVS] → DIAGNOSE → PRIORITIZE`. **Kiri-Bawah:** Tabel ringkas *Weighted Scoring* Alternatif A (`3,95`), B (`3,30`), C (`4,00` — *A-First Gating*) + 5 Lencana Pagar Tata Kelola. **Kanan:** Panel Mockup Konseptual berlabel tegas **`Illustrative Dashboard — Synthetic Data`** (menampilkan *Roll-Rate/Watch-Action*, *Segment Drill-Down*, & *Matriks 3×3 P1–P4*). | Menunjukkan kemampuan menerjemahkan konsep Statistika (*roll-rate*, *conditional vintage* non-factoring, persentil, matriks aturan 2-kolom) menjadi produk sistem informasi pendukung keputusan manusia. |
| **Slide 6** *(Isi 6/6)* | Roadmap bergerbang, 4 KPI konsisten matematis, dan mitigasi risiko membuktikan solusi siap diuji. | Tata letak **Grid 2×2 Seimbang**: **(A)** Diagram *Dual-Track Roadmap* (3 Bln MVS vs 6 Bln Full + *Decision Gates*), **(B)** 4 Kartu Formula KPI Utama (`Precision`, `Exposure-Weighted Recall`, `Median Lead Time` operasional, `Roll-Rate Consistency <=0,01%`) + baris KPI lanjutan, **(C)** Tabel padat 5 Risiko Kunci & Mitigasi (*Estimasi Proyek*), **(D)** 5 Poin *Expected Functional Impact* non-rekayasa. | Menjawab pertanyaan praktis manajer RMIS & penguji risiko: *"Apakah bisa selesai dalam masa magang, bagaimana mengukur keberhasilannya, dan bagaimana menjaga privasi serta akurasinya?"* |
| **References** *(Di luar isi)* | Ketertelusuran penuh seluruh sumber primer, regulasi, statistik, dan literatur. | Daftar pustaka 2 kolom terstruktur untuk 16 sumber terverifikasi (`[S-01]` s.d. `[S-30]` terpilih) dengan penanda **Publikasi vs. Periode Data** dan URL/DOI aktif. | Memenuhi standar integritas akademik dan profesional tertinggi. |
