# Metodologi Statistika — Checkpoint 4

**Konteks:** RMIS Intern berlatar belakang Statistika; solusi terpilih Alternatif C bertahap (`Solution_Selection.md`).  
**Prinsip:** metode dipilih karena **cocok dengan data dan keputusan**, bukan karena kecanggihan. Seluruh parameter di bawah adalah **usulan yang harus dikalibrasi dan disetujui**; tidak ada angka ambang atau bobot yang diklaim sebagai fakta SANF (`C-44`). Metode standar analitik kredit di bawah tidak dikutip dari sumber spesifik dalam `Research_Log.md`; statusnya adalah **rancangan metodologis**, bukan klaim empiris.  
**Tanggal:** 11 Desember 2026

---

## 1. Ringkasan Keputusan Metode

| Metode | Keputusan | Tahap | Alasan singkat |
|---|---|---|---|
| Statistik deskriptif | **Dipakai** | Semua | Dasar profil distribusi saldo, DPD, dan eksposur |
| Analisis tren | **Dipakai (pendukung)** | `DETECT` | Konteks arah; peka musiman dan jumlah data |
| ***Roll-rate*** | **Dipakai (inti)** | `DETECT` | Mengukur laju pergeseran sebelum `DPK`/`Stage 2` |
| ***Vintage*/kohort** | **Dipakai bersyarat** | `DETECT`, `DIAGNOSE` | Cocok dengan kontrol angsuran ke-6/ke-9; terbatas tenor dan jumlah kontrak |
| Ambang berbasis persentil | **Dipakai** | `DETECT` | Bebas asumsi distribusi; mudah dijelaskan |
| Segmentasi berbasis aturan | **Dipakai** | `DIAGNOSE` | Memakai dimensi yang sudah bermakna bisnis |
| Matriks prioritas berbasis aturan | **Dipakai** | `PRIORITIZE` | Transparan, tanpa bobot arbitrer |
| *Weighted scoring* untuk akun | **Tidak dipakai** | — | Bobot tanpa data kalibrasi akan arbitrer |
| Klasterisasi tak terawasi | **Tidak dipakai (v1)** | — | Hasil sulit dijelaskan; sampel B2B kecil |
| Model prediktif / *machine learning* (PD, dsb.) | **Tidak dipakai** | — | Tidak diperlukan, di luar lingkup intern, tidak didukung data yang diketahui |

*Weighted scoring* tetap digunakan **hanya** untuk memilih solusi (`Solution_Selection.md`) sebagai alat bantu keputusan.

---

## 2. Metode Inti

### 2.1 *Roll-rate* antar-*bucket* DPD
**Definisi & Konsistensi Penyebut (*Denominator*).** Misalkan $B_i(t)$ adalah himpunan kontrak aktif yang berada pada *bucket* DPD asal $i$ pada akhir periode $t$, dan $E_k(t)$ adalah nilai eksposur kontrak $k$ pada **periode asal $t$** menggunakan satu basis saldo yang konsisten (misalnya *Outstanding Principal* atau *Piutang Kotor*, tidak dicampur antara pembilang dan penyebut). Untuk status tujuan $j \in \{0\text{ DPD}, 1\text{–}10, 11\text{–}30, 31\text{–}60, 61\text{–}90, >90\text{ DPD}, \text{Lunas/Tutup}, \text{Hapus Buku}\}$ yang memartisi $B_i(t)$ secara saling lepas dan menyeluruh pada periode $t+1$:

$$RR^{(bal)}_{i \to j}(t)=\frac{\sum_{k \in B_i(t)} E_k(t)\,\mathbb{1}[k \in B_j(t+1)]}{\sum_{k \in B_i(t)} E_k(t)}, \qquad RR^{(cnt)}_{i \to j}(t)=\frac{\sum_{k \in B_i(t)} \mathbb{1}[k \in B_j(t+1)]}{|B_i(t)|}$$

