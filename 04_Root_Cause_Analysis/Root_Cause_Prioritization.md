# Prioritisasi Hipotesis Akar Penyebab (*Root Cause Prioritization*) — Checkpoint 3

**Tahap:** Checkpoint 3 — *Root Cause Analysis* (Bagian E: *Menentukan Root Cause Prioritas*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Masalah Utama (*Improvement Opportunity*):** *Penguatan Kapabilitas Early-Warning, Guided Drill-Down, dan Prioritisasi Tindak Lanjut Berbasis Peran pada Dashboard RMIS Tableau untuk Mendukung Keputusan Operasional Risiko Kredit Portofolio Pembiayaan Produktif SANF* (`C-39`)  
**Alur Fokus:** **`DETECT → DIAGNOSE → PRIORITIZE`**  
**Tanggal Penyusunan:** 11 Desember 2026  

> **Penegasan Status Epistemik:**  
> Seluruh faktor penyebab yang dievaluasi dan diprioritaskan pada dokumen ini berstatus **Hipotesis Akar Penyebab (*Root Cause Hypotheses* — `[PH]`)**. Tidak ada satu pun faktor yang diklaim telah terbukti terjadi secara aktual pada sistem internal SANF; prioritisasi bertujuan menentukan **tiga hipotesis paling bernilai tinggi, paling berdasar konteks resmi, dan paling realistis diuji serta ditangani oleh seorang RMIS Intern** pada saat *baseline audit* magang dimulai.

---

## 1. Kriteria Perbandingan Faktor Penyebab

Kesembilan faktor kandidat dari *Fishbone Diagram* (`F-01` s.d. `F-09`) dibandingkan menggunakan empat dimensi evaluasi sesuai mandat metodologi:

1. **Relevansi terhadap Masalah Utama:** Seberapa langsung faktor tersebut menjelaskan potensi hambatan pada rantai keputusan **`DETECT → DIAGNOSE → PRIORITIZE`** (beserta prinsip desain tampilan eksekutif vs. operasional).
2. **Potensi Dampak terhadap Keputusan Operasional:** Besarnya perubahan kecepatan deteksi risiko pra-NPF, ketajaman penelusuran pemicu, dan kualitas pengurutan tindakan yang dihasilkan apabila faktor tersebut diperkuat.
3. **Kekuatan Bukti Pendukung Kontekstual:** Seberapa kuat premis faktor tersebut ditopang oleh fakta resmi bisnis & agenda TI SANF (`[VF]`) serta mandat regulasi/literatur (`[IE]`), dengan tetap mengakui bahwa kondisi internal *workbook* Tableau belum terverifikasi (`[PH]`).
4. **Kelayakan Penanganan oleh Intern:** Seberapa realistis seorang RMIS Intern (mahasiswa **Statistika**, durasi magang 3–6 bulan) dapat merancang dan memvalidasi intervensinya menggunakan `SQL`, `Python`/`R`, dan `Tableau` di atas *Risk Management Data Warehouse* tanpa melampaui batas wewenang organisasi.

---

## 2. Matriks Evaluasi Komparatif Sembilan Faktor Fishbone (`F-01` s.d. `F-09`)

| Kode Faktor | Ringkasan Faktor Kemungkinan Penyebab (`[PH]`) | Alur Keputusan | Relevansi thd Masalah Utama | Potensi Dampak Keputusan | Kekuatan Bukti Premis (`[VF]`/`[IE]`) | Kelayakan Penanganan Intern | Keputusan Prioritisasi |
|---|---|---|---|---|---|---|---|
| **F-05** | Analitik tunggakan pada dashboard masih berfokus pada *static balance snapshot* akhir periode dibandingkan laju migrasi (*roll-rate*) & kohort angsuran kritis | `DETECT` & `DIAGNOSE` | **Sangat Tinggi** | **Sangat Tinggi** | **Kuat (Premis `[VF]`)** — Arus *staging* & umur `1–30 DPD` (`+44,93%`) bergerak dinamis di balik NPF `0,56%` (`S-02`); pantauan *overdue* & *6th/9th installment* (`S-01` hlm. 263, 266). | **Tinggi** — Inti kompetensi Statistika (*transition matrix* & *cohort vintage*) di SQL/Python/Tableau. | **PRIORITAS INTI (Masuk ke `RCH-1`)** |
| **F-04** | Penonjolan visual (*salience*) didominasi angka saldo agregat dibandingkan pita *threshold* peringatan dan penanda anomali *leading KRI* | `DETECT` | **Sangat Tinggi** | **Tinggi** | **Kuat-Moderat** — Kontras NPF rendah vs DPK `+77,82%` (`S-02`); mandat pelaporan limit `POJK 42/2024` Pasal 17(3) (`S-16`); teori *exception cues* (`S-27`, `S-29`). | **Sangat Tinggi** — Sepenuhnya dapat diimplementasikan di lapisan visual Tableau. | **PRIORITAS INTI (Masuk ke `RCH-1`)** |
| **F-01** | Perbedaan basis pengukuran (`DPD` kotor vs `DPK/NPF` pokok OJK vs `Stage 2 PSAK 109`) belum terjembatani secara eksplisit di tampilan operasional | `DETECT` & `DIAGNOSE` | **Tinggi** | **Tinggi** | **Sangat Kuat (Premis `[VF]`)** — Terbukti langsung dari tiga angka berbeda pada laporan auditan SANF (`S-02` Cat. 2c, 5–8, 32a). | **Sangat Tinggi** — Penyeragaman label, *calculated fields*, dan jembatan definisi di Tableau. | **PENDUKUNG INTI `RCH-1`** |
| **F-07** | Alur *guided drill-down* dari sinyal agregat ke rincian kontrak pemicu terputus sehingga memicu ekspor dan olah ulang manual di Excel | `DIAGNOSE` | **Sangat Tinggi** | **Sangat Tinggi** | **Kuat (Premis `[VF]`)** — Evolusi resmi dari *laporan rutin* (2025, `S-01` hlm. 265) menuju *alat bantu keputusan langsung* (2026 Inisiatif TI #6, `S-01` hlm. 154). | **Sangat Tinggi** — Desain *Filter/Drill Actions* berjenjang di Tableau. | **PRIORITAS INTI (Masuk ke `RCH-2`)** |
| **F-02** | Atribut penggerak risiko mikro (*Rule 96*, kohort *6th/9th installment*, relasi grup/*payor*, kategori agunan) belum terhubung penuh di *analytical view* Tableau | `DETECT → PRIORITIZE` | **Sangat Tinggi** | **Sangat Tinggi** | **Kuat (Premis `[VF]`)** — Semua atribut tersebut terbukti dipakai di proses bisnis SANF (`S-01` hlm. 119, 263; `S-02` Cat. 3a) & tugas *data pipeline* JD RMIS (`S-05`). | **Tinggi** — Dapat digabungkan melalui *read-only SQL analytical view* di *Risk DW* (sepanjang kolom tersedia di DW). | **PRIORITAS INTI (Masuk ke `RCH-2`)** |
| **F-03** | Hierarki tampilan belum memisahkan tajam ringkasan pengawasan Eksekutif vs. meja kerja tindakan Operasional (`17 KSKC` & KP) | Prinsip Desain Lintas-Alur | **Tinggi** *(sebagai penopang desain)* | **Tinggi** | **Kuat-Moderat** — JD *RMIS Analyst* eksplisit menugaskan Tableau untuk *executive & operational level* (`S-05`); `231` SDM di KP & `17 KSKC` (`S-01`); *Cognitive Fit Theory* (`S-29`). | **Sangat Tinggi** — Penataan arsitektur 2-tampilan peran di dalam *workbook* Tableau. | **PRINSIP DESAIN TERINTEGRASI pada `RCH-2`** |
| **F-06** | Belum tertanamnya formula/matriks prioritisasi akun multi-dimensi (*eksposur pokok x sinyal dini x konteks proyek/jaminan*) di dashboard | `PRIORITIZE` | **Sangat Tinggi** | **Sangat Tinggi** | **Kuat (Premis `[VF]`)** — Sifat portofolio B2B *high-ticket*, evaluasi individual jaminan oleh MR (`S-02` Cat. 3a), dan sasaran keputusan Inisiatif TI #6 (`S-01` hlm. 154). | **Tinggi** — Formulasi indeks/kuadran prioritas transparan berbasis bobot/kuantil statistik di SQL/Tableau. | **PRIORITAS INTI (Masuk ke `RCH-3`)** |
| **F-08** | Pelacakan status tindak lanjut akun *watchlist/LAR* berada di luar dashboard (*monitoring-to-action loop* belum tertutup) | `PRIORITIZE` | **Tinggi** | **Moderat-Tinggi** | **Moderat** — SANF punya monitoring *LAR* (`S-01` hlm. 265–266) & sedang membangun modul *AR Handling* 2026 (`S-01` hlm. 153). | **Moderat-Rendah jika *write-back***; **Tinggi hanya jika *read-only status integration*** dari tabel log yang ada. | **DIBATASI (*Read-Only Status* dalam `RCH-3`; sistem tiket *write-back* dikecualikan)** |
| **F-09** | Parameter *risk limit/threshold* tingkat Komite MR belum sepenuhnya diterjemahkan ke ambang pemicu operasional mikro & kamus KRI | `DETECT` & `PRIORITIZE` | **Tinggi** | **Moderat-Tinggi** | **Moderat** — Komite MR terbukti mengevaluasi *threshold* parameter pada 2025 (`S-01` hlm. 234). | **Moderat** — Intern dapat mengusulkan simulasi kalibrasi statistik & kamus *tooltip*, tetapi penetapan *limit* resmi wewenang Komite/Direksi. | **DIBATASI (Simulasi kalibrasi masuk `RCH-1`; otorisasi limit resmi dikecualikan)** |

---

## 3. Penetapan Tiga *Root Cause Hypotheses* Prioritas (`RCH-1`, `RCH-2`, `RCH-3`)

Untuk menjaga fokus yang tajam, tidak tumpang tindih, dan selaras 1-ke-1 dengan alur **`DETECT → DIAGNOSE → PRIORITIZE`**, faktor-faktor prioritas di atas dikonsolidasikan menjadi **tiga *Root Cause Hypotheses* utama** yang wajib divalidasi pada awal masa magang:

### `RCH-1` (Tahap `DETECT` — Akar Penyebab Analitik & Spesifikasi Indikator Dini)
> **Pernyataan Hipotesis `[PH]` (`C-40`):**  
> *Spesifikasi metrik dan visualisasi pada dashboard pemantauan risiko kredit rutin berpotensi masih berorientasi pada pelaporan posisi saldo akhir periode (*static/lagging balance reporting*), sehingga belum menstandarkan penyajian **indikator laju migrasi dini** (`roll-rate` antar-*bucket* `DPD` awal dan kohort *first 6th/9th installment*), **penjembatan eksplisit multi-basis metrik** (`DPD` kotor, `DPK/NPF` pokok OJK, dan `Stage 2 PSAK 109`), serta **pita ambang peringatan operasional mikro** (*tiered warning thresholds*) yang menonjolkan anomali sebelum akun masuk ke `DPK` atau `Stage 2`.*

- **Faktor Fishbone yang Disatukan:** `F-05` + `F-04` + aspek definisi `F-01` & simulasi ambang `F-09`.
- **Mengapa Diprioritaskan:**
  1. Menjawab langsung temuan kuantitatif paling krusial pada laporan auditan SANF FY2025: pergerakan risiko terjadi di lapisan pra-NPF (`1–30 DPD` Sewa Pembiayaan `+80,73% YoY`, `DPK` `+77,82% YoY`, *Stage 2* `Rp241.365 juta`) di balik *NPF Gross* `0,56%` (`S-02`).
  2. Memenuhi mandat hukum `POJK 42 Tahun 2024` Pasal 17 ayat (3) (pemantauan kepatuhan limit risiko) dan Pasal 20 ayat (1) (deteksi dini penyimpangan secara tepat waktu) (`S-16`).
  3. Merupakan area kontribusi dengan nilai tambah tertinggi bagi mahasiswa **Statistika** (matriks peluang transisi *roll-rate*, kurva ketahanan kohort angsuran ke-6/9, dan simulasi kalibrasi batas peringatan empiris).

---

### `RCH-2` (Tahap `DIAGNOSE` & Prinsip Desain Peran — Akar Penyebab Model View Kontrak & Hierarki Navigasi)
> **Pernyataan Hipotesis `[PH]` (`C-41`):**  
> *Model sumber data analitik (*published data source*) dan arsitektur halaman Tableau berpotensi dirancang mengikuti struktur laporan agregat (*report-centric*), sehingga atribut penggerak risiko mikro (*grading Rule 96*, usia angsuran, relasi grup/*payor*, dan kategori unit agunan) belum terhubung dalam satu jalur **Guided Drill-Down** yang memisahkan secara tajam tampilan pengawasan ringkas **level Eksekutif** dari meja kerja penelusuran **level Operasional** (`17 KSKC` dan Kantor Pusat).*

- **Faktor Fishbone yang Disatukan:** `F-07` + `F-02` + prinsip desain berbasis peran `F-03`.
- **Mengapa Diprioritaskan:**
  1. Menjembatani transisi strategis SANF dari antarmuka monitoring rencana strategis dan laporan rutin (`S-01` hlm. 264–265) menuju dashboard pendukung keputusan manajemen secara langsung pada Inisiatif TI #6 Tahun 2026 (`S-01` hlm. 154).
  2. Menjawab langsung tugas resmi JD *RMIS Analyst* SANF (`S-05`: membangun dashboard Tableau untuk *executive level* sekaligus *operational level* serta memperbaiki *data pipelines*).
  3. Tanpa menyelesaikan `RCH-2`, sinyal peringatan dari `RCH-1` tidak dapat ditelusuri penyebab spesifiknya di dalam dashboard dan tetap memaksa pengguna mengekspor data mentah ke Excel.

---

### `RCH-3` (Tahap `PRIORITIZE` — Akar Penyebab Logika Pengurutan Akun & Visibilitas Tindak Lanjut)
> **Pernyataan Hipotesis `[PH]` (`C-42`):**  
> *Dashboard pemantauan risiko berpotensi belum menanamkan **logika pengurutan prioritas akun berisiko multi-dimensi** (yang menggabungkan besaran eksposur pokok, sinyal pergeseran `DPD` dini, kelas *Rule 96*, dan karakteristik jaminan) beserta integrasi *read-only* atas **status tindak lanjut pemantauan (`LAR/watchlist status`)**, sehingga penerjemahan daftar tunggakan menjadi urutan tindakan operasional mingguan masih dilakukan secara terpisah di luar dashboard.*

- **Faktor Fishbone yang Disatukan:** `F-06` + komponen keterlacakan *read-only* `F-08`.
- **Mengapa Diprioritaskan:**
  1. Menutup mata rantai terakhir (`PRIORITIZE`) dari topik *"Improving Dashboards for Operational Decision-Making"*: memastikan dashboard tidak berhenti pada diagnosis pasif, tetapi menghasilkan daftar kerja berprioritas jelas bagi organisasi B2B ramping (`231` karyawan yang mengelola `Rp8.818.531 juta` piutang kotor di Kantor Pusat dan `17 KSKC`).
  2. Sangat realistis dikerjakan oleh intern apabila dibatasi secara disiplin pada **indeks/matriks kuadran prioritisasi transparan** di Tableau dan pembacaan status log pemantauan eksisting (*read-only*), tanpa merambah pembangunan aplikasi *ticketing write-back* baru.

---

## 4. Keterkaitan Ketiga *Root Cause Hypotheses* Prioritas dan Alasan Pembatasan Faktor Lain

```mermaid
flowchart LR
    R1["RCH-1 [PH] — Tahap DETECT:<br/>Spesifikasi Leading-KRI (roll-rate & kohort 6th/9th),<br/>penjembatan DPD-DPK-Stage 2, & pita threshold mikro"] --> R2["RCH-2 [PH] — Tahap DIAGNOSE (+ Prinsip Peran):<br/>Integrasi atribut mikro (Rule 96, grup, agunan) dalam<br/>Guided Drill-Down terpilah Eksekutif vs Operasional"]
    R2 --> R3["RCH-3 [PH] — Tahap PRIORITIZE:<br/>Matriks prioritisasi akun multi-dimensi &<br/>visibilitas read-only status tindak lanjut watchlist/LAR"]
```

**Mengapa Faktor di Luar Batas Ketiga RCH Ini Tidak Dijadikan Prioritas Mandiri Proyek Intern:**
- **Otorisasi Formal Kebijakan *Risk Limit* Korporat (bagian dari `F-09`):** Merupakan wewenang hukum Direksi dan Komite Manajemen Risiko sesuai `POJK 42 Tahun 2024` Pasal 13 & Pasal 25 (`S-16`); peran intern dibatasi pada penyediaan simulasi statistik historis untuk bahan pertimbangan mentor/manajer RMIS.
- **Pembangunan Sistem Transaksional *Write-Back* Penagihan (bagian dari `F-08`):** SANF pada Rencana TI 2026 Inisiatif #2 sedang membangun modul *core system* *Account Receivables Handling* oleh divisi *Credit & IT* (`S-01` hlm. 153); membangun sistem input tiket terpisah oleh intern akan tumpang tindih dengan proyek inti TI perusahaan.

Ketiga hipotesis akar penyebab prioritas (`RCH-1`, `RCH-2`, `RCH-3`) selanjutnya diuji kebenarannya di lapangan melalui protokol audit terstruktur pada `Internal_Validation_Plan.md`.
