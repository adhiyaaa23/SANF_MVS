# Implementation Roadmap — Rencana Implementasi Bertahap Proyek RMIS Intern (3–6 Bulan)

**Tahap:** Checkpoint 5 — *Implementation, KPI & Risk Evaluation* (Bagian 2: *Implementation Roadmap*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Solusi Utama (`C-43`):** *Integrated Risk Monitoring & Action Prioritization Dashboard* (Pendekatan Bertahap: **`DETECT → DIAGNOSE → PRIORITIZE`**)  
**Tanggal Penyusunan:** 11 Desember 2026  

---

## 1. Prinsip Arsitektur Pelaksanaan: *DETECT* sebagai *Minimum Viable Solution* (MVS) Bergerbang

Roadmap implementasi ini dirancang secara realistis untuk dikerjakan oleh **satu orang RMIS Intern** (program studi Statistika) dalam rentang masa magang **3 hingga 6 bulan (`12–24 minggu`)** di bawah supervisi Mentor RMIS (`Operation Risk & Information System Management`, `Risk Management Division`) (`S-03`, `S-05`), dengan mematuhi lima ketentuan pengaman:

1. **`DETECT` adalah *Minimum Viable Solution* (MVS) yang Mandiri:** Tahap `DETECT` dirancang selesai penuh, teruji, dan bernilai pakai mandiri pada akhir Bulan ke-3 (skenario magang 3 bulan / 12 minggu). Apabila keterbatasan akses data mikro atau durasi magang tidak memungkinkan kelanjutan ke tahap berikutnya, hasil Tahap `DETECT` (beserta pengujian dan dokumentasinya) tetap merupakan keluaran proyek yang utuh dan bermanfaat.
2. **`DIAGNOSE` dan `PRIORITIZE` Bersifat Modular Bergerbang (*Stage-Gated Extensions*):** Pelaksanaan Tahap 4 (`DIAGNOSE`) dan Tahap 5 (`PRIORITIZE`) hanya dibuka apabila **Gerbang Kesiapan Data & Persetujuan Mentor (*Stage Gate*)** terpenuhi.
3. **Tanpa Modifikasi *Core System* & *Read-Only Access*:** Seluruh pekerjaan berada pada lapisan *read-only analytical view* di *Risk Management Data Warehouse* (`S-01` hlm. 264) dan *sandbox workbook* **Tableau** (`S-05`), tanpa penulisan balik (*write-back*) atau perubahan aplikasi transaksi milik divisi *Credit & IT*.
4. **Tanpa Keputusan Kredit Otomatis:** Seluruh keluaran dashboard adalah informasi bantu tinjauan manusia; kewenangan keputusan kredit, restrukturisasi, pencadangan, dan penagihan tetap berada pada pejabat/komite SANF yang berwenang (`C-44`).
5. **Pemisahan Jelas Tugas Mandiri Intern vs. Persetujuan Tim SANF:** Setiap tahap membedakan aktivitas teknis yang dieksekusi langsung oleh intern dari keputusan otorisasi data/parameter yang berada di tangan mentor dan manajemen.

---

## 2. Peta Waktu (*Timeline*) Dua Skenario Durasi Internship (3 Bulan vs. 6 Bulan)

```mermaid
flowchart LR
    T1["Tahap 1<br/>Baseline Assessment<br/>(Mgg 1-2)"] --> T2["Tahap 2<br/>Data Preparation<br/>(Mgg 3-4)"]
    T2 --> T3["Tahap 3<br/>DETECT Development [MVS]<br/>(Mgg 5-8)"]
    T3 --> G1{{"GERBANG 1:<br/>Data Kontrak/Atribut<br/>& Durasi >3 Bln?"}}
    G1 -- "Ya (Track 4-6 Bln)" --> T4["Tahap 4<br/>DIAGNOSE Development<br/>(Mgg 9-13)"]
    T4 --> G2{{"GERBANG 2:<br/>Sinyal Valid &<br/>Persetujuan Matriks?"}}
    G2 -- "Ya (Track 5-6 Bln)" --> T5["Tahap 5<br/>PRIORITIZE Development<br/>(Mgg 14-17)"]
    G1 -- "Berhenti di MVS (Track 3 Bln)" --> T6["Tahap 6<br/>Testing & Evaluation<br/>(Mgg 9-10 / Mgg 18-21)"]
    G2 -- "Berhenti di DETECT+DIAGNOSE" --> T6
    T5 --> T6
    T6 --> T7["Tahap 7<br/>Documentation & Handover<br/>(Mgg 11-12 / Mgg 22-24)"]
```

| Tahap Implementasi | Alokasi Skenario Magang **6 Bulan (24 Minggu — Cakupan Penuh)** | Alokasi Skenario Magang **3 Bulan (12 Minggu — Fokus MVS `DETECT`)** | Status Keluaran |
|---|---|---|---|
| **1. Baseline Assessment** | Minggu 1 – Minggu 2 (`2 minggu`) | Minggu 1 – Minggu 2 (`2 minggu`) | Wajib pada semua skenario |
| **2. Data Preparation** | Minggu 3 – Minggu 4 (`2 minggu`) | Minggu 3 – Minggu 4 (`2 minggu`) | Wajib pada semua skenario |
| **3. `DETECT` Development *(MVS)*** | Minggu 5 – Minggu 8 (`4 minggu`) | Minggu 5 – Minggu 8 (`4 minggu`) | **Wajib — Berdiri Sendiri (*Standalone MVS*)** |
| **4. `DIAGNOSE` Development** | Minggu 9 – Minggu 13 (`5 minggu`) | *Opsional / Rekomendasi desain bila data belum siap* | Pengembangan lanjutan *(Pasca-Gerbang 1)* |
| **5. `PRIORITIZE` Development** | Minggu 14 – Minggu 17 (`4 minggu`) | *Opsional / Rekomendasi desain bila durasi 3 bulan* | Pengembangan lanjutan *(Pasca-Gerbang 2)* |
| **6. Testing and Evaluation** | Minggu 18 – Minggu 21 (`4 minggu`) | Minggu 9 – Minggu 10 (`2 minggu`, fokus evaluasi MVS) | Wajib sesuai cakupan tahap yang selesai |
| **7. Documentation and Handover** | Minggu 22 – Minggu 24 (`3 minggu`) | Minggu 11 – Minggu 12 (`2 minggu`) | Wajib pada semua skenario |

---

## 3. Spesifikasi Rinci Ketujuh Tahap Implementasi

### Tahap 1 — *Baseline Assessment*
- **Estimasi Durasi:** `2 minggu` (Minggu 1–2).
- **Aktivitas Utama:**
  1. Mengikuti orientasi kebijakan keamanan informasi (`ISO 27001:2022`, DLP, dan prosedur *read-only access* `POJK 4/POJK.05/2021`) (`S-01` hlm. 152–153; `S-17`).
  2. Menjalankan 5 kegiatan audit *baseline* sesuai `Internal_Validation_Plan.md`: meninjau *workbook* Tableau eksisting, memetakan ketersediaan tabel/kolom di *Risk Management Data Warehouse*, mewawancarai mentor RMIS serta 3–5 perwakilan pengguna lintas peran, mengukur *baseline* waktu/klik pencarian informasi risiko, dan menelaah SOP pemantauan *Loan at Risk (LAR) / overdue*.
  3. Mengonfirmasi validitas `RCH-1`, `RCH-2`, dan `RCH-3` bersama mentor untuk mengunci spesifikasi lingkup kerja.
- **Deliverable:** *Laporan Baseline Audit & Spesifikasi Kebutuhan Pengguna Tervalidasi* (termasuk nilai *baseline* awal KPI ketergunaan & efisiensi keputusan).
- **Kebutuhan Data:** Akses *Viewer* ke *workbook* Tableau RMIS yang relevan, dokumentasi kamus tabel *Risk Management Data Warehouse*, dan templat kosong laporan *watchlist/LAR*.
- **Dependensi:** Persetujuan akses baca awal dari Mentor RMIS / Kepala Divisi *Risk Management* serta ketersediaan waktu singkat (`25–30 menit`) responden internal.
- **Risiko Implementasi:** Keterlambatan pemberian izin akses sistem di minggu pertama; dimitigasi dengan memulai telaah kamus data/templat struktur `.twb` tanpa data sensitif dan wawancara proses terlebih dahulu.
- **Kriteria Keberhasilan:** Inventaris 7 area audit *baseline* terisi lengkap, angka *baseline* uji tugas pengguna tercatat, dan ruang lingkup MVS disetujui tertulis (*sign-off*) oleh mentor RMIS.

---

### Tahap 2 — *Data Preparation*
- **Estimasi Durasi:** `2 minggu` (Minggu 3–4).
- **Aktivitas Utama:**
  1. Menyusun kueri *read-only SQL* untuk membentuk lapisan persiapan data yang menyamarkan identitas debitur/kontrak (`masked_contract_id`, `masked_group_id`) dan menyeragamkan kode skema pembiayaan (*Finance Lease*, *Consumer Financing*, *Factoring*, Modal Usaha).
  2. Menjalankan audit kualitas data objektif (`% completeness`, pemeriksaan duplikasi kunci, dan konsistensi rentang tanggal/tenor mengacu pada Pipino et al., 2002 `[S-26]`).
  3. Merekonstruksi dan memverifikasi pemisahan empat basis metrik agar selaras 100% dengan laporan resmi: `DPD` atas piutang kotor, perkiraan `DPK` (`11–90 DPD`) & `NPF` (`>90 DPD`) atas *Outstanding Principal*, serta referensi `Stage 2 PSAK 109` (`C-38`, `S-02`).
  4. Menyiapkan *synthetic/masked dataset* di lingkungan *sandbox* apabila akses data kontrak penuh dibatasi.
- **Deliverable:** *Skrip SQL Data Preparation (Read-Only)*, *Laporan Profil Kualitas Data & Rekonsiliasi Basis Metrik*, serta *Kamus Definisi Indikator v1.0*.
- **Kebutuhan Data:** Tabel *snapshot* historis piutang dan jadwal umur tunggakan pada *Risk Management Data Warehouse* (atau tabel agregat bulanan per segmen sebagai *fallback*).
- **Dependensi:** Penyelesaian Tahap 1 dan tersedianya akun *read-only* SQL ke lingkungan *staging/analytical* *Data Warehouse*.
- **Risiko Implementasi:** Selisih rekonsiliasi saldo akibat perbedaan perlakuan *unearned income*, simpanan jaminan, atau porsi *joint financing without recourse* (`S-02` Catatan 5–8); dimitigasi dengan pencocokan terhadap angka penutupan bulan resmi bersama mentor RMIS.
- **Kriteria Keberhasilan:** Kueri persiapan data berjalan tanpa mengubah tabel sumber, `0%` kolom identitas langsung nasabah terekspos pada *view* kerja prototipe, dan selisih rekonsiliasi saldo agregat terhadap laporan referensi resmi terjelaskan penuh.

---

### Tahap 3 — *`DETECT` Development (Minimum Viable Solution / MVS)*
- **Estimasi Durasi:** `4 minggu` (Minggu 5–8).
- **Aktivitas Utama:**
  1. Menghitung matriks peluang transisi *roll-rate* antar-*bucket* `DPD` (`0`, `1–10`, `11–30`, `31–60`, `61–90`, `>90 DPD`, *Lunas/Tutup*) menggunakan penyebut eksposur periode asal $E_k(t)$ yang konsisten dalam dua versi (berbasis saldo dan jumlah kontrak).
  2. Menghitung kurva *vintage* keterlambatan kumulatif pada tonggak angsuran ke-6 dan ke-9 (versi jumlah kontrak dan versi saldo awal pencairan $E_{k,0}$) khusus skema bertenor $\ge 9$ bulan (*Finance Lease*, Modal Usaha, dan kontrak Konsumen bertenor memadai), serta memisahkan pemantauan jatuh tempo faktur jangka pendek untuk *Factoring* (`1–6 bulan`).
  3. Melakukan simulasi kalibrasi pita ambang rujukan berbasis persentil historis (*Normal / Watch / Action*) menggunakan `Python`/`R` beserta pengujian *backtest* awal (*precision*, *recall*, *false alarm rate*, *median lead time*).
  4. Membangun prototipe **Modul `DETECT` Mandiri** di Tableau yang menampilkan panel sinyal dini, pita rujukan berdampingan dengan *risk limit* resmi (bila tersedia), jembatan definisi `DPD`–`DPK`–`NPF`–`Stage 2`, dan *tooltip* kamus metrik.
- **Deliverable:** *Prototipe Workbook Tableau Modul `DETECT` (Standalone MVS)* dan *Catatan Teknis Kalibrasi Ambang & Hasil Backtest Historis*.
- **Kebutuhan Data:** Riwayat *snapshot* bulanan kontrak/segmen dari Tahap 2 (minimal beberapa siklus bulanan berurutan; apabila riwayat pendek, menggunakan pita pemantauan tren sementara berlabel *"belum terkalibrasi penuh"*).
- **Dependensi:** Kesiapan *view* Tahap 2 dan tinjauan parameter simulasi ambang oleh mentor RMIS.
- **Risiko Implementasi:** Fluktuasi tajam rasio *roll-rate* pada segmen dengan jumlah kontrak kecil; dimitigasi dengan penyajian ganda (saldo & jumlah kontrak $n$), aturan ukuran sel minimum, dan jendela bergulir 3 bulan.
- **Kriteria Keberhasilan *(Sekaligus Gerbang 1)*:** Modul `DETECT` dapat dijalankan penuh secara mandiri di Tableau tanpa bergantung pada modul `DIAGNOSE`/`PRIORITIZE`, baris *roll-rate* berjumlah konsisten `100%`, skema *Factoring* tidak tercampur dalam *vintage* MOB-6/9, dan mentor menyetujui kelayakan MVS. *(Keputusan Gerbang 1: lanjut ke Tahap 4 hanya jika atribut dimensi kontrak terhubung dan sisa waktu magang mencukupi).*

---

### Tahap 4 — *`DIAGNOSE` Development (Pengembangan Lanjutan 1)*
- **Estimasi Durasi:** `5 minggu` (Minggu 9–13 pada skenario magang 5–6 bulan).
- **Aktivitas Utama:**
  1. Memperluas *analytical view* dengan menggabungkan atribut diagnostik minimum yang lolos pemeriksaan kualitas data: skema pembiayaan, sektor usaha pelanggan, wilayah KSKC, kohort pencairan, kelas *Rule 96* (bila tersedia), penanda grup/*payor* tersamarkan, dan kategori objek/merek unit.
  2. Membangun komponen dekomposisi perubahan (*variance attribution*) antarperiode secara deskriptif (tanpa klaim kausalitas makroekonomi).
  3. Merancang alur interaksi *Guided Drill-Down* di Tableau (*Portofolio → Segmen/Skema/KSKC → Kohort & Kelas Rule 96 → Grup Debitur Tersamarkan → Kontrak Tersamarkan*) dan memisahkan tata letak konseptual **Executive View** (ringkas, agregat) dari **Operational View** (penelusuran kerja sesuai kewenangan).
- **Deliverable:** *Analytical View Terintegrasi v2.0* dan *Prototipe Workbook Tableau `DETECT + DIAGNOSE` Dua-Persona*.
- **Kebutuhan Data:** Kunci penggabungan yang konsisten antara tabel umur piutang dan tabel atribut kontrak/akuisisi/grup di *Risk Management Data Warehouse*.
- **Dependensi:** Lulus **Gerbang 1** (persetujuan mentor RMIS dan ketersediaan atribut diagnostik).
- **Risiko Implementasi:** Waktu muat (*loading time*) Tableau melambat saat memuat rincian kontrak; dimitigasi dengan pra-agregasi di lapisan *SQL view* dan pembatasan tabel rincian kontrak hanya ketika pengguna memilih satu segmen spesifik (*filter action*).
- **Kriteria Keberhasilan *(Sekaligus Gerbang 2)*:** Pengguna dapat menelusuri penyumbang perubahan indikator dini hingga grup/kontrak tersamarkan dalam $\le 3\text{–}4$ langkah klik tanpa mengekspor *crosstab* mentah ke Excel, dengan waktu muat layar yang wajar.

---

### Tahap 5 — *`PRIORITIZE` Development (Pengembangan Lanjutan 2)*
- **Estimasi Durasi:** `4 minggu` (Minggu 14–17 pada skenario magang 5–6 bulan).
- **Aktivitas Utama:**
  1. Mengimplementasikan logika **Matriks Prioritas 3×3 Berbasis Aturan** (*Tingkat Sinyal `S1/S2/S3` × Tingkat Eksposur Kuantil Grup Debitur*, dengan pagar ukuran sampel $n \ge 30$ atau *fallback* pita nominal tetap) di lapisan kalkulasi.
  2. Menambahkan kolom konteks pendamping non-skor (skema, kelas *Rule 96*, kategori merek/objek agunan, wilayah KSKC) serta menyandingkan penanda *watchlist/LAR* dan status tindak lanjut secara **hanya-baca (*read-only*)** apabila log terstruktur tersedia.
  3. Menanamkan label tata kelola eksplisit di layar bahwa matriks prioritas merupakan *usulan alat bantu pengurutan tinjauan manusia*, bukan kebijakan kredit resmi atau keputusan otomatis.
- **Deliverable:** *Prototipe Lengkap Integrated Risk Monitoring & Action Prioritization Dashboard (v3.0 — `DETECT → DIAGNOSE → PRIORITIZE`)*.
- **Kebutuhan Data:** *Outstanding principal* tingkat grup debitur tersamarkan dan (opsional) tabel/log status pemantauan *LAR/watchlist* yang dapat dibaca dari *Data Warehouse*.
- **Dependensi:** Lulus **Gerbang 2** (persetujuan mentor RMIS atas aturan matriks 3×3 dan batas kuantil/nominal eksposur).
- **Risiko Implementasi:** Salah tafsir pengguna yang menganggap peringkat `P1–P4` sebagai instruksi tindakan kredit otomatis; dimitigasi dengan penamaan kategori berorientasi tinjauan (*"Urutan Tinjauan Analis"*), pencantuman dua alasan pembentuk peringkat secara eksplisit, dan *disclaimer* di header tampilan.
- **Kriteria Keberhasilan:** Setiap akun/grup pada daftar tinjauan menampilkan alasan penempatan kuadran yang dapat diaudit 100% dari dua kolom (*Sinyal* dan *Eksposur*), serta konsisten dengan penilaian sampel kasus oleh mentor/analis RMIS.

---

### Tahap 6 — *Testing and Evaluation*
- **Estimasi Durasi:** `4 minggu` pada skenario 6 bulan (Minggu 18–21) atau `2 minggu` pada skenario MVS 3 bulan (Minggu 9–10).
- **Aktivitas Utama:**
  1. **Evaluasi Analitik (*Backtesting*):** Mengukur KPI performa analitik pada data historis (*alert precision*, *alert recall*, *false alarm rate*, *median lead time*, dan *roll-rate monitoring consistency*).
  2. **Evaluasi Ketergunaan & Dukungan Keputusan (*User Walkthrough Testing*):** Mengulang skenario uji tugas standar dari Tahap 1 pada `3–5` pengguna internal yang sama untuk membandingkan kinerja prototipe terhadap *baseline* (*task completion rate*, *completion time*, *drill-down success rate*, *time to identify priority accounts*, *consistency of prioritization*, dan kuesioner kepuasan pengguna).
  3. Melakukan penyempurnaan akhir (*bug fixing*, penyesuaian label definisi, dan optimasi waktu muat) berdasarkan temuan evaluasi.
- **Deliverable:** *Laporan Evaluasi Prototipe & Perbandingan KPI Baseline vs. Prototipe*.
- **Kebutuhan Data:** Data historis untuk *out-of-window backtest* (atau skenario uji tersamarkan) dan partisipasi responden pengguna internal.
- **Dependensi:** Selesainya minimal Tahap 3 (untuk skenario MVS) atau Tahap 5 (untuk skenario penuh).
- **Risiko Implementasi:** Keterbatasan jumlah responden evaluasi; dimitigasi dengan protokol *paired comparison* (menguji skenario tugas yang identik sebelum dan sesudah prototipe pada pengguna kunci yang sama).
- **Kriteria Keberhasilan:** Seluruh metrik KPI yang relevan terukur secara transparan tanpa klaim rekayasa, tidak ditemukan kesalahan perhitungan rekonsiliasi metrik, dan masukan kritis mentor telah ditindaklanjuti.

---

### Tahap 7 — *Documentation and Handover*
- **Estimasi Durasi:** `3 minggu` pada skenario 6 bulan (Minggu 22–24) atau `2 minggu` pada skenario 3 bulan (Minggu 11–12).
- **Aktivitas Utama:**
  1. Menyusun paket dokumentasi serah terima teknis dan tata kelola: *Kamus Metadata KPI/KRI*, dokumentasi skrip SQL *analytical view*, panduan kalibrasi ulang persentil ambang, *Change Log*, serta panduan pengguna singkat (*User Guide*) untuk *Executive View* dan *Operational View*.
  2. Menyerahkan seluruh file kerja di dalam repositori internal divisi *Risk Management* dan memastikan tidak ada data perusahaan yang tersimpan di luar lingkungan resmi.
  3. Mempresentasikan hasil proyek, temuan keterbatasan, dan rekomendasi pengembangan lanjutan kepada Mentor RMIS dan pimpinan divisi *Risk Management* (menggunakan dataset sintetis apabila materi presentasi turut diserahkan sebagai laporan akademik universitas).
- **Deliverable:** *Paket Serah Terima Lengkap (Workbook Prototipe, Skrip SQL/Python Terdokumentasi, Kamus Metadata & Tata Kelola, dan Laporan Akhir Magang)*.
- **Kebutuhan Data:** Catatan perubahan versi (*change log*) dan rangkuman hasil evaluasi Tahap 6.
- **Dependensi:** Penyelesaian Tahap 6 dan tinjauan akhir mentor RMIS.
- **Risiko Implementasi:** Prototipe berhenti dipakai setelah masa magang berakhir karena ketergantungan pada pemeliharaan manual; dimitigasi dengan menyimpan seluruh kalkulasi rutin di dalam *SQL view* standar dan Tableau tanpa langkah *copy-paste* spreadsheet manual.
- **Kriteria Keberhasilan:** Analis RMIS tetap dapat menjalankan, memverifikasi, dan memperbarui prototipe secara mandiri tanpa bantuan intern (*successful operational handover sign-off*).
