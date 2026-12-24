# KPI Framework — Kerangka Indikator Keberhasilan Solusi Dashboard RMIS

**Tahap:** Checkpoint 5 — *Implementation, KPI & Risk Evaluation* (Bagian 3: *KPI Framework*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Solusi Utama (`C-43`):** *Integrated Risk Monitoring & Action Prioritization Dashboard* (`DETECT → DIAGNOSE → PRIORITIZE`)  
**Tanggal Penyusunan:** 11 Desember 2026  

> **Pernyataan Kejujuran Pengukuran (*Zero Fabricated Baselines*):**  
> Tidak ada satu pun angka *baseline* aktual maupun hasil pengujian internal PT Surya Artha Nusantara Finance (SANF) yang dikarang dalam dokumen ini. Seluruh nilai *baseline* dinyatakan secara jujur sebagai **`[BELUM TERSEDIA — Diukur pada Tahap 1/Tahap 2/Tahap 6]`** beserta prosedur pengumpulannya (termasuk mekanisme alternatif melalui pengujian prototipe apabila data historis belum mencukupi). Seluruh target yang dicantumkan berstatus **Target Awal Usulan Proyek Intern (*Proposed Initial Prototype Target*)** yang harus disepakati bersama Mentor RMIS setelah angka *baseline* diperoleh.

---

## 1. Ikhtisar Pemetaan 12 KPI terhadap Alur `DETECT → DIAGNOSE → PRIORITIZE`

| Kode KPI | Nama Indikator | Dimensi Evaluasi | Modul Solusi yang Diukur | Satuan | Status Baseline Saat Ini |
|---|---|---|---|---|---|
| **KPI-A1** | *Alert Precision* | A. *Analytical Performance* | `DETECT` (MVS) | Persentase (`%`) | Belum tersedia *(diukur via backtest)* |
| **KPI-A2** | *Alert Recall* (*Count-Based* & *Exposure-Weighted*) | A. *Analytical Performance* | `DETECT` (MVS) | Persentase (`%`) | Belum tersedia *(diukur via backtest)* |
| **KPI-A3** | *False Alarm Rate* | A. *Analytical Performance* | `DETECT` (MVS) | Persentase (`%`) | Belum tersedia *(diukur via backtest)* |
| **KPI-A4** | *Median Lead Time* | A. *Analytical Performance* | `DETECT` (MVS) | Hari kalender atau Bulan | Belum tersedia *(diukur via backtest)* |
| **KPI-A5** | *Roll-Rate Monitoring Consistency* | A. *Analytical Performance* | `DETECT` (MVS) | Persentase (`%`) | Belum tersedia *(diukur pada Data Prep)* |
| **KPI-B1** | *Task Completion Rate* | B. *Dashboard Usability* | `DETECT → PRIORITIZE` | Persentase (`%`) | Belum tersedia *(diukur Mgg 2 Walkthrough)* |
| **KPI-B2** | *Average Task Completion Time* | B. *Dashboard Usability* | `DETECT → PRIORITIZE` | Detik (atau Menit) | Belum tersedia *(diukur Mgg 2 Walkthrough)* |
| **KPI-B3** | *Drill-Down Success Rate* | B. *Dashboard Usability* | `DIAGNOSE` | Persentase (`%`) | Belum tersedia *(diukur Mgg 2 Walkthrough)* |
| **KPI-B4** | *User Satisfaction* | B. *Dashboard Usability* | Dua Persona (*Exec & Oper*) | Skor `0–100` (atau Skala `1–5`) | Belum tersedia *(diukur Mgg 2 & Tahap 6)* |
| **KPI-C1** | *Time to Identify Priority Accounts* | C. *Operational Decision Support* | `PRIORITIZE` | Menit (atau Detik) | Belum tersedia *(diukur Mgg 2 Walkthrough)* |
| **KPI-C2** | *Consistency of Prioritization* | C. *Operational Decision Support* | `PRIORITIZE` | Koefisien / Persentase (`%`) | Belum tersedia *(diukur via kasus uji)* |
| **KPI-C3** | *Follow-Up Visibility* | C. *Operational Decision Support* | `PRIORITIZE` | Persentase (`%`) | Belum tersedia *(diukur pada Audit SOP)* |

---

## 2. Notasi Umum Evaluasi Sinyal Peringatan Dini (Konsistensi Matematis & Pencegahan Hitung Ganda Dimensi A)

Untuk menjamin konsistensi matematis penuh antara `KPI-A1`, `KPI-A2`, `KPI-A3`, dan `KPI-A4` tanpa mencampuradukkan ambang operasional dengan klasifikasi akuntansi serta tanpa menghitung observasi berulang secara keliru:

1. **Populasi Berisiko (*At-Risk Cohort* $\mathcal{R}_t$) & Pencegahan Hitung Ganda (*Anti-Double-Counting Rule*):**
   - Evaluasi dilakukan pada unit pengamatan $u$ (kontrak atau grup debitur tersamarkan pada evaluasi mikro; atau sub-segmen pada mode agregat) yang pada periode pengamatan $t$ **masih berada di bawah ambang kejadian pemburukan operasional** (`DPD` $\le 30$ hari pada $t$).
   - Begitu suatu unit $u$ telah melewati ambang kejadian pemburukan operasional (`DPD >= 31 hari`) pada suatu periode $t^*$, unit tersebut **dikeluarkan dari populasi berisiko $\mathcal{R}_{t}$ pada periode-periode berikutnya selama episode tunggakan yang sama berlangsung** (hingga lunas atau pulih penuh kembali ke `0 DPD`). Selain itu, untuk evaluasi *recall* berbasis episode pemburukan ($e \in \mathcal{E}$), setiap episode transisi pertama unit $u$ menembus `DPD >= 31 hari` hanya dihitung **satu kali** menggunakan bobot eksposur tetap pada awal jendela pengamatan pra-kejadian.
2. **Pemisahan Tegas Kejadian Pemburukan Operasional vs. Klasifikasi Akuntansi `Stage 2 PSAK 109`:**
   - **Sinyal Peringatan ($A_{u,t} = 1$):** Indikator dini pada Modul `DETECT` melewati pita ambang usulan (*Watch/Action*) pada periode $t$ ($A_{u,t} = 0$ jika tidak memicu peringatan).
   - **Kejadian Pemburukan Operasional ($Y^{\text{op}}_{u,t}(h) = 1$):** Unit $u \in \mathcal{R}_t$ mengalami perburukan tunggakan kontraktual menembus ambang operasional **`DPD >= 31 hari kalender`** (atau ambang operasional sekunder `DPD >= 91 hari kalender`) dalam jendela evaluasi $h \in \{1, 2, 3\}$ bulan ke depan ($Y^{\text{op}}_{u,t}(h) = 0$ jika tetap `< 31 DPD` sepanjang $h$ bulan).
   - **Larangan Penyetaraan dengan `Stage 2 PSAK 109`:** Ambang operasional `31 DPD` **TIDAK disamakan** dengan klasifikasi akuntansi `Stage 2 PSAK 109`. Klasifikasi `Stage 2` ditentukan oleh fungsi akuntansi/keuangan berdasarkan evaluasi *Significant Increase in Credit Risk* (*SICR*, perubahan *lifetime PD* dan kriteria kualitatif selain *backstop* hari tunggakan; `S-02` Catatan 2c) dan **hanya ditampilkan sebagai informasi referensi** apabila klasifikasi resmi yang sah tersedia dari sistem sumber.
3. **Empat Sel Matriks Kontingensi Evaluasi Operasional:**
   - $TP = \sum_{(u,t)\in\mathcal{O}} \mathbb{1}[A_{u,t}=1 \land Y^{\text{op}}_{u,t}(h)=1]$ *(peringatan tepat mendahului kejadian pemburukan operasional)*;
   - $FP = \sum_{(u,t)\in\mathcal{O}} \mathbb{1}[A_{u,t}=1 \land Y^{\text{op}}_{u,t}(h)=0]$ *(peringatan tidak diikuti kejadian pemburukan operasional dalam $h$ bulan)*;
   - $FN = \sum_{(u,t)\in\mathcal{O}} \mathbb{1}[A_{u,t}=0 \land Y^{\text{op}}_{u,t}(h)=1]$ *(kejadian pemburukan operasional terjadi tanpa didahului peringatan dalam jendela $h$ bulan)*;
   - $TN = \sum_{(u,t)\in\mathcal{O}} \mathbb{1}[A_{u,t}=0 \land Y^{\text{op}}_{u,t}(h)=0]$ *(kondisi normal tanpa peringatan dan tanpa pemburukan operasional)*.

---

## 3. Dimensi A — *Analytical Performance* (`KPI-A1` s.d. `KPI-A5`)

### `KPI-A1` — *Alert Precision*
1. **Definisi:** Proporsi sinyal peringatan dini yang dikeluarkan oleh Modul `DETECT` yang benar-benar diikuti oleh kejadian pemburukan kredit (`31–90 DPD` atau lebih buruk) dalam jendela waktu evaluasi $h$ bulan ke depan.
2. **Formula Matematis:**
   $$\text{Alert Precision} = \frac{TP}{TP + FP} \times 100\%$$
3. **Satuan Pengukuran:** Persentase (`%`).
4. **Sumber Data:** Tabel *snapshot* historis umur piutang (`DPD`) pada *Risk Management Data Warehouse* dan log keluaran simulasi pita ambang Modul `DETECT`.
5. **Frekuensi Pengukuran:** Sekali saat kalibrasi/*backtesting* prototipe (Tahap 3 & Tahap 6), kemudian dievaluasi secara triwulanan apabila diadopsi operasional.
6. **Cara Memperoleh Baseline:** Menghitung presisi aturan penanda sederhana yang berlaku saat ini (misalnya hanya menandai segmen ketika saldo akhir bulan naik) pada jendela data historis yang sama. **Apabila data historis multi-bulan belum tersedia:** dilakukan pencatatan prospektif (*shadow monitoring log*) atas sinyal yang muncul pada prototipe selama bulan berjalan magang dan diverifikasi realisasinya pada penutupan 1–2 siklus bulan berikutnya.
7. **Target Awal yang Diusulkan:** Peningkatan relatif `>= +10 poin persentase` dibandingkan aturan naif *baseline* (atau rentang indikatif usulan awal `>= 50%` pada pita *Action*, **dikunci ulang setelah distribusi kejadian dasar/*base rate* historis diketahui**).
8. **Justifikasi Target:** Pada portofolio berkualitas aset tinggi seperti SANF (*NPF Gross* `0,56%`, `DPK` `1,99%` pokok; `S-02`), *base rate* kejadian buruk relatif rendah sehingga menuntut *precision* terlalu mendekati 100% akan mengorbankan *recall*; target perbaikan relatif terhadap aturan naif memastikan sinyal cukup informatif bagi analis tanpa mengklaim angka absolut tanpa dasar.
9. **Keterbatasan Interpretasi:** Apabila sebuah peringatan pada masa operasional memicu intervensi penagihan dini yang **berhasil mencegah** debitur menunggak $>30$ hari, observasi tersebut akan tercatat secara teknis sebagai $FP$ (*intervention paradox*), sehingga *precision* operasional aktual harus dibaca bersama log tindakan.

---

### `KPI-A2` — *Alert Recall* (*Count-Based Recall* & *Exposure-Weighted Recall*)
1. **Definisi:** Proporsi kejadian pemburukan kredit operasional aktual (episode transisi pertama menembus `DPD >= 31 hari kalender`) yang berhasil didahului oleh minimal satu sinyal peringatan dini pada Modul `DETECT` dalam jendela $h$ bulan sebelum kejadian. Indikator ini **dibedakan secara eksplisit menjadi dua metrik terpisah**:
   - **Count-Based Recall:** Mengukur proporsi **jumlah episode unit/kontrak** yang terdeteksi sebelum memburuk.
   - **Exposure-Weighted Recall:** Mengukur proporsi **nilai eksposur saldo pokok** yang berhasil tertangkap sebelum memburuk, menggunakan basis pembobotan yang konsisten tanpa hitung ganda.
2. **Formula Matematis:**
   Dievaluasi pada himpunan episode pemburukan operasional yang saling lepas $e \in \mathcal{E}$ (di mana setiap episode transisi pertama unit $u$ ke `DPD >= 31 hari` pada waktu $t_{\text{event},e}$ hanya dihitung **satu kali**, dengan status terdeteksi $TP_e = \mathbb{1}[\max_{1 \le \tau \le h} A_{u, t_{\text{event},e}-\tau} = 1]$ dan terlewat $FN_e = 1 - TP_e = \mathbb{1}[\max_{1 \le \tau \le h} A_{u, t_{\text{event},e}-\tau} = 0]$):
   - **Count-Based Recall** (dengan $TP = \sum_{e \in \mathcal{E}} TP_e$ dan $FN = \sum_{e \in \mathcal{E}} FN_e$):
     $$\text{Count-Based Recall} = \frac{TP}{TP + FN} \times 100\%$$
   - **Exposure-Weighted Recall** (dengan bobot $w_e$ adalah ***Outstanding Principal* unit pada awal jendela pra-kejadian** $t_{\text{event},e} - h$, menggunakan satu basis saldo pokok yang seragam untuk seluruh $e \in \mathcal{E}$):
     $$\text{Exposure-Weighted Recall} = \frac{\sum_{e \in \mathcal{E}} w_e \cdot TP_e}{\sum_{e \in \mathcal{E}} w_e \cdot TP_e + \sum_{e \in \mathcal{E}} w_e \cdot FN_e} \times 100\%$$
   *(Penetapan evaluasi berbasis episode pertama $e \in \mathcal{E}$ dengan bobot tunggal $w_e$ pada $t_{\text{event},e} - h$ mencegah satu kontrak besar yang menunggak selama beberapa bulan berturut-turut dihitung berulang kali pada pembilang maupun penyebut).*
3. **Satuan Pengukuran:** Persentase (`%`) untuk kedua versi.
4. **Sumber Data:** Tabel *snapshot* historis umur piutang (`DPD`) dan *Outstanding Principal* pada *Risk Management Data Warehouse* serta hasil *backtesting* Modul `DETECT`.
5. **Frekuensi Pengukuran:** Saat *backtesting* prototipe (Tahap 3 & Tahap 6) dan kaji ulang triwulanan.
6. **Cara Memperoleh Baseline:** Menghitung *Count-Based Recall* dan *Exposure-Weighted Recall* secara terpisah atas daftar pantau rutin pra-prototipe pada periode historis yang sama. **Jika histori belum memadai:** diukur secara prospektif selama masa *shadow run* prototipe serta diverifikasi kebenaran kodenya pada skenario data sintetis terstruktur.
7. **Target Awal yang Diusulkan:**
   - **Target *Exposure-Weighted Recall*:** Usulan awal `>= 70%` dari total bobot eksposur *Outstanding Principal* yang mengalami episode pemburukan ke `DPD >= 31 hari`.
   - **Target *Count-Based Recall*:** Usulan awal `>= 60%` dari jumlah episode unit yang mengalami pemburukan ke `DPD >= 31 hari` (target final keduanya dikunci bersama Mentor RMIS setelah *baseline* diperoleh).
8. **Justifikasi Target:** Dalam pembiayaan produktif B2B *high-ticket* SANF, kerugian finansial terkonsentrasi pada eksposur bernilai besar sehingga *Exposure-Weighted Recall* ditetapkan dengan target sedikit lebih tinggi untuk melindungi materialitas portofolio, sedangkan *Count-Based Recall* tetap dipantau terpisah agar kontrak bernilai menengah-kecil tidak terabaikan (`POJK 42/2024` Pasal 20 `[S-16]`).
9. **Keterbatasan Interpretasi:** Gagal bayar mendadak akibat guncangan proyek eksternal seketika pada kontrak `0 DPD` tidak selalu dapat ditangkap oleh riwayat umur pembayaran internal; selain itu perbedaan tajam antara *Exposure-Weighted* dan *Count-Based Recall* mengindikasikan konsentrasi deteksi pada satu kelompok ukuran tiket tertentu yang wajib diperiksa secara terpisah.

---

### `KPI-A3` — *False Alarm Rate* (*False Positive Rate*)
1. **Definisi:** Proporsi observasi unit-periode yang sesungguhnya tetap sehat ($Y_{u,t}(h) = 0$) namun keliru memicu sinyal peringatan dini pada Modul `DETECT` (dibedakan secara tegas dari *False Discovery Rate* $= 1 - \text{Precision} = FP/(TP+FP)$).
2. **Formula Matematis:**
   $$\text{False Alarm Rate (FAR)} = \frac{FP}{FP + TN} \times 100\%$$
3. **Satuan Pengukuran:** Persentase (`%`).
4. **Sumber Data:** Matriks kontingensi evaluasi *backtesting* atau log *shadow run* prototipe pada *Risk Management Data Warehouse*.
5. **Frekuensi Pengukuran:** Saat kalibrasi ambang persentil ($p_w, p_a$) di Tahap 3/Tahap 6 dan evaluasi triwulanan.
6. **Cara Memperoleh Baseline:** Menghitung FAR dari aturan penanda sederhana pra-prototipe pada data historis yang sama, atau menghitung proporsi peringatan berlebih pada bulan pertama uji coba *shadow run* prototipe sebelum penyesuaian ambang.
7. **Target Awal yang Diusulkan:** Usulan batas atas awal `<= 15%` untuk pita *Action* dan `<= 25%` untuk pita *Watch* (disesuaikan bersama mentor RMIS agar jumlah akun peringatan per siklus tidak melebihi kapasitas tinjauan mingguan tim).
8. **Justifikasi Target:** Menjaga keseimbangan beban kerja kognitif analis RMIS dan KSKC agar tidak terjadi kelelahan peringatan (*alert fatigue*) ketika ambang kuantil diatur terlalu rendah.
9. **Keterbatasan Interpretasi:** Pada populasi di mana sebagian besar akun sehat ($TN$ sangat besar), nilai FAR dapat tampak kecil meskipun jumlah absolut $FP$ cukup banyak; karena itu FAR **wajib selalu dibaca berpasangan dengan `KPI-A1` (*Alert Precision*) dan jumlah absolut akun peringatan per periode**.

---

### `KPI-A4` — *Median Lead Time*
1. **Definisi:** Nilai tengah (median) selisih waktu sejak sinyal peringatan dini pertama kali menyala dalam jendela pengamatan ($t_{\text{alert}, e}$) hingga saat terjadinya **kejadian pemburukan operasional** ($t_{\text{event,op}, e}$, yaitu pertama kali kontrak/grup menembus ambang operasional **`DPD >= 31 hari kalender`**, atau evaluasi sekunder menuju **`DPD >= 91 hari kalender`**), dihitung khusus pada episode pemburukan yang terdeteksi benar ($e \in TP$). **Catatan Pemisahan Konsep:** Kejadian pemburukan operasional ini didefinisikan murni berdasarkan umur keterlambatan kontraktual (`DPD`) dan **tidak disamakan dengan tanggal perpindahan klasifikasi akuntansi `Stage 2 PSAK 109`**; klasifikasi `Stage 2` hanya ditampilkan di dashboard sebagai informasi referensi apabila angka/status resminya tersedia dari sistem sumber akuntansi (`S-02` Catatan 2c; `C-38`).
2. **Formula Matematis:**
   $$\text{Median Lead Time} = \operatorname{Median}_{e \in TP}\!\left(t_{\text{event,op}, e} - t_{\text{alert}, e}\right)$$
   dengan $t_{\text{event,op}, e} > t_{\text{alert}, e}$.
3. **Satuan Pengukuran:** Hari kalender (apabila *snapshot* mingguan/harian tersedia) atau Bulan kalender (apabila *snapshot* bulanan).
4. **Sumber Data:** Jejak waktu (*timestamp*) riwayat *snapshot* `DPD` kontraktual pada *Risk Management Data Warehouse*.
5. **Frekuensi Pengukuran:** Saat *backtesting* Tahap 3 & Tahap 6, serta evaluasi semesteran.
6. **Cara Memperoleh Baseline:** Mengukur selisih waktu deteksi pada mekanisme pelaporan rutin saat ini terhadap tanggal kontrak pertama kali melewati ambang operasional `DPD >= 31 hari`. **Jika data historis panjang belum tersedia:** diukur secara prospektif dari frekuensi pembaruan *snapshot* dan sampel episode tunggakan yang teramati selama masa uji coba prototipe.
7. **Target Awal yang Diusulkan:** Minimal `>= 1 siklus pemantauan` lebih awal sebelum kontrak melewati ambang operasional `DPD >= 31 hari` (misalnya `>= 15–30 hari kalender` atau `>= 1 bulan` mendahului kejadian pemburukan operasional).
8. **Justifikasi Target:** Median dipilih alih-alih rata-rata hitung (*mean*) agar kebal terhadap pencilan jeda waktu ekstrem; peringatan minimal 1 siklus pembayaran penuh sebelum mencapai `31 DPD` memberikan waktu kerja nyata bagi tim operasional untuk meninjau arus kas tagihan debitur secara proaktif.
9. **Keterbatasan Interpretasi:** Resolusi *lead time* dibatasi oleh frekuensi penyimpanan *snapshot* di *Data Warehouse* (jika hanya tersedia *snapshot* akhir bulan, *lead time* hanya terukur dalam kelipatan integer 1 bulan), dan metrik ini mengukur kecepatan peringatan terhadap tunggakan operasional (`DPD`), bukan waktu pengakuan penurunan nilai akuntansi (`PSAK 109`).

---

### `KPI-A5` — *Roll-Rate Monitoring Consistency*
1. **Definisi:** Persentase sel kombinasi *bucket* asal $i$ dan periode-segmen $m$ ($m = 1,\dots,M$) pada `Analytical View` Modul `DETECT` yang secara simultan memenuhi dua syarat kebenaran rekonsiliasi dalam satuan persentase yang seragam (toleransi $\tau = 0{,}01\%$, setara proporsi $10^{-4}$): (a) galat rekonsiliasi relatif saldo asal terhadap saldo referensi *Risk Management Data Warehouse* ($\text{RRE}_{i,m}$) tidak melebihi `0,01%`, dan (b) selisih jumlah baris persentase transisi *roll-rate* ($\varepsilon^{\text{row}}_{i,m}$) terhadap `100%` tidak melebihi `0,01%` (dengan perlakuan khusus terdefinisi ketika saldo referensi bernilai nol).
2. **Formula Matematis:**
   Dengan penyebut saldo referensi *Risk Management Data Warehouse* $E^{\text{DW}}_{i}(m) \ge 0$ dan saldo hasil agregasi `Analytical View` $E^{\text{view}}_{i}(m) \ge 0$ (keduanya pada basis saldo asal yang sama, dalam satuan Rupiah):
   - **Galat Rekonsiliasi Relatif (*Relative Reconciliation Error*, dalam `%`):**
     $$\text{RRE}_{i,m} = \begin{cases} \dfrac{\left|E^{\text{view}}_{i}(m) - E^{\text{DW}}_{i}(m)\right|}{E^{\text{DW}}_{i}(m)} \times 100\%, & \text{jika } E^{\text{DW}}_{i}(m) > 0 \\[8pt] 0\%, & \text{jika } E^{\text{DW}}_{i}(m) = 0 \text{ dan } E^{\text{view}}_{i}(m) = 0 \\[4pt] +\infty \text{ (Gagal Rekonsiliasi)}, & \text{jika } E^{\text{DW}}_{i}(m) = 0 \text{ dan } E^{\text{view}}_{i}(m) \neq 0 \end{cases}$$
   - **Galat Identitas Baris Transisi (dalam poin persentase `%`, untuk $RR^{(bal)}_{i \to j}(m)$ yang dinyatakan dalam `%`):**
     $$\varepsilon^{\text{row}}_{i,m} = \begin{cases} \left|\sum_{j} RR^{(bal)}_{i \to j}(m) - 100\%\right|, & \text{jika } E^{\text{DW}}_{i}(m) > 0 \text{ dan } E^{\text{view}}_{i}(m) > 0 \\[4pt] 0\%, & \text{jika } E^{\text{DW}}_{i}(m) = 0 \text{ dan } E^{\text{view}}_{i}(m) = 0 \text{ (baris kosong ditandai N/A)} \end{cases}$$
   - **Tingkat Konsistensi Pemantauan *Roll-Rate* (dalam `%`):**
     $$\text{Roll-Rate Monitoring Consistency} = \frac{1}{M}\sum_{m=1}^{M} \mathbb{1}\!\left[\text{RRE}_{i,m} \le 0{,}01\% \;\land\; \varepsilon^{\text{row}}_{i,m} \le 0{,}01\%\right] \times 100\%$$
3. **Satuan Pengukuran:** Persentase (`%`), dengan batas toleransi $\tau = 0{,}01\%$ pada kedua komponen galat.
4. **Sumber Data:** Kueri pemeriksaan integritas otomatis (*reconciliation check query*) pada `Analytical View` SQL terhadap tabel referensi *Risk Management Data Warehouse*.
5. **Frekuensi Pengukuran:** Setiap kali terjadi pembaruan data (*data refresh*) atau perubahan kueri pada Tahap 2, 3, dan 6.
6. **Cara Memperoleh Baseline:** Menjalankan skrip audit rekonsiliasi pada kueri draf awal di Tahap 2 sebelum aturan penanganan kontrak lunas/tutup, restrukturisasi, dan sel bersaldo nol diseragamkan.
7. **Target Awal yang Diusulkan:** **`100%`** dari seluruh $M$ kombinasi *bucket*-periode-segmen memenuhi syarat toleransi $\text{RRE}_{i,m} \le 0{,}01\%$ dan $\varepsilon^{\text{row}}_{i,m} \le 0{,}01\%$.
8. **Justifikasi Target:** Toleransi relatif `0,01%` mengakomodasi pembulatan aritmetika titik-mengambang (*floating-point rounding*) secara realistis baik pada jumlah persentase baris maupun agregasi saldo, sembari tetap menangkap setiap kebocoran *join* kontrak yang hilang atau terduplikasi (`POJK 42/2024` Pasal 26 ayat 4g `[S-16]`; Pipino et al., 2002 `[S-26]`), serta mencegah pembagian dengan nol ketika suatu *bucket* di cabang/segmen tertentu sedang memiliki saldo `Rp0`.
9. **Keterbatasan Interpretasi:** Konsistensi `100%` membuktikan kebenaran rekonsiliasi kalkulasi terhadap tabel *Data Warehouse*, tetapi tetap bergantung pada ketepatan pencatatan transaksi pembayaran di sistem hulu.

---

## 4. Dimensi B — *Dashboard Usability* (`KPI-B1` s.d. `KPI-B4`)

### `KPI-B1` — *Task Completion Rate*
1. **Definisi:** Persentase skenario tugas pemantauan risiko standar (mencakup tugas `DETECT`, `DIAGNOSE`, dan `PRIORITIZE` sesuai cakupan tahap) yang berhasil diselesaikan dengan benar oleh responden pengguna langsung di dalam dashboard Tableau tanpa bantuan pemandu dan tanpa harus mengolah ulang di Excel.
2. **Formula Matematis:**
   $$\text{Task Completion Rate} = \frac{\sum_{u=1}^{U}\sum_{q=1}^{Q} S_{u,q}}{U \times Q} \times 100\%$$
   di mana $U$ adalah jumlah pengguna uji, $Q$ adalah jumlah skenario tugas standar, dan $S_{u,q} \in \{0, 1\}$ bernilai $1$ jika pengguna $u$ menyelesaikan tugas $q$ dengan jawaban tepat di dalam dashboard.
3. **Satuan Pengukuran:** Persentase (`%`).
4. **Sumber Data:** Lembar observasi pengujian ketergunaan terstruktur (*Task Walkthrough Log* pada Tahap 1 dan Tahap 6).
5. **Frekuensi Pengukuran:** Dua kali selama proyek magang: pengukuran *baseline* (Tahap 1 Minggu 2) dan evaluasi prototipe akhir (Tahap 6).
6. **Cara Memperoleh Baseline:** Menjalankan 3 skenario tugas standar (`Internal_Validation_Plan.md` Kegiatan 4) menggunakan alur kerja/tampilan yang dipakai pengguna saat ini pada Minggu ke-2 magang.
7. **Target Awal yang Diusulkan:** `>= 85%` tugas standar terselesaikan tuntas langsung di dalam prototipe Tableau (atau peningkatan relatif terhadap skor *baseline* Minggu ke-2).
8. **Justifikasi Target:** Mengacu pada prinsip *Cognitive Fit* Yigitbasioglu & Velcu (2012) (`S-29`), dashboard pendukung keputusan yang selaras dengan peran pengguna harus memungkinkan penyelesaian pertanyaan pemantauan inti tanpa perpindahan alat ke *spreadsheet* eksternal.
9. **Keterbatasan Interpretasi:** Pengujian dilakukan pada sampel pengguna internal berukuran kecil ($U = 3\text{–}5$ responden kunci sesuai struktur ramping SANF), sehingga hasil mencerminkan evaluasi formatif terarah, bukan estimasi parameter populasi statistik skala besar.

---

### `KPI-B2` — *Average Task Completion Time*
1. **Definisi:** Rata-rata waktu yang dibutuhkan pengguna untuk menyelesaikan seluruh skenario tugas pemantauan risiko standar dari saat membuka tampilan hingga memperoleh kesimpulan yang benar (dilaporkan bersama nilai **median** untuk mengantisipasi kemencengan waktu).
2. **Formula Matematis:**
   $$\overline{T}_{\text{task}} = \frac{1}{|\Omega|}\sum_{(u,q) \in \Omega} \left(t^{\text{end}}_{u,q} - t^{\text{start}}_{u,q}\right)$$
   dengan $\Omega = \{(u,q) : S_{u,q} = 1\}$ adalah himpunan pasangan pengguna-tugas yang berhasil diselesaikan (waktu kegagalan/*timeout* dicatat terpisah agar tidak membiaskan rata-rata).
3. **Satuan Pengukuran:** Detik (atau Menit).
4. **Sumber Data:** Pencatatan waktu (*stopwatch / timestamp log*) pada sesi *Task Walkthrough* Tahap 1 dan Tahap 6.
5. **Frekuensi Pengukuran:** Dua titik ukur (*pre-prototype baseline* Minggu 2 vs. *post-prototype evaluation* Tahap 6).
6. **Cara Memperoleh Baseline:** Mengukur durasi penyelesaian skenario tugas yang setara menggunakan tampilan/prosedur eksisting pada Minggu ke-2 magang (termasuk waktu ekspor dan filter Excel apabila pengguna saat ini memerlukan langkah tersebut).
7. **Target Awal yang Diusulkan:** Penurunan waktu penyelesaian rata-rata (dan median) sebesar **`>= 25%–30%`** dibandingkan *baseline* Minggu ke-2 (atau `<= 90 detik` per tugas pencarian sinyal/segmen di dalam prototipe).
8. **Justifikasi Target:** Target penurunan relatif (`% reduksi dari baseline`) jauh lebih jujur dan adil dibandingkan mengklaim angka mutlak sewenang-wenang sebelum mengetahui kompleksitas *workbook* eksisting SANF.
9. **Keterbatasan Interpretasi:** Dipengaruhi oleh efek pembelajaran pengguna (*learning effect*) apabila responden diuji dua kali; dimitigasi dengan mengganti periode bulan/segmen kasus uji pada Tahap 6 dengan tingkat kesulitan yang setara.

---

### `KPI-B3` — *Drill-Down Success Rate*
1. **Definisi:** Persentase percobaan penelusuran pada Modul `DIAGNOSE` di mana pengguna berhasil menavigasi jalur *Guided Drill-Down* dari sinyal perubahan tingkat portofolio hingga menemukan segmen, kohort/*Rule 96*, dan grup/kontrak tersamarkan penyumbang utama secara tepat dalam maksimal $K_{\max}$ langkah interaksi (usulan $K_{\max} = 4$ klik) tanpa tersesat navigasi.
2. **Formula Matematis:**
   $$\text{Drill-Down Success Rate} = \frac{\sum_{u=1}^{U}\sum_{d=1}^{D} \mathbb{1}\!\left[\text{benar}_{u,d}=1 \;\land\; \text{klik}_{u,d} \le K_{\max}\right]}{U \times D} \times 100\%$$
   dengan $D$ adalah jumlah skenario tugas penelusuran penyebab pada evaluasi Modul `DIAGNOSE`.
3. **Satuan Pengukuran:** Persentase (`%`).
4. **Sumber Data:** Log observasi langkah klik pada pengujian pengguna Modul `DIAGNOSE` (Tahap 6; khusus jika proyek melewati Gerbang 1).
5. **Frekuensi Pengukuran:** Pada pengukuran *baseline* Minggu 2 dan pengujian Tahap 6.
6. **Cara Memperoleh Baseline:** Mengukur keberhasilan penelusuran penyebab pada dashboard eksisting di Minggu ke-2 (bila pengguna harus keluar ke Excel karena jalur klik berhenti, maka tercatat bernilai $0$ untuk penelusuran *in-dashboard*). **Jika Modul `DIAGNOSE` diuji dengan data sintetis/agregat:** *baseline* diukur terhadap tampilan tabel datar tanpa *guided filter actions*.
7. **Target Awal yang Diusulkan:** `>= 80%` skenario diagnosis berhasil ditelusuri tepat sasaran dalam `<= 4 langkah klik`.
8. **Justifikasi Target:** Mengoperasionalkan mantra arsitektur visual Shneiderman (1996) (*"Overview first, zoom and filter, then details-on-demand"*, `S-27`) ke dalam ukuran perilaku navigasi yang konkret.
9. **Keterbatasan Interpretasi:** Indikator ini hanya diaktifkan apabila proyek melanjutkan ke Tahap 4 (`DIAGNOSE`); jika proyek berhenti pada MVS `DETECT` (skenario 3 bulan), KPI ini ditandai *Not Applicable (Out of MVS Scope)*.

---

### `KPI-B4` — *User Satisfaction*
1. **Definisi:** Tingkat kepuasan dan persepsi kemudahan pakai (*perceived usefulness & ease of use*) responden pengguna internal (mencakup perwakilan pengguna *Executive View* dan *Operational View*) setelah mencoba prototipe dashboard, diukur menggunakan kuesioner terstandar ringkas (misalnya *System Usability Scale* / SUS 10 butir berskala `0–100` atau 5 butir Likert `1–5` atas kejelasan definisi, ketajaman sinyal, dan bantuan keputusan).
2. **Formula Matematis:**
   Untuk instrumen *System Usability Scale* (SUS 10 butir $X_{u,1},\dots,X_{u,10} \in \{1,\dots,5\}$ pada $U$ responden):
   $$\text{SUS}_u = 2,5 \times \left(\sum_{j \text{ ganjil}}(X_{u,j}-1) + \sum_{j \text{ genap}}(5-X_{u,j})\right), \qquad \overline{\text{SUS}} = \frac{1}{U}\sum_{u=1}^{U} \text{SUS}_u$$
3. **Satuan Pengukuran:** Skor indeks `0–100` (disertai rata-rata skor butir `1,00–5,00`).
4. **Sumber Data:** Formulir evaluasi singkat pasca-pengujian (*post-walkthrough questionnaire*) dari Mentor RMIS dan pengguna uji.
5. **Frekuensi Pengukuran:** Setelah sesi *baseline walkthrough* (opsional sebagai pembanding persepsi awal) dan pada akhir Tahap 6 (*Testing & Evaluation*).
6. **Cara Memperoleh Baseline:** Mengumpulkan penilaian persepsi awal responden pada akhir wawancara Tahap 1 mengenai kemudahan menelusuri sinyal risiko dini pada alur kerja saat ini.
7. **Target Awal yang Diusulkan:** Skor rata-rata SUS `>= 70 / 100` (atau rata-rata kepuasan butir `>= 4,0 / 5,0`) tanpa ada butir kejelasan definisi metrik yang bernilai `< 3,0`.
8. **Justifikasi Target:** Dalam literatur evaluasi ketergunaan sistem informasi, skor SUS $\ge 68\text{–}70$ merupakan ambang standar ketergunaan yang dapat diterima dengan baik (*acceptable usability*), realistis untuk prototipe *proof-of-concept* magang.
9. **Keterbatasan Interpretasi:** Merupakan ukuran persepsi subjektif yang rentan terhadap bias kesantunan (*courtesy bias*) rekan internal terhadap mahasiswa magang; karena itu **tidak boleh dijadikan satu-satunya bukti keberhasilan** dan wajib dibaca bersama metrik perilaku objektif (`KPI-B1` dan `KPI-B2`).

---

## 5. Dimensi C — *Operational Decision Support* (`KPI-C1` s.d. `KPI-C3`)

### `KPI-C1` — *Time to Identify Priority Accounts*
1. **Definisi:** Waktu total yang diperlukan seorang analis risiko atau pengguna operasional untuk menghasilkan daftar terurut akun/grup debitur prioritas tertinggi (`P1`) pada suatu wilayah KSKC atau skema pembiayaan beserta alasan pemicunya (*tingkat sinyal* dan *tingkat eksposur*) yang siap dibahas dalam tinjauan operasional.
2. **Formula Matematis:**
   $$T_{\text{priority}} = \frac{1}{U_{\text{op}}}\sum_{u=1}^{U_{\text{op}}} \left(t^{\text{list\_ready}}_{u} - t^{\text{open}}_{u}\right)$$
   dengan $U_{\text{op}}$ adalah jumlah pengguna peran operasional/analis yang diuji pada Tugas C (`PRIORITIZE`).
3. **Satuan Pengukuran:** Menit (atau Detik).
4. **Sumber Data:** Observasi waktu penyelesaian Tugas C pada Tahap 1 (*baseline*) dan Tahap 6 (evaluasi prototipe).
5. **Frekuensi Pengukuran:** Dua titik ukur (*baseline* Minggu 2 vs. evaluasi Tahap 6; khusus bila Tahap 5 `PRIORITIZE` dilaksanakan).
6. **Cara Memperoleh Baseline:** Mengukur waktu aktual yang saat ini dibutuhkan analis/pengguna untuk menyusun daftar prioritas tinjauan mingguan (mulai dari penarikan laporan, penggabungan/pemfilteran Excel bila ada, hingga daftar prioritas siap). **Jika belum ada proses rutin yang seragam:** *baseline* diukur menggunakan tabel data tersamarkan tanpa matriks 3×3 otomatis vs. menggunakan tampilan Modul `PRIORITIZE`.
7. **Target Awal yang Diusulkan:** Penurunan waktu penyusunan daftar tinjauan prioritas sebesar **`>= 40%`** terhadap *baseline* olah manual (atau selesai dalam `<= 3 menit` langsung di *Operational View*).
8. **Justifikasi Target:** Otomatisasi pengelompokan kuadran matriks 3×3 di dalam *Analytical View* menghapus langkah pengurutan dan penggabungan kolom eksposur-DPD secara berulang di *spreadsheet*.
9. **Keterbatasan Interpretasi:** Mengukur kecepatan **penyiapan daftar tinjauan**, bukan durasi analisis kredit mendalam per debitur maupun hasil penagihan akhir di lapangan.

---

### `KPI-C2` — *Consistency of Prioritization*
1. **Definisi:** Tingkat kesesuaian (konkordansi) antara kelas urutan prioritas tinjauan yang dihasilkan oleh Matriks Aturan 3×3 ($M_c \in \{1,2,3,4\}$ untuk `P1` s.d. `P4`) dan penilaian independen (*expert judgment*) Mentor/Analis Senior RMIS ($E_c \in \{1,2,3,4\}$) pada $N_{\text{case}}$ kasus uji grup debitur tersamarkan. Evaluasi memisahkan secara tegas empat ukuran yang berbeda fungsi: **(a) *Overall Exact Agreement***, **(b) *Overall Adjacent Agreement***, **(c) *P1 Critical-Class Agreement***, dan **(d) *Quadratic Weighted Cohen's Kappa ($\kappa_w$)***.
2. **Formula Matematis:**
   Pada $N_{\text{case}}$ kasus uji tersamarkan ($c = 1,\dots,N_{\text{case}}$):
   - **Overall Exact Agreement** (proporsi seluruh kasus yang kelasnya sama persis di `P1–P4`):
     $$\text{Exact Agreement} = \frac{1}{N_{\text{case}}}\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[M_c = E_c\right] \times 100\%$$
   - **Overall Adjacent Agreement** (proporsi seluruh kasus yang selisih kelas ordinalnya paling banyak 1 tingkat, termasuk yang tepat sama):
     $$\text{Adjacent Agreement} = \frac{1}{N_{\text{case}}}\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[|M_c - E_c| \le 1\right] \times 100\%$$
   - **P1 Critical-Class Agreement** (kesepakatan khusus pada kelas prioritas tertinggi `P1`, dibedakan dari keseluruhan kelas `P1–P4`; dihitung ketika $N_{E=1} = \sum_{c=1}^{N_{\text{case}}} \mathbb{1}[E_c = 1] > 0$):
     $$\text{P1 Recall (Expert-P1 Coverage)} = \frac{\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[M_c = 1 \;\land\; E_c = 1\right]}{\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[E_c = 1\right]} \times 100\%, \qquad \text{P1 Precision} = \frac{\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[M_c = 1 \;\land\; E_c = 1\right]}{\sum_{c=1}^{N_{\text{case}}} \mathbb{1}\!\left[M_c = 1\right]} \times 100\%$$
   - **Quadratic Weighted Cohen's Kappa ($\kappa_w$)** (mengoreksi peluang kesepakatan acak pada skala ordinal 4 kelas):
     $$\kappa_w = 1 - \frac{\sum_{i=1}^{4}\sum_{j=1}^{4} w_{ij}\,O_{ij}}{\sum_{i=1}^{4}\sum_{j=1}^{4} w_{ij}\,E_{ij}}, \qquad w_{ij} = \frac{(i - j)^2}{(4 - 1)^2}$$
     di mana $O_{ij}$ adalah proporsi observasi pada sel kontingensi $(i,j)$ dan $E_{ij}$ adalah proporsi harapan di bawah independensi marginal.
3. **Satuan Pengukuran:** Persentase (`%`) untuk *Exact Agreement*, *Adjacent Agreement*, dan *P1 Recall/Precision*; serta indeks tanpa dimensi $\kappa_w \in [-1, 1]$ untuk *Weighted Cohen's Kappa*.
4. **Sumber Data:** Lembar uji validasi buta (*blind case-vignette validation*) bersama Mentor/Analis RMIS pada Tahap 5/Tahap 6 menggunakan sampel profil tersamarkan ($N_{\text{case}} = 20\text{–}30$ kasus).
5. **Frekuensi Pengukuran:** Saat validasi aturan matriks (Gerbang 2 / Tahap 6) dan setiap kali ada kalibrasi ulang batas kuantil eksposur.
6. **Cara Memperoleh Baseline:** Meminta 2–3 pengguna mengurutkan set kasus tersamarkan yang sama secara *ad-hoc* tanpa matriks 3×3 untuk mengukur *Exact Agreement*, *Adjacent Agreement*, *P1 Agreement*, dan $\kappa_w$ awal antar-penilai (*inter-rater baseline*), lalu membandingkannya setelah dibantu matriks 3×3.
7. **Target Awal yang Diusulkan:** *P1 Recall* `>= 80%`, *Overall Exact Agreement* `>= 70%`, *Overall Adjacent Agreement* `>= 90%`, dan koefisien $\kappa_w \ge 0{,}65$ (*substantial ordinal agreement*).
8. **Justifikasi Target:** Pemisahan keempat metrik mencegah pengaburan kinerja: *Overall Exact Agreement* menilai ketepatan seluruh kelas `P1–P4`, *Adjacent Agreement* memastikan hampir tidak ada kesalahan lompatan ekstrem (misalnya ahli menilai `P1` tetapi matriks menempatkan di `P3/P4`), *P1 Recall* memastikan akun paling mendesak tidak terlewat, dan $\kappa_w$ mengoreksi efek ketidakseimbangan ukuran kelas.
9. **Keterbatasan Interpretasi:** Kasus khusus yang dipengaruhi faktor kualitatif lapangan di luar tabel `DPD`-eksposur wajar berbeda dari hasil matriks; perbedaan tersebut menegaskan mengapa matriks 3×3 berfungsi sebagai pengurut tinjauan awal dan tetap tunduk pada penilaian manusia.

---

### `KPI-C3` — *Follow-Up Visibility*
1. **Definisi:** Persentase eksposur saldo pokok (dan jumlah grup debitur) yang masuk kategori prioritas utama (`P1` atau daftar *watchlist/LAR* yang relevan pada dashboard) yang memiliki informasi status pemantauan/tindak lanjut terstruktur yang dapat dilihat langsung secara *read-only* pada tampilan operasional (misalnya status *Sudah Ditinjau / Dalam Pemantauan KSKC / Menunggu Konfirmasi* beserta tanggal pembaruan terakhir).
2. **Formula Matematis:**
   $$\text{Follow-Up Visibility} = \frac{\sum_{g \in \mathcal{P}_1} E_g\,\mathbb{1}\!\left[\text{status\_tercatat}(g) = 1 \;\land\; \text{timestamp\_valid}(g) = 1\right]}{\sum_{g \in \mathcal{P}_1} E_g} \times 100\%$$
   dengan $\mathcal{P}_1$ adalah himpunan grup debitur pada kuadran prioritas tinjauan utama dan $E_g$ adalah *outstanding principal* grup $g$ (dilaporkan juga versi jumlah grup $|\cdot|/|\mathcal{P}_1|$).
3. **Satuan Pengukuran:** Persentase (`%`).
4. **Sumber Data:** Penggabungan *read-only* antara `Analytical View` prioritas dan tabel/log status pemantauan *LAR/watchlist* yang tersedia di *Risk Management Data Warehouse* (diperiksa pada Kegiatan 5 `Internal_Validation_Plan.md`).
5. **Frekuensi Pengukuran:** Bulanan / setiap siklus tinjauan portofolio (pada Tahap 5 & Tahap 6).
6. **Cara Memperoleh Baseline:** Mengukur pada Audit SOP Tahap 1 berapa persen akun *watchlist/overdue* dini yang status tindak lanjutnya sudah tersimpan dalam tabel terstruktur yang dapat dibaca *Data Warehouse* (jika seluruhnya masih berupa email/catatan rapat tak terstruktur, maka *baseline* tercatat `0%` dengan jujur).
7. **Target Awal yang Diusulkan:**
   - **Apabila tabel log status terstruktur tersedia di *Data Warehouse*:** `>= 90%` akun `P1` berhasil terpetakan status *read-only*-nya tanpa kunci yatim (*unmatched key*).
   - **Apabila log terstruktur belum tersedia di *Data Warehouse*:** tidak dipaksakan target semu; target dialihkan menjadi `100%` kelengkapan spesifikasi skema templat log standar yang direkomendasikan kepada pemilik proses (*AR Handling* / RMIS).
8. **Justifikasi Target:** Membedakan dengan jujur antara ketercapaian teknis penyambungan data oleh intern dan ketersediaan proses pencatatan oleh unit operasional, tanpa melanggar larangan membangun aplikasi *write-back* di luar wewenang.
9. **Keterbatasan Interpretasi:** Visibilitas status (`status tercatat`) hanya mengukur **keterlacakan informasi** bahwa suatu akun sudah/belum memiliki catatan tinjauan, bukan mengukur keberhasilan penagihan kas aktual dari debitur tersebut.

---

## 6. Changelog Dokumen (`KPI_Framework.md`)

| Versi | Tanggal | Ringkasan Perubahan Teknis |
|---|---|---|
| `v1.0` | 2026-12-11 | Penyusunan awal kerangka 12 KPI pada 3 dimensi (*Analytical Performance*, *Dashboard Usability*, *Operational Decision Support*) di Checkpoint 5. |
| `v1.1` | 2026-12-11 (Pra-Slide CP6) | **Audit & Koreksi Konsistensi Teknis Pra-Presentasi:**<br>1. **`KPI-A2` (*Alert Recall*):** Memisahkan formula & target *Count-Based Recall* vs. *Exposure-Weighted Recall*, menetapkan evaluasi berbasis episode pemburukan pertama ($e \in \mathcal{E}$) dengan bobot *Outstanding Principal* tunggal pra-kejadian ($w_e$) untuk mencegah hitung ganda (*double-counting*).<br>2. **`KPI-A4` (*Median Lead Time*) & Notasi §2:** Memisahkan definisi kejadian pemburukan operasional (`DPD >= 31 hari`) secara tegas dari klasifikasi akuntansi `Stage 2 PSAK 109` (yang hanya ditampilkan sebagai informasi referensi bila tersedia dari sistem sumber sah).<br>3. **`KPI-A5` (*Roll-Rate Monitoring Consistency*):** Menyeragamkan formula rekonsiliasi saldo menjadi *Relative Reconciliation Error* ($\text{RRE}_{i,m} \le 0{,}01\%$) berpenyebut $E^{\text{DW}}_i(m)$ yang selaras dengan toleransi target `0,01%` serta menambahkan aturan khusus ketika saldo referensi bernilai nol ($E^{\text{DW}}_i(m)=0$).<br>4. **`KPI-C2` (*Consistency of Prioritization*):** Memisahkan formula *Exact Agreement*, *Adjacent Agreement* ($|M_c - E_c| \le 1$), *P1 Critical-Class Agreement* (*P1 Recall & Precision*), dan *Quadratic Weighted Cohen's Kappa* ($\kappa_w$). |
