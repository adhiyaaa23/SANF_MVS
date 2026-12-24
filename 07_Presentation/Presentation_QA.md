# Presentation QA — Laporan Pemeriksaan Kualitas Akhir & Evaluasi Multi-Perspektif

**Proyek:** SANF Case Study — Risk Management Information System (RMIS) Intern  
**Kandidat:** Muhammad Ad'hiya Hartono — Program Studi Statistika, Universitas Brawijaya  
**File yang Diaudit:** `Final_Presentation.pptx`, `Final_Presentation.pdf`, `slide_previews/Slide_01.png` s.d. `Slide_08.png`, `Presentation_Content.md`, `Speaker_Script.md`, `References.md`, `Presentation_Design_Notes.md`, dan `06_Implementation_and_Evaluation/KPI_Framework.md` (`v1.1`).  
**Tanggal Audit:** 11 Desember 2026  

---

## 1. Pemeriksaan 14 Kriteria Wajib Quality Control (Bagian H)

| No | Kriteria Pemeriksaan Wajib | Status | Bukti Verifikasi Aktual |
|---:|---|---|---|
| 1 | Cover dan References tidak dihitung sebagai enam slide isi | **LULUS** | `Slide 1` (*Cover*) dan `Slide 8` (*References*) dipisahkan secara struktural dan diberi penanda halaman terpisah dari `Isi 1 / 6` s.d. `Isi 6 / 6`. |
| 2 | Jumlah slide isi tidak melebihi enam | **LULUS** | Tepat **6 slide isi** (`Slide 2` s.d. `Slide 7` pada `.pptx`, berlabel `SLIDE 1 OF 6` s.d. `SLIDE 6 OF 6`), total keseluruhan `8` slide. |
| 3 | Durasi *speaker script* kurang dari 10 menit | **LULUS** | Audit hitung kata otomatis (`generate_visual_assets.py` & `qa_check.py`) mencatat tepat **`1.080 kata bicara`** (di luar penanda arahan `[...]`), setara **`8,18–8,85 menit`** pada kecepatan bicara profesional `122–132 kata/menit` plus jeda transisi slide (mengikuti alokasi tabel `540 detik = 9 menit`, aman `< 10 menit`). |
| 4 | Seluruh klaim penting mempunyai sumber | **LULUS** | Setiap slide isi memuat sitasi spesifik `[S-01]` s.d. `[S-30]` di bagian bawah slide dan di dalam kartu bukti, terhubung penuh ke `References.md`, `bibliography.md`, dan `claim_register.md` (`C-01` s.d. `C-50`). |
| 5 | Tidak ada angka yang dibuat-buat | **LULUS** | Seluruh angka bisnis/keuangan SANF (`Rp8.818.531 juta`, `Rp7.813.276 juta`, `59%` tambang, `23%` transportasi, `1–30 DPD` `+44,93%`, `DPK` `+77,82%` ke `Rp155.167 juta`, `NPF Gross` `0,56%`, `Stage 2` `Rp241.365 juta`, `231` karyawan, `17 KSKC`) terverifikasi primer dari `[S-01]` dan `[S-02]`; tidak ada satu pun *baseline* KPI internal yang dikarang. |
| 6 | Seluruh fakta dan hipotesis dibedakan | **LULUS** | Label `[VF]` (*Verified Fact*), `[IE]` (*Industry/Regulatory Evidence*), dan `[PH]` (*Problem Hypothesis / Improvement Opportunity*) dicantumkan eksplisit pada kartu slide, tabel pemisahan epistemik Slide 2, kartu `RCH-1..3` Slide 4, dan *speaker script*. |
| 7 | Tidak ada klaim bahwa dashboard konseptual adalah dashboard aktual SANF | **LULUS** | Panel visual pada Slide 5 memuat pita judul mencolok **`ILLUSTRATIVE DASHBOARD — SYNTHETIC DATA (Conceptual RMIS Prototype | Not Actual SANF Dashboard)`** beserta catatan penjelas di bawahnya. |
| 8 | Semua istilah `DPD`, `DPK`, `NPF`, dan `Stage 2 PSAK 109` digunakan secara tepat | **LULUS** | `DPD` digunakan untuk hari keterlambatan piutang bruto; `DPK` (`11–90 DPD` + kualitatif) & `NPF` (`>90 DPD`) untuk kolektibilitas pokok OJK; `Stage 2 PSAK 109` dipisahkan tegas sebagai klasifikasi akuntansi referensi resmi dan tidak disamakan dengan ambang operasional `31 DPD`. |
| 9 | KPI yang ditampilkan memiliki formula konsisten | **LULUS** | Keempat KPI utama pada Slide 6 selaras 100% dengan `KPI_Framework.md v1.1`: *Alert Precision*, *Exposure-Weighted Recall* berbasis episode tunggal (+ *Count-Based Recall*), *Median Lead Time* menuju `DPD >= 31 hari` operasional, dan *Roll-Rate Consistency* dengan *Relative Reconciliation Error* `<= 0,01%` (& aturan saldo nol). |
| 10 | Tidak ada elemen visual yang terpotong atau bertumpuk | **LULUS** | Diverifikasi langsung melalui inspeksi piksel atas 8 file gambar `Slide_01.png` s.d. `Slide_08.png` (`1920 × 1080 px`) yang dirender langsung oleh Microsoft PowerPoint. |
| 11 | Ukuran teks dapat terbaca pada video presentasi | **LULUS** | *Action title* `15,6 pt Bold`, judul kartu `8,6–10,2 pt Bold`, teks isi utama `7,8–9,8 pt`, dan daftar referensi dinaikkan ke `8,0–8,2 pt` di atas latar belakang terang kontras tinggi (`#FFFFFF` / `#F8FAFC`). |
| 12 | Tidak terdapat slide yang terlalu penuh | **LULUS** | Setiap slide dibatasi pada satu pesan utama (*Action Title*) dengan pembagian zona kartu/tabel berjarak bersih (*whitespace* tepi `0,45 inci`) tanpa paragraf esai panjang. |
| 13 | Narasi memiliki alur logis dari masalah hingga solusi | **LULUS** | Benang merah terjaga utuh: *Konteks B2B SANF (Slide 1) → Bukti Pergerakan Pra-NPF & Inisiatif TI #6 (Slide 2) → Rumusan Peluang Penguatan (Slide 3) → RCH-1..3 via Fishbone/5 Whys (Slide 4) → Solusi Modular `DETECT–DIAGNOSE–PRIORITIZE` (Slide 5) → Roadmap, KPI, & Mitigasi Risiko (Slide 6)*. |
| 14 | Batasan lingkup inisiatif fungsi RMIS & tata kelola dipertahankan | **LULUS** | Identitas pelamar posisi RMIS Intern dipertahankan jujur pada perkenalan diikuti transisi simulasi peran fungsi RMIS SANF; `DETECT` dikunci sebagai MVS mandiri, akses *read-only*, tanpa modifikasi *core system*, tanpa aplikasi *write-back*, matriks 3×3 bukan kebijakan resmi SANF, dan tanpa keputusan kredit otomatis (`Employee_Perspective_Revision_Report.md`). |

