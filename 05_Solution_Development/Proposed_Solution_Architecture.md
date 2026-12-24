# Rancangan Konseptual Arsitektur Solusi — Checkpoint 4

**Solusi terpilih:** Alternatif C — *Integrated Risk Monitoring & Action Prioritization Dashboard*, bertahap dengan *A-first gating* (`Solution_Selection.md`).  
**Kerangka:** `DETECT → DIAGNOSE → PRIORITIZE` | **Akar penyebab:** `RCH-1`–`RCH-3` (`C-40`–`C-42`) | **Tanggal:** 11 Desember 2026

> **Batas dokumen.** Ini rancangan **konseptual**, bukan *mockup*, bukan kode, dan bukan klaim penerapan. Struktur tabel internal SANF **tidak diketahui**; semua kolom disebut sebagai **kebutuhan logis** yang harus dipetakan ke skema aktual pada *baseline audit*. Diagram yang dapat diedit: [Solution_Architecture.drawio](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/05_Solution_Development/Solution_Architecture.drawio) dan [Solution_Architecture.mmd](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/05_Solution_Development/Solution_Architecture.mmd).

---

## 1. Alur Data Konseptual

```mermaid
flowchart LR
    W["1. Risk Management<br/>Data Warehouse<br/>(existing, read-only)"] --> P["2. Data Preparation<br/>(masking, standardisasi,<br/>kontrol kualitas)"]
    P --> V["3. Analytical View<br/>(view kontrak/grup/segmen<br/>bersama)"]
    V --> R["4. Risk Indicator Calculation<br/>(roll-rate, vintage, ambang,<br/>matriks prioritas)"]
    R --> T["5. Tableau Dashboard<br/>(existing environment)"]
    T --> D["6. Operational Decision Support<br/>(tinjauan oleh manusia)"]
    T -.-> E["Executive View"]
    T -.-> O["Operational View"]
```

| Tahap | Fungsi | Masukan → Keluaran | Kontrol utama | Yang belum diketahui |
|---|---|---|---|---|
| **1. Risk Management Data Warehouse** | Sumber tunggal data risiko yang sudah dikelola fungsi manajemen risiko (`S-01` hlm. 264). | Tabel *warehouse* → akses **baca-saja** | *Least-privilege*, tanpa penulisan, tanpa perubahan sistem inti | Skema, granularitas, riwayat *snapshot*, jadwal *refresh* |
| **2. Data Preparation** | Memilih kolom minimum, **menyamarkan** pengenal (`masked_contract_id`, `masked_group_id`), menyeragamkan kode, memeriksa kelengkapan. | Data mentah → data bersih tersamarkan | Pemeriksaan kualitas (kelengkapan, konsistensi; `S-26`), larangan ekspor data nasabah | Tingkat kelengkapan atribut aktual |
| **3. Analytical View** | *View* terpadu yang dipakai bersama tiga modul; satu definisi per metrik. | Data bersih → *view* kontrak/grup/segmen | Kamus metrik tunggal; pelabelan basis `DPD` kotor / `DPK`-`NPF` pokok / `Stage 2` | Kunci penggabungan yang tersedia |
| **4. Risk Indicator Calculation** | Menghitung indikator `DETECT`, atribut `DIAGNOSE`, dan matriks `PRIORITIZE`. | *View* → tabel indikator ringkas | Parameter terdokumentasi, dapat diaudit, dikalibrasi di luar produksi | Frekuensi hitung yang layak |
| **5. Tableau Dashboard** | Menyajikan indikator dan jalur penelusuran pada dua persona. | Tabel indikator → *workbook* | RLS konseptual; label "rujukan analitik, bukan limit resmi" | Struktur *workbook* aktual (lihat *baseline audit*) |
| **6. Operational Decision Support** | Daftar tinjauan berperingkat untuk **ditinjau analis/manajer**. | Dashboard → keputusan manusia | **Tanpa keputusan kredit otomatis**; tinjauan wajib manusia | Alur tindak lanjut resmi (`Internal_Validation_Plan.md` Kegiatan 5) |