Penggunaan saldo periode asal $E_k(t)$ pada pembilang sekaligus penyebut menjamin sifat probabilitas transisi baris $\sum_j RR^{(bal)}_{i \to j}(t) = 100\%$ tanpa terdistorsi amortisasi cicilan pokok reguler antara $t$ dan $t+1$ (apabila diperlukan rasio perubahan saldo neto periode berjalan $E_k(t+1)/E_i(t)$, metrik tersebut disajikan terpisah sebagai *Net Balance Flow Ratio*, bukan *roll-rate* probabilitas transisi). **Kedua versi ($RR^{(bal)}$ dan $RR^{(cnt)}$) wajib dilaporkan berdampingan** karena pada portofolio B2B bertiket besar dan berjumlah kontrak kecil, versi saldo menangkap materialitas finansial sementara versi jumlah kontrak menangkap keluasan kejadian.

**Kebutuhan data:** *snapshot* kontrak berkala berisi DPD, saldo, skema, dan identitas tersamarkan. **Syarat minimum riwayat:** belum diketahui; ditentukan pada *baseline audit*.

**Batas.** (a) *Bucket* mengikuti DPD kontraktual atas piutang kotor; kolektibilitas OJK diturunkan lewat pemetaan dan **tidak sepenuhnya reproduktif** (faktor kualitatif/one-obligor, `POJK 35/2018` Pasal 93–94), sehingga hasil `DPK` dari dashboard ditandai "perkiraan". (b) `Stage 2 PSAK 109` tidak diturunkan dari DPD; hanya ditampilkan sebagai referensi (`C-38`). (c) Restrukturisasi dan pelunasan dapat memengaruhi pergerakan *bucket*; kasus tersebut ditandai.

### 2.2 Analisis *vintage*/kohort (Pendekatan Jumlah Kontrak vs. Saldo Awal Eksposur)
**Definisi Dua Pendekatan.** Misalkan $C_v$ adalah himpunan kontrak yang dicairkan pada kohort bulan $v$ (dengan tenor kontrak awal $\ge M_{\min}$ bulan), dan $E_{k,0}$ adalah **saldo pokok pencairan awal (*initial financed principal at origination*)** kontrak $k \in C_v$. Pada usia kontrak $m$ bulan sejak pencairan (*Month-on-Book* / MOB $m$), tingkat keterlambatan kumulatif (*cumulative ever-delinquent rate* untuk ambang $\ge d$ DPD) dihitung dalam dua versi yang dibedakan secara tegas:

$$V^{(cnt)}_v(m)=\frac{1}{|C_v|}\sum_{k \in C_v} \mathbb{1}\!\left[\max_{1 \le u \le m} \text{DPD}_k(u) \ge d\right], \qquad V^{(bal)}_v(m)=\frac{\sum_{k \in C_v} E_{k,0}\,\mathbb{1}\!\left[\max_{1 \le u \le m} \text{DPD}_k(u) \ge d\right]}{\sum_{k \in C_v} E_{k,0}}$$

Pembilang dan penyebut pada $V^{(bal)}_v(m)$ sama-sama memakai **saldo awal pencairan $E_{k,0}$** agar amortisasi angsuran pokok antara MOB 1 hingga MOB 6/9 tidak mengecilkan pembilang secara semu (sedangkan rasio tunggakan posisi berjalan pada MOB $m$, bila diperlukan, dihitung terpisah dengan membagi saldo menunggak pada MOB $m$ terhadap total saldo aktif kohort pada MOB $m$).

**Kecocokan & Aturan Eksklusi Tenor Skema.** Selaras dengan kontrol *first 6th/9th installment default* yang terverifikasi (`S-01` hlm. 263).
**Batas Ketat.** (a) **Tagihan Anjak Piutang (*Factoring*, tenor `1–6 bulan`, `S-02` Catatan 8 hlm. PDF 61) TIDAK BOLEH dipaksakan menggunakan *vintage analysis* tonggak angsuran ke-6/ke-9** karena berbasis jatuh tempo faktur jangka pendek; pemantauan dini *Factoring* menggunakan umur lewat jatuh tempo faktur (`1–10` dan `11–30 DPD`) serta konsentrasi *payor*. Untuk Pembiayaan Konsumen (`2–60 bulan`, `S-02` Catatan 6), hanya kontrak dengan tenor awal $\ge 9$ bulan yang dimasukkan ke kohort evaluasi MOB-6/MOB-9. (b) Kohort kecil menghasilkan kurva berfluktuasi → kohort dengan jumlah kontrak di bawah ambang minimum ($|C_v| < n_{\min}$) digabung ke tingkat triwulanan atau disembunyikan dengan penanda ukuran sampel; (c) kohort muda belum "matang" (sensor kanan) — kurva dipotong pada umur yang tersedia, tidak diekstrapolasi.