---

## 2. Catatan Kekurangan yang Ditemukan Saat Audit dan Perbaikan yang Telah Diterapkan

Sesuai prinsip pemeriksaan kualitas kritis (tidak sekadar menyatakan hasil sudah baik), berikut adalah **tiga kelompok temuan nyata** selama proses pembuatan Checkpoint 6 beserta koreksi yang telah diterapkan sebelum rilis final:

1. **Temuan Audit Formula KPI Pra-Slide (`KPI_Framework.md v1.0 → v1.1`):**
   - *Masalah:* Pada versi awal Checkpoint 5, `KPI-A2` mencantumkan target *exposure-weighted* tetapi baru menuliskan satu rumus *count-based*; `KPI-A4` masih menyebut `31 DPD / backstop Stage 2` secara berdampingan; `KPI-A5` memakai persamaan eksak `|E_view - E_DW| = 0` sementara teks target mengizinkan toleransi pembulatan `0,01%` tanpa aturan penyebut nol; dan `KPI-C2` menamai rumus kesamaan tepat sebagai *Exact/Adjacent Agreement*.
   - *Perbaikan:* Seluruh empat definisi dan rumus diperbaiki secara matematis pada `KPI_Framework.md v1.1` (dilengkapi *Changelog* §6) dan disinkronkan langsung ke tabel KPI Slide 6.
