# Dashboard Governance — Mekanisme Tata Kelola, Kontrol Perubahan, dan Kewenangan Keputusan

**Tahap:** Checkpoint 5 — *Implementation, KPI & Risk Evaluation* (Bagian 6: *Governance*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Solusi Utama (`C-43`):** *Integrated Risk Monitoring & Action Prioritization Dashboard* (`DETECT → DIAGNOSE → PRIORITIZE`)  
**Tanggal Penyusunan:** 11 Desember 2026  

> **Prinsip Dasar Kewenangan Keputusan:**  
> Dashboard RMIS ini dirancang murni sebagai **sistem informasi pendukung pemantauan dan prioritisasi tinjauan (*decision-support & monitoring tool*)**. Seluruh keputusan kredit, persetujuan pembiayaan, penetapan *risk appetite/risk limit* resmi, restrukturisasi, pembentukan pencadangan (`CKPN`), maupun eksekusi tindak lanjut penagihan aktual **tetap sepenuhnya menjadi kewenangan Direksi, Komite Manajemen Risiko, dan pejabat unit bisnis/risiko PT Surya Artha Nusantara Finance (SANF) yang berwenang** sesuai ketentuan internal perusahaan dan regulasi OJK (`POJK 42 Tahun 2024` `[S-16]`).

---

## 1. Landasan Regulasi dan Standar Tata Kelola

Mekanisme tata kelola yang diusulkan untuk mengawal siklus hidup prototipe hingga pasca-serah terima diselaraskan dengan kerangka regulasi dan tata kelola yang telah berlaku di SANF:
1. **`POJK Nomor 42 Tahun 2024` (`S-16`):** Kewajiban keandalan dan ketepatan waktu SIMR (Pasal 15 ayat 2), evaluasi berkala atas kesesuaian asumsi dan validitas sumber data pengukuran risiko (Pasal 16 ayat 2 & Pasal 26 ayat 4g), serta pengujian dan kaji ulang memadai terhadap SIMR oleh fungsi audit internal (Pasal 21 ayat 1h).
2. **`POJK Nomor 4/POJK.05/2021` & `SEOJK Nomor 22/SEOJK.05/2021` (`S-17`):** Pengelolaan akses pangkalan data sesuai kewenangan (Pasal 1 angka 8), pengamanan kerahasiaan/integritas/ketersediaan informasi (Pasal 17), berita acara persetujuan pengguna pada tahap uji terima (*User Acceptance Test* / UAT), serta larangan melakukan perbaikan/*patching* data langsung pada server produksi (`SEOJK 22/2021` Bab III angka 9–10 hlm. 10).
3. **Kerangka Tata Kelola Data & Keamanan Informasi SANF (`S-01`, `S-30`):** Lima domain keputusan tata kelola data Khatri & Brown (2010) (*principles, quality, metadata, access, lifecycle*) yang dijalankan di dalam lingkungan keamanan informasi `ISO 27001:2022` dan *Three Lines of Defense* SANF (`S-01` hlm. 152, 264).

---

## 2. Delapan Mekanisme Tata Kelola Utama

### 2.1 Kepemilikan Indikator (*KPI/KRI Ownership*)
Untuk mencegah kaburnya tanggung jawab atas rumus dan angka indikator lintas unit (`Risk Management`, `Credit & IT`, `Operation/KSKC`, dan `Finance`), setiap metrik pada dashboard wajib memiliki pemisahan peran kepemilikan yang terdokumentasi di dalam *Kamus Metadata KPI/KRI*:

| Peran Tata Kelola | Unit Usulan di Struktur SANF (`S-01`, `S-03`) | Tanggung Jawab Spesifik | Batas Wewenang Intern |
|---|---|---|---|
| **Business Metric Owner** | *Enterprise Risk & Business Process Management* / Kepala Divisi *Risk Management* | Menetapkan makna bisnis indikator, keselarasan dengan kebijakan risiko/`POJK 35/2018` & `POJK 42/2024`, serta menyetujui definisi klasifikasi sinyal (`S1–S3`). | Intern **tidak** menjadi pemilik metrik; intern hanya menyusun draf spesifikasi teknis untuk ditinjau. |
| **Technical Data & RMIS Steward** | *Operation Risk & Information System Management* (Mentor / Analis Senior RMIS) | Mengelola kueri `Analytical View` di *Risk Management Data Warehouse*, memelihara *published data source* Tableau, dan memverifikasi rekonsiliasi data bulanan. | Penerima serah terima penuh (*handover owner*) atas seluruh skrip SQL dan *workbook* prototipe intern. |
| **Source System Custodian** | *IT & Digitalization* (*Credit & IT Division*) & *Finance/Accounting* | Menjaga ketersediaan aliran data hulu dari *core system* ke *Data Warehouse* serta menyediakan angka referensi resmi `PSAK 109` / laporan keuangan. | Tidak ada modifikasi sistem sumber oleh proyek RMIS Intern. |
| **Operational Action Owner** | *Risk Owners* Lini 1 (Kepala Operasi di `17 KSKC`, *Account Receivables Handling*, *Credit*) | Meninjau akun berperingkat prioritas sesuai kewenangan wilayah/portofolionya dan mengambil tindakan operasional menurut SOP perusahaan. | Dashboard hanya menyajikan urutan tinjauan; keputusan tindakan sepenuhnya di tangan *Action Owner*. |

---

### 2.2 Persetujuan Ambang Batas (*Threshold Approval*)
Diterapkan pemisahan tata kelola dua lapis agar rujukan statistik usulan intern tidak pernah dicampuradukkan dengan kebijakan risiko resmi perusahaan:
1. **Lapis Kebijakan Resmi (*Official Risk Appetite & Risk Limit*):** Seluruh batas risiko korporat dan *parameter threshold* resmi tetap diusulkan oleh Divisi *Risk Management*, ditinjau oleh **Komite Manajemen Risiko**, dan disahkan oleh **Direksi** (dengan pengawasan Komite Pemantau Risiko Dewan Komisaris) sesuai Piagam Komite Manajemen Risiko SANF (`S-01` hlm. 233–234). Di dashboard, garis ini diberi label **`[Official Policy Limit]`** dan tidak dapat diubah di tingkat *workbook* tanpa surat keputusan/risalah resmi.
2. **Lapis Rujukan Analitik Operasional (*Analytical Early-Warning Reference Bands*):** Pita persentil historis ($Q_{p_w}, Q_{p_a}$) dan batas pengelompokan kuantil eksposur pada matriks 3×3 diberi status **`[Analytical Reference Band — Internal RMIS Aid]`**. Setiap penetapan awal maupun kalibrasi ulang nilai persentil wajib: (a) didukung lembar bukti *backtesting* (`KPI-A1` s.d. `KPI-A4`), (b) ditinjau dan disetujui tertulis oleh **Mentor RMIS / Kepala Departemen `Operation Risk & Information System Management`**, serta (c) dicatat tanggal efektifnya pada *Change Log*.

---

### 2.3 Validasi Data (*Data Validation & Reconciliation Gates*)
Sebelum angka pada *extract* Tableau dianggap sah untuk ditampilkan kepada pengguna, diterapkan tiga gerbang validasi otomatis bersifat *read-only*:
1. **Pemeriksaan Kelengkapan & Keunikan Kunci (*Schema & Completeness Gate*):** Memastikan tidak ada duplikasi `masked_contract_id` pada periode *snapshot* yang sama, tidak ada nilai negatif/tidak valid pada `DPD` dan saldo pokok, serta memeriksa `% non-null` atribut wajib (skema, sektor, KSKC, tanggal pencairan).
2. **Pemeriksaan Identitas Aritmetika & Rekonsiliasi Basis (*Arithmetic & Basis Gate*):** Memverifikasi secara otomatis bahwa setiap baris matriks *roll-rate* dan rekonsiliasi saldo memenuhi toleransi relatif `<= 0,01%` (`KPI-A5`, termasuk aturan khusus ketika saldo referensi bernilai nol), skema *Factoring* (`1–6 bulan`) tidak masuk ke populasi *vintage* MOB-6/9, serta total saldo pada `Analytical View` cocok terhadap tabel kontrol *Risk Management Data Warehouse* dengan pembedaan tegas antara piutang kotor (`DPD` & referensi `Stage 2 PSAK 109`) dan *outstanding principal* (`DPK` & `NPF`).
3. **Larangan Koreksi Manual di Lapisan Visual (*Zero Ad-Hoc Patching*):** Sesuai prinsip integritas `SEOJK 22/SEOJK.05/2021` (`S-17`), apabila ditemukan anomali data sumber, analis/intern **dilarang** mengubah angka secara *hard-coded* di formula Tableau; anomali wajib diberi penanda status kualitas data (*Data Quality Flag*) dan dilaporkan kepada fungsi pengelola data sumber untuk diperbaiki melalui jalur resmi.

---

### 2.4 Pengendalian Versi Dashboard (*Dashboard Version Control*)
Untuk menghindari menjamurnya salinan file `.twbx` yang saling berbeda angka (*dashboard sprawl*):
1. **Penomoran Versi Semantik (`MAJOR.MINOR.PATCH`):**
   - `MAJOR` (`v1.0` MVS `DETECT`, `v2.0` `+DIAGNOSE`, `v3.0` `+PRIORITIZE`): penambahan modul keputusan atau perubahan struktur `Analytical View` SQL.
   - `MINOR` (`v1.1`, `v1.2`): penyesuaian parameter ambang persentil, penambahan filter dimensi, atau pembaruan label *tooltip*.
   - `PATCH` (`v1.1.1`): perbaikan kesalahan teknis visual/pemformatan tanpa mengubah rumus indikator.
2. **Pemisahan Lingkungan (*Sandbox vs. Verified Folder*):** Pengembangan dan eksperimen intern hanya dilakukan pada *folder* **`RMIS_Sandbox_PoC`**. Pemindahan komponen ke *folder* pemantauan terverifikasi (**`RMIS_Verified_Monitoring`**) hanya boleh dilakukan oleh staf tetap RMIS setelah lulus uji terima (*UAT sign-off*) sesuai `SEOJK 22/2021` Bab III angka 9.
3. **Penyimpanan Kode Terpusat:** File definisi struktur Tableau (`.twb` berbasis XML tanpa muatan data nasabah) dan skrip `.sql` disimpan berdampingan dalam repositori terkendali di jaringan internal divisi *Risk Management* sehingga setiap versi lama dapat dipulihkan (*rollback*).

---

### 2.5 Catatan Perubahan (*Change Log*)
Setiap perubahan pada rumus *calculated field*, kueri SQL, parameter ambang persentil, maupun aturan matriks 3×3 wajib dicatat dalam tabel *Change Log* yang tertanam pula ringkasannya pada tab **"Info & Governance"** di dalam *workbook* Tableau:

| Versi | Tanggal Efektif | Komponen yang Diubah | Deskripsi & Alasan Perubahan | Dampak pada Angka Historis | Pengusul | Penyetuju (*Approver*) |
|---|---|---|---|---|---|---|
| `v1.0.0` | `[Tgl UAT MVS]` | Modul `DETECT` & `Analytical View` dasar | Rilis prototipe awal MVS (*roll-rate*, *vintage* non-factoring, jembatan definisi) | Baseline awal prototipe | RMIS Intern | Mentor RMIS |
| `v1.1.0` | `[Contoh]` | Parameter kuantil $p_w, p_a$ | Kalibrasi ulang ambang setelah evaluasi `KPI-A3` (*false alarm*) | Hanya mengubah penanda pita warna | Analis RMIS | Kepala Dept. RMIS |

Jejak perubahan ini mendukung langsung kebutuhan audit dan pengujian berkala SIMR oleh Unit Audit Internal sesuai `POJK 42 Tahun 2024` Pasal 21 ayat (1h) (`S-16`).

---

### 2.6 Kaji Ulang Berkala (*Periodic Review*)
Agar dashboard tidak menjadi usang ketika komposisi portofolio SANF bergeser (misalnya pertumbuhan lanjutan *Factoring*, Modal Usaha, atau perubahan siklus sektor pelanggan):
1. **Pemeriksaan Kesehatan Bulanan (*Monthly Operational Health Check* — bersamaan dengan siklus penutupan buku / pra-tanggal 10 `PADK 45/PADK.06/2025` `[S-20]`):** Staf RMIS memeriksa ketercapaian `KPI-A5` (*roll-rate consistency*), kesegaran tanggal *cut-off* data, dan kewajaran jumlah akun pada daftar tinjauan `P1`.
2. **Evaluasi Kalibrasi Triwulanan (*Quarterly Calibration & Usability Review*):** Meninjau realisasi `KPI-A1` s.d. `KPI-A3` (apakah pita persentil terlalu banyak memicu alarm palsu atau melewatkan akun yang memburuk ke `31–90 DPD`), mengevaluasi ukuran sampel grup debitur ($n \ge 30$) pada kuantil eksposur, serta meninjau statistik pemanfaatan *view* Tableau.
3. **Penyelarasan Tahunan (*Annual Policy & SIMR Alignment*):** Menyelaraskan parameter rujukan dashboard dengan hasil peninjauan tahunan *risk appetite, risk tolerance, risk limit*, dan *stress test* oleh Komite Manajemen Risiko (`S-01` hlm. 234) serta penilaian sendiri profil risiko tahunan (`POJK 42/2024` Pasal 33).

---

### 2.7 Mekanisme Umpan Balik Pengguna (*User Feedback Loop*)
1. **Saluran Umpan Balik Kontekstual:** Pada sudut informasi *Executive View* dan *Operational View*, dicantumkan tautan/formulir umpan balik internal singkat bagi pengguna untuk melaporkan tiga hal: (a) indikasi ketidaksesuaian angka/atribut kontrak, (b) ambang peringatan yang dirasa kurang proporsional di wilayah/segmennya, atau (c) usulan penyederhanaan navigasi *drill-down*.
2. **Tinjauan Pasca-Rapat Pemantauan:** Selama fase uji coba prototipe (Tahap 6) dan satu siklus bulanan setelahnya, tim RMIS mengumpulkan catatan singkat dari perwakilan analis risiko dan KSKC mengenai apakah urutan tinjauan `P1–P4` membantu mempercepat diskusi rapat risiko kredit, lalu mencatat tindak lanjutnya ke dalam *backlog* versi berikutnya.

---

### 2.8 Pengendalian Akses Data (*Data Access Control*)
Selaras dengan sertifikasi `ISO 27001:2022`, implementasi *Data Loss Prevention* (DLP) SANF (`S-01` hlm. 152–153), dan definisi pangkalan data berhak akses berjenjang pada `POJK 4/POJK.05/2021` (`S-17`):
1. **Matriks Hak Akses Berbasis Peran & Wilayah (*Role & Row-Level Security / RLS*):**
   - **Direksi, Komite Manajemen Risiko, & Divisi *Risk Management* Kantor Pusat:** Akses pada *Executive View* (portofolio penuh agregat) dan akses *Operational View* lintas wilayah sesuai mandat pengawasan Lini 2.
   - **Kepala Operasi / Pejabat Berwenang di `17 KSKC`:** Akses pada *Operational View* dibatasi dengan filter keamanan tingkat baris (*Row-Level Security* berdasarkan pemetaan `user_id ↔ kode_KSKC`) sehingga pengguna cabang hanya dapat melihat rincian kontrak/grup dalam cakupan kewenangan wilayahnya.
   - **RMIS Intern (selama masa proyek):** Akses **baca-saja (*read-only*)** terbatas pada *view* kerja dengan pengenal tersamarkan (`masked_id`) di lingkungan *sandbox* resmi; hak akses dicabut otomatis (*access revocation*) pada hari terakhir serah terima magang.
2. **Pembatasan Ekspor Data (*Export Governance*):** Izin *Download Full Underlying Data* pada Tableau Server dinonaktifkan secara bawaan bagi pengguna umum untuk mencegah peredaran file mentah tak terkendali di luar sistem perlindungan DLP perusahaan.