**Prinsip rancangan.** (1) Memperluas lingkungan yang ada, tidak menggantinya. (2) Tidak ada penulisan balik ke sistem sumber. (3) Satu definisi untuk satu metrik. (4) Setiap tahap dapat dihentikan tanpa merusak tahap sebelumnya.

---

## 2. Modul `DETECT`

### 2.1 Seleksi indikator (tidak semua dipakai)

| Kandidat indikator | Keputusan | Alasan | Syarat data |
|---|---|---|---|
| ***Roll-rate* antar-*bucket* DPD** (berbasis saldo dan jumlah) | **Dipakai (inti)** | Mengukur laju pergeseran sebelum masuk `DPK`/`Stage 2`; interpretatif. | *Snapshot* kontrak berkala |
| **Arus masuk tunggakan baru** (saldo 0 DPD yang bergeser ke 1–10 DPD pada periode berikutnya) | **Dipakai** | Turunan *roll-rate*; paling dini. | Sama |
| **Kurva *vintage* tonggak angsuran ke-6/ke-9** | **Dipakai bersyarat** | Selaras kontrol *first 6th/9th installment default* (`S-01` hlm. 263). **Hanya** untuk skema bertenor memadai (sewa pembiayaan 36–60 bulan, modal usaha 24–36 bulan, konsumen 2–60 bulan; `S-02`). **Tidak berlaku** untuk anjak piutang bertenor 1–6 bulan. | Tanggal pencairan, nomor angsuran, tanggal bayar |
| **Pergeseran `DPK`** (kolektibilitas OJK) | **Dipakai sebagai lensa rujukan** | Pemetaan DPD→kolektibilitas, dengan catatan bahwa 1–10 DPD masih *Lancar* dan faktor kualitatif/one-obligor (`POJK 35/2018` Pasal 93–94) **tidak dapat direproduksi dari DPD saja** → ditandai "perkiraan". | Aturan pemetaan; kualitas resmi dari fungsi terkait |
| **`Stage 2 PSAK 109`** | **Ditampilkan sebagai referensi, tidak dihitung ulang** | SICR melibatkan PD dan faktor kualitatif; dihitung fungsi keuangan/ECL (`S-02` Catatan 2c). Dashboard menampilkan angka resmi dan penjembatannya. | Sumber resmi ECL (bila dapat diakses) |
| `NPF Gross` | **Konteks saja** | Indikator tertinggal (`lagging`). | Tersedia |
| Konsentrasi sektor/grup terhadap rujukan | **Opsional (Tahap 2)** | Berguna untuk `DIAGNOSE`; bukan sinyal dini inti. | Atribut sektor/grup |
| Skor PD berbasis ML | **Tidak dipakai** | Di luar lingkup intern; Inisiatif TI #3 adalah proyek perusahaan (`S-01` hlm. 153–154); tidak didukung data yang diketahui. | — |

### 2.2 Ambang peringatan
- **Pita rujukan:** *Normal / Watch / Action* berbasis persentil distribusi historis per segmen (parameter dan alasan di `Statistical_Methodology.md`).
- **Kewenangan:** pita adalah **rujukan analitik hasil usulan intern**. *Risk limit/threshold* resmi tetap ditetapkan Komite Manajemen Risiko (`S-01` hlm. 234; `S-16`); bila batas resmi tersedia, ia ditampilkan **sebagai garis rujukan utama** dan pita usulan sebagai pelengkap.
- **Definisi metrik:** setiap metrik membawa catatan basis (kotor/pokok), rumus, sumber, dan pemilik **usulan** pada *tooltip* (`S-30`).

---

## 3. Modul `DIAGNOSE`

### 3.1 Atribut minimum yang benar-benar diperlukan