2. **Temuan Durasi Naskah Bicara Iterasi Pertama (`Speaker_Script.md`):**
   - *Masalah:* Pengukuran jumlah kata terprogram pada draf pertama menghasilkan `1.312 kata bicara` (`~9,94 menit` pada `132 kata/menit`), yang terlalu dekat dengan batas atas maksimal `10 menit` sehingga menyisakan sedikit ruang bagi intonasi alami.
   - *Perbaikan:* Kalimat berulang dipadatkan tanpa menghilangkan satu pun substansi bukti, metode Statistika, maupun batas tata kelola, menurunkan jumlah kata ke **`1.080 kata bicara`** (`~8,2–8,9 menit`) yang sangat nyaman untuk rekaman video 9 menit.
3. **Temuan Inspeksi Visual Render PowerPoint Iterasi Pertama (`Slide_03.png`, `Slide_06.png`, `Slide_07.png`, `Slide_08.png`):**
   - *Masalah:* Pada render PNG pertama dari PowerPoint, ditemukan: (a) margin kiri sub-grafik horizontal sektor di Slide 2 memotong ~2 piksel huruf awal label sumbu; (b) judul sub-kotak `2. DIAGNOSE` dan teks kolom kanan tabel antrean di dalam *mockup* Slide 5 terlalu rapat ke garis bingkai kanan; (c) notasi `Median_{e∈TP}` pada tabel KPI Slide 6 masih menyisakan kurung kurawal mentah `{}`; dan (d) ukuran huruf daftar pustaka di Slide 8 (`7,3 pt`) masih memiliki ruang kosong bawah yang bisa dimanfaatkan.
   - *Perbaikan:* Margin kiri grafik diperlebar (`left=0.19`), koordinat & lebar teks dalam *mockup* Slide 5 ditata ulang, notasi formula Slide 6 dirapikan menjadi `Median(t_event,op − t_alert), e ∈ TP`, bayangan bawaan (*default drop shadow*) dinonaktifkan agar kartu lebih tajam, dan huruf Slide References dinaikkan ke `8,0–8,2 pt`. Render ulang PNG kedua mengonfirmasi seluruh masalah teratasi 100%.

---

## 3. Evaluasi Kritis dari Tiga Perspektif Penilai Rekrutmen SANF

### A. Perspektif *HR Recruiter SANF*
- **Kekuatan yang Menonjol:**
  - Struktur presentasi sangat patuh aturan (`1 Cover + 6 Isi + 1 References`, durasi naskah `~8,5–9 menit < 10 menit`), identitas kandidat lengkap (pilihan posisi 1 & 2 jelas), dan gaya komunikasi dewasa—tidak menjelekkan sistem internal perusahaan, melainkan memosisikan ide sebagai kontribusi terhadap **Inisiatif TI #6 Tahun 2026** SANF.
  - Alur berpikir terstruktur (*structured problem solving*) terlihat jelas dari pemilihan masalah berbasis bukti hingga kesadaran batas peran seorang intern.