### 2.3 Ambang berbasis persentil
**Usulan.** Untuk setiap segmen $s$ dan indikator $x$ (mis. arus masuk tunggakan baru), hitung distribusi historis pada jendela bergulir $N$ bulan, lalu:

$$T^{watch}_s=Q_{p_w}(x_s),\qquad T^{action}_s=Q_{p_a}(x_s)$$

dengan **usulan awal** $p_w$ dan $p_a$ (mis. persentil menengah-atas dan tinggi) yang **dikalibrasi lewat *backtest*** — nilai pastinya tidak ditetapkan di sini.

**Mengapa persentil, bukan $\mu + k\sigma$.** Saldo dan laju tunggakan cenderung condong dan bergerombol; asumsi normal pada diagram kendali klasik akan menghasilkan ambang yang menyesatkan. Persentil bebas distribusi dan mudah dijelaskan kepada pengguna non-statistik.

**Pagar.** (a) Pita ini adalah **rujukan analitik**; limit resmi tetap dari Komite Manajemen Risiko (`S-01` hlm. 234) dan, bila ada, ditampilkan sebagai garis utama. (b) Periode stres tidak dihapus diam-diam: pengaruhnya dilaporkan dengan perbandingan jendela. (c) Perubahan parameter wajib tercatat dan disetujui.

### 2.4 Segmentasi berbasis aturan
Segmen dibentuk dari dimensi yang sudah bermakna bagi pengguna (skema × sektor × KSKC × kohort). **Alasan menolak klasterisasi:** (1) hasil klaster sulit dijelaskan kepada eksekutif dan operasional; (2) jumlah debitur kecil membuat klaster tidak stabil; (3) segmen berbasis aturan konsisten antar periode sehingga tren dapat dibandingkan. Tabulasi silang disertai **aturan ukuran minimum sel** untuk menghindari kesimpulan dari sel terlalu kecil.

### 2.5 Matriks prioritas berbasis aturan (pengganti *weighted scoring*)
Prioritas $=f(\text{tingkat sinyal}, \text{tingkat eksposur})$ lewat matriks 3×3 (`Proposed_Solution_Architecture.md` §4). **Alasan tidak memakai bobot:** menetapkan bobot antar-faktor (mis. DPD vs eksposur vs *Rule 96*) membutuhkan data kalibrasi hasil akhir (*outcome*) yang belum tersedia; bobot buatan akan tampak objektif padahal arbitrer.
- **Asal-usul & status batas `10 hari` dan `30/31 hari`:** Batas `10 hari kalender` berasal dari regulasi OJK `POJK 35/POJK.05/2018` Pasal 92 ayat (3a)–(3b) jo. `POJK 46/2024` yang memisahkan kolektibilitas *Lancar* (`0–10 DPD`) dari *DPK* (`11–90 DPD`); batas `30/31 hari` berasal dari pembagian pita umur akuntansi (`1–30 hari` vs `31–60 hari`, `S-02` Catatan 5–8) sekaligus *backstop* kuantitatif **`31–90 hari`** *Stage 2 PSAK 109* (`S-02` Catatan 2c(vii) hlm. PDF 31). Dalam matriks ini, keduanya berstatus **usulan jangkar analitik studi kasus**, bukan klaim atas ambang batas penagihan internal resmi SANF.
- **Syarat ukuran sampel & distribusi persentil eksposur:** Karena distribusi eksposur B2B sangat menceng kanan (*heavy-tailed*) dengan jumlah grup debitur terbatas, perhitungan kuantil eksposur wajib dilakukan pada **distribusi tingkat portofolio/skema yang memenuhi ukuran sampel minimum (mis. $n \ge 30$ grup debitur aktif)**, bukan pada sel sub-segmen kecil. Apabila ukuran sampel $n < 30$, pengelompokan eksposur beralih menggunakan pita nominal tetap yang disetujui mentor RMIS atau pengurutan peringkat langsung dengan menampilkan nilai $n$.
- **Bukan model kebijakan resmi:** Matriks 3×3 ini **bukan model kebijakan kredit/koleksi resmi SANF**, melainkan heuristik bantu pengurutan tinjauan manusia yang setiap peringkatnya dapat dijelaskan transparan dengan dua kolom.