| Atribut | Peran diagnosis | Keputusan | Catatan |
|---|---|---|---|
| Skema pembiayaan | Perbandingan perilaku antarskema | **Wajib** | Empat skema berbeda tenor dan sifat (`S-02`) |
| Sektor usaha pelanggan | Pembeda eksposur | **Wajib** | Hanya deskriptif; tanpa klaim sebab-akibat makro (`Source_Validation.md` §4) |
| KSKC/wilayah | Pembeda operasional | **Wajib** | Mendukung persona Operasional |
| Bulan pencairan (*vintage*) | Kohort | **Wajib** | Basis analisis kohort |
| Nomor angsuran / umur kontrak | Tonggak ke-6/ke-9 | **Wajib (bersyarat)** | Sesuai catatan tenor |
| Kelas *Rule 96* | Konteks kualitas awal | **Dipakai bila tersedia** | Format skor/kelas **belum diketahui**; dipakai sebagai *filter/konteks*, bukan bobot |
| Penanda grup/*payor* tersamarkan | Agregasi per debitur/grup | **Dipakai bila tersedia** | Relevan karena kualitas terendah satu debitur berlaku untuk semua kontraknya (`POJK 35/2018` Pasal 94) |
| Kategori objek/merek | Konteks agunan | **Kategori saja** | Tidak memerlukan nilai taksiran individual |
| Nilai taksiran agunan individual | — | **Tidak dipakai (v1)** | Penilaian individual dilakukan fungsi terkait (`S-02` Catatan 3a); tidak perlu direplikasi |
| Nama debitur, NPWP, laporan keuangan | — | **Tidak dipakai** | Tidak diperlukan; risiko privasi |

### 3.2 Jalur penelusuran terpandu (konseptual)
`Portofolio → Dimensi segmentasi (skema / sektor / KSKC) → Kohort & kelas Rule 96 → Grup debitur tersamarkan → Daftar kontrak tersamarkan.`  
Setiap langkah memperlihatkan **kontribusi terhadap perubahan** (dekomposisi), bukan sekadar tabel rinci. Segmentasi memakai **aturan dari dimensi yang sudah ada**, bukan klaster otomatis (alasan di `Statistical_Methodology.md`).

---

## 4. Modul `PRIORITIZE`

### 4.1 Prinsip
Tidak memakai *weighted scoring* untuk akun: bobot antarfaktor akan arbitrer tanpa data kalibrasi internal. Sebagai gantinya dipakai **matriks aturan dua dimensi** yang jangkarnya adalah batas yang sudah baku.

### 4.2 Dimensi 1 — Tingkat sinyal (asal-usul & status jangkar `10 hari` dan `30/31 hari`)
| Tingkat | Aturan | Asal-Usul Rujukan & Status |
|---|---|---|
| **S0** Normal | 0 DPD, tanpa pergeseran | Kontrak belum jatuh tempo (`S-02` Catatan 5–8) |
| **S1** Perhatian | 1–10 DPD, atau pergeseran maju pada periode terakhir | Batas atas kualitas *Lancar* regulasi OJK (`POJK 35/POJK.05/2018` Pasal 92 ayat 3a: keterlambatan s.d. `10 hari kalender` masih *Lancar*) |
| **S2** Waspada | 11–30 DPD | Masuk kolektibilitas `DPK` OJK (`>10 s.d. 90 hari kalender`, Pasal 92 ayat 3b) di dalam pita umur akuntansi `1–30 hari`, sebelum menyentuh *backstop* `31 hari` `Stage 2` |
| **S3** Tinjauan segera | 31–90 DPD | Irisan `DPK` OJK (`11–90 hari`) sekaligus *backstop* kuantitatif **`31–90 hari`** *Significant Increase in Credit Risk* (`Stage 2 PSAK 109`, `S-02` Catatan 2c(vii) hlm. PDF 31) |
| (≥91 DPD) | Di luar daftar peringatan dini | Telah melampaui `90 hari kalender` (`NPF` OJK / `Stage 3`); ditangani proses penyelesaian kredit bermasalah yang berjalan |

> **Status jangkar ambang:** Penggunaan angka `10 hari` dan `30/31 hari` di atas adalah **usulan penyelarasan analitik studi kasus** dengan batas pelaporan regulasi OJK dan standar akuntansi `PSAK 109`—**bukan** klaim mengenai ambang batas eskalasi internal resmi SANF. Tonggak angsuran ke-6/ke-9 (khusus skema bertenor $\ge 9$ bulan; mengecualikan *Factoring* bertenor `1–6 bulan`) ditampilkan sebagai penanda konteks pendamping atau penguat sinyal hanya apabila tervalidasi bermakna dalam *backtest*.

### 4.3 Dimensi 2 — Tingkat eksposur (syarat ukuran sampel & distribusi menceng kanan)
*Outstanding principal* diagregasi pada tingkat **grup debitur tersamarkan** lalu dikelompokkan menjadi tiga tingkat (rendah / menengah / tinggi) menggunakan kuantil empiris **pada distribusi tingkat portofolio (atau kelompok skema sejenis) hanya apabila jumlah grup debitur aktif memenuhi ukuran sampel minimum (usulan $n \ge 30$)**. Persentil dipilih karena distribusi eksposur B2B sangat menceng kanan (*heavy-tailed*) dan tidak memerlukan bobot arbitrer; namun apabila ukuran sampel populasi referensi terlalu kecil ($n < 30$), pengelompokan beralih ke pita nominal tetap yang disepakati bersama mentor RMIS agar batas persentil tidak berfluktuasi ekstrem akibat satu debitur besar.

### 4.4 Matriks prioritas (usulan heuristik bantu — bukan kebijakan resmi SANF)
| | Eksposur rendah | Eksposur menengah | Eksposur tinggi |
|---|---|---|---|
| **S3 (`31–90 DPD`)** | P2 | P1 | P1 |
| **S2 (`11–30 DPD`)** | P3 | P2 | P1 |
| **S1 (`1–10 DPD`)** | P4 | P3 | P2 |

*P1 = tinjau lebih dulu; P4 = pantau.* **Penegasan batas klaim:** Matriks 3×3 ini adalah **usulan heuristik pengurutan daftar tinjauan dalam studi kasus, bukan model kebijakan kredit atau penagihan resmi SANF**, dan seluruh selnya wajib divalidasi serta disetujui oleh mentor/manajer *Risk Management* sebelum diujicobakan. **Kelas *Rule 96*, kategori agunan, dan skema ditampilkan sebagai kolom konteks pendamping, bukan masukan skor**, sehingga alasan peringkat selalu dapat dijelaskan transparan dengan dua kolom.

### 4.5 *Watchlist/LAR* dan status tindak lanjut
- Daftar tinjauan dapat disandingkan dengan **kriteria *LAR* resmi** (`S-01` hlm. 265–266) **bila kriteria tersebut tersedia bagi intern**.
- Status tindak lanjut ditampilkan **hanya-baca** dari sumber yang sudah ada. Jika tidak ada sumber terstruktur, kolom status ditandai "tidak tersedia" — **tidak** dibangun aplikasi pencatatan baru (selaras modul *Account Receivables Handling* yang dibangun fungsi TI, `S-01` hlm. 153).

### 4.6 Batas keras
Keluaran adalah **daftar tinjauan bagi manusia**. Tidak ada penetapan tindakan kredit, penolakan, restrukturisasi, atau pencadangan otomatis (`C-44`).

---

## 5. Dua Persona (konseptual, bukan tata letak)

| Aspek | **Executive View** | **Operational View** |
|---|---|---|
| Pengguna | Direksi, Komite Manajemen Risiko, kepala divisi | Analis risiko/kredit, penangan piutang, kepala operasi KSKC |
| Pertanyaan utama | Apakah arah risiko mendekati rujukan/limit? Segmen penyumbang terbesar? | Siapa/apa yang ditinjau lebih dulu minggu ini, dan konteksnya? |
| Isi | Ringkasan indikator `DETECT`; posisi terhadap limit resmi dan pita rujukan; penyumbang utama; basis metrik berlabel | Daftar tinjauan berperingkat; *drill-down* sampai kontrak tersamarkan; konteks (skema, kohort, *Rule 96*, objek) |
| Kepadatan | Rendah (dapat dibaca cepat) | Lebih tinggi (alat kerja) |
| Cakupan data | Seluruh portofolio, agregat | Sesuai kewenangan (RLS konseptual per peran/wilayah) |
| Frekuensi | Mengikuti siklus pelaporan | Mengikuti irama tinjauan (frekuensi **belum diketahui**) |
| Tidak ditampilkan | Daftar kontrak | Data di luar kewenangan |

Pemisahan ini adalah prinsip desain pendukung ketiga modul, bukan masalah tambahan (`Baseline_Assessment.md` §1; `S-27`, `S-29`).

---

## 6. Pendekatan Cadangan Bila Integrasi Tidak Memungkinkan

| Kondisi | Pendekatan alternatif |
|---|---|
| Akses tingkat kontrak tidak diberikan | Gunakan **agregat bulanan per segmen** (saldo per *bucket* DPD per skema/sektor/KSKC); `DETECT` tetap dapat dibangun, `DIAGNOSE` terbatas pada tingkat segmen, `PRIORITIZE` ditunda. |
| Riwayat *snapshot* terlalu pendek | Kalibrasi ambang ditunda; gunakan pita sementara berbasis tren dan tandai "belum terkalibrasi". |
| Atribut *Rule 96*/grup/agunan tidak tergabung | `DIAGNOSE` memakai dimensi yang ada; atribut tambahan menjadi rekomendasi bagi fungsi pemilik data. |
| Tableau tidak dapat memuat tingkat kontrak dengan baik | Pra-agregasi di *view* SQL (tabel indikator ringkas), detail kontrak hanya pada satu *drill* terakhir. |
| Data nasabah tidak boleh diproses di luar lingkungan resmi | **Dataset sintetis** yang meniru distribusi agregat publik untuk prototipe dan dokumentasi eksternal (parameter diambil dari angka agregat terbit seperti `S-02`, bukan dari data nasabah). |
| Log status tindak lanjut tidak terstruktur | Kolom status "tidak tersedia"; rekomendasi integrasi diteruskan ke pemilik proses. |