- **Potensi Pertanyaan / Catatan Kritis & Antisipasi Saat Rekaman:**
  - *Catatan:* Slide 5 dan Slide 6 memuat kepadatan informasi teknis yang cukup kaya. Apabila dibawakan terburu-buru atau dengan nada membaca teks, pesan humanis dan antusiasme kandidat bisa tertutup oleh istilah teknis.
  - *Rekomendasi Eksekusi Video:* Ikuti penanda `[Jeda 1 detik]` dan penekanan kata kunci pada `Speaker_Script.md`; jangan membaca semua isi tabel risiko kata demi kata karena visual slide sudah merangkumnya dengan rapi.

### B. Perspektif *User Risk Management (Enterprise & Credit Risk SANF)*
- **Kekuatan yang Menonjol:**
  - Kandidat memahami konteks riil pembiayaan produktif B2B SANF: pembedaan tajam antara `DPD` kontraktual, `DPK` (`11–90 hari` + faktor kualitatif OJK di mana `1–10 DPD` masih *Lancar*), `NPF`, dan referensi akuntansi `Stage 2 PSAK 109`.
  - Perlakuan khusus yang **mengecualikan *Anjak Piutang (Factoring)* (`1–6 bulan`) dari *vintage* angsuran ke-6 dan ke-9** serta penghindaran klaim sebab-akibat semu dari PDB pertambangan nasional ke `DPK` internal menunjukkan kematangan analisis domain risiko kredit korporasi.
  - Penegasan bahwa matriks 3×3 bukan kebijakan resmi dan tidak mengambil keputusan kredit otomatis menghilangkan kekhawatiran pelanggaran tata kelola *Three Lines of Defense*.
- **Keterbatasan yang Perlu Diakui Terbuka Saat Tanya-Jawab:**
  - Indikator pada prototipe berbasis riwayat perilaku pembayaran internal (`DPD`); pada pembiayaan korporasi alat berat, penurunan arus kas proyek atau perubahan kondisi *payor* utama sering terdeteksi lebih dulu lewat informasi kualitatif lapangan atau SLIK. Oleh karena itu, dashboard ini harus selalu diposisikan sebagai **pendamping** evaluasi *Loan at Risk (LAR)* dan pantauan SLIK yang sudah dijalankan tim risiko SANF, bukan pengganti tunggal.

### C. Perspektif *Atasan RMIS* (*Mentor / Kepala Unit `Operation Risk & Information System Management`*)
- **Kekuatan yang Menonjol:**
  - Sangat realistis secara teknis dan waktu: menggunakan tumpukan teknologi eksisting tim RMIS (`Risk Management Data Warehouse`, `SQL`, `Python`/`R` *offline*, dan `Tableau` *native*), menjaga akses **100% *read-only*** dengan `masked_id`, serta mengunci **`DETECT` sebagai MVS mandiri** sehingga magang 3 bulan pun pasti menghasilkan *deliverable* tuntas.
  - Ketelitian metodologi Statistika terlihat nyata pada keseragaman penyebut saldo periode asal $E_k(t)$ di *roll-rate*, pemisahan *Exposure-Weighted* vs *Count-Based Recall* tanpa hitung ganda, syarat sampel grup aktif $n \ge 30$ pada kuantil eksposur, serta metrik rekonsiliasi otomatis `KPI-A5` (`RRE <= 0,01%`).
- **Keterbatasan Teknis & Mitigasi yang Siap Dijelaskan:**
  - Sebelum hari pertama magang, struktur tabel dan kedalaman riwayat *monthly snapshot* di *Risk Management Data Warehouse* belum diketahui. Desain **Decision Gate 1 & Gate 2** beserta 4 skenario *fallback* (migrasi agregat segmen, proksi usia kalender `MOB`, penangguhan persentil jika histori `<12 bulan`, dan *sandbox PoC*) memastikan proyek tidak akan macet meskipun skema tabel internal berbeda dari asumsi awal.