---

## 3. Penanganan Masalah Statistik Khas Portofolio Ini

| Masalah | Gejala | Penanganan |
|---|---|---|
| Debitur sedikit, tiket besar | Satu kontrak menggeser rasio segmen | Laporkan versi saldo dan jumlah; ukuran minimum sel; agregasi per grup debitur; jendela 3 bulan bergulir |
| Ketidakstabilan rasio pada sampel kecil | Persentase ekstrem tanpa makna | Interval ketidakpastian: Wilson untuk proporsi berbasis jumlah; *bootstrap* untuk rasio berbasis saldo; tampilkan jumlah $n$ |
| Heterogenitas antarskema | Anjak piutang berperilaku berbeda dari sewa pembiayaan | Analisis terpisah per skema; tidak digabung sebelum diperiksa |
| Paradoks agregasi | Tren agregat berlawanan dengan tren segmen | Selalu sertakan dekomposisi kontribusi segmen |
| Musiman/siklus | Pola bulanan dan siklus komoditas | Bandingkan dengan periode setara; **tidak** menyimpulkan sebab-akibat dari data makro (`Source_Validation.md` §4) |
| Sensor kanan pada kohort muda | Kurva tampak membaik karena belum matang | Potong pada umur tersedia |
| Perubahan definisi/sistem | Diskontinuitas deret | Catat tanggal perubahan; jangan satukan deret tanpa penyesuaian |

---

## 4. Evaluasi Sinyal (*Backtest*), Dapat Dilakukan Tanpa Menunggu Pengguna

Pada data historis, sebuah **peringatan** didefinisikan sebagai ambang `Watch/Action` yang terlampaui; sebuah **kejadian** didefinisikan (usulan) sebagai segmen/kontrak yang kemudian masuk `31–90 DPD` atau kolektibilitas lebih buruk dalam $h$ bulan berikutnya.

| Metrik | Rumus | Pertanyaan yang dijawab |
|---|---|---|
| Presisi peringatan | peringatan yang diikuti kejadian ÷ seluruh peringatan | Seberapa sering sinyal "benar"? |
| *Recall* (cakupan) | kejadian yang didahului peringatan ÷ seluruh kejadian | Berapa banyak kejadian terlewat? |
| *Lead time* | selisih waktu peringatan → kejadian (median) | Seberapa awal? |
| Tingkat alarm palsu | peringatan tanpa kejadian ÷ jumlah periode-segmen | Beban kerja yang ditimbulkan |

Kalibrasi $p_w$, $p_a$, dan $h$ dilakukan untuk menyeimbangkan presisi dan *recall* **bersama mentor RMIS**, dengan memperhitungkan biaya tinjauan manusia. Hasil kalibrasi **tidak boleh** ditulis sebagai kinerja SANF kecuali dihitung dari data internal yang sah.

---

## 5. Mengapa Kombinasi Ini yang Paling Sesuai

1. **Dapat dijelaskan.** Setiap keluaran (laju, persentil, matriks) dapat dijelaskan dalam satu kalimat kepada eksekutif maupun staf operasional (`S-29`).
2. **Sesuai data.** Tidak menuntut data hasil akhir yang belum diketahui keberadaannya; bekerja pada *snapshot* DPD yang lazim.
3. **Selaras kontrol yang ada.** *Roll-rate* dan *vintage* memetakan langsung ke pemantauan *overdue* dan angsuran ke-6/ke-9 (`S-01` hlm. 263–266).
4. **Tahan terhadap sampel kecil.** Persentil, interval ketidakpastian, dan ukuran minimum sel dipilih karena karakter B2B tiket besar.
5. **Dapat diaudit.** Parameter terdokumentasi dan dapat ditinjau fungsi pengendalian (`POJK 42/2024` Pasal 21 ayat 1h, `S-16`).
6. **Tidak menimbulkan risiko model.** Tanpa model prediktif, risiko validasi model dan *black box* dihindari; ML hanya layak dipertimbangkan kemudian bila data hasil akhir terbukti memadai dan ada persetujuan tata kelola model.