---

## 7. Tahapan Konseptual dan Gerbang (bukan *roadmap* final)

| Tahap | Isi | Gerbang untuk lanjut |
|---|---|---|
| **1 — DETECT** (= Alternatif A) | *Analytical view* dasar; *roll-rate*, *vintage*, pita rujukan; penjembatan definisi | Riwayat *snapshot* memadai; kualitas data cukup; persetujuan mentor atas definisi |
| **2 — DIAGNOSE** | Atribut minimum tergabung; jalur *drill-down*; persona | Atribut tersedia pada kunci konsisten; kinerja Tableau dapat diterima |
| **3 — PRIORITIZE** | Matriks prioritas; tampilan status tindak lanjut (hanya-baca) | Hasil *backtest* Tahap 1 menunjukkan sinyal bermakna; kerangka tinjauan disetujui |

Rencana waktu terperinci, KPI, dan *risk register* formal berada di luar checkpoint ini.

---

## 8. Keterkaitan dengan Akar Penyebab

| Hipotesis | Komponen solusi | Cara solusi menguji dirinya |
|---|---|---|
| `RCH-1` (`C-40`) | Modul `DETECT`; penjembatan definisi; pita rujukan | *Backtest* lead time dan presisi sinyal |
| `RCH-2` (`C-41`) | *Analytical view*; jalur *drill-down*; dua persona | Uji tugas: waktu menemukan pemicu; ketergantungan ekspor |
| `RCH-3` (`C-42`) | Matriks prioritas; status tindak lanjut hanya-baca | Kesesuaian daftar tinjauan dengan penilaian analis pada contoh tersamarkan |

Jika *baseline audit* **tidak** mengonfirmasi suatu `RCH`, komponen terkait dihapus dari lingkup, bukan dipertahankan.
