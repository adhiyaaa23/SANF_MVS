# Tiga Alternatif Pendekatan Solusi — Checkpoint 4

**Tahap:** Checkpoint 4 — *Solution Development* (Bagian 2: Evaluasi Alternatif)  
**Masalah Utama (`C-39`):** *Penguatan Kapabilitas Early-Warning, Guided Drill-Down, dan Prioritisasi Tindak Lanjut Berbasis Peran pada Dashboard RMIS Tableau untuk Mendukung Keputusan Operasional Risiko Kredit Portofolio Pembiayaan Produktif SANF.*  
**Kerangka:** `DETECT → DIAGNOSE → PRIORITIZE` | **Hipotesis akar penyebab:** `RCH-1`, `RCH-2`, `RCH-3` (`C-40`–`C-42`)  
**Tanggal:** 11 Desember 2026

> **Status epistemik.** Seluruh alternatif adalah **usulan konseptual** yang masih bergantung pada hasil *baseline audit* internal (`Internal_Validation_Plan.md`). Dokumen ini **tidak** mengklaim bahwa fitur apa pun belum ada di SANF, dan tidak mengklaim solusi telah diterapkan. Fondasi yang terverifikasi (`[VF]`): *Risk Management Data Warehouse* (`S-01` hlm. 264), Tableau untuk level eksekutif dan operasional (`S-05`), *Rule 96* dan pemantauan *first 6th/9th installment default* (`S-01` hlm. 263), monitoring *LAR/overdue* (`S-01` hlm. 265–266), serta Inisiatif TI #6 Tahun 2026 (`S-01` hlm. 154). Karena itu setiap alternatif diposisikan sebagai **penguatan di atas lingkungan yang sudah ada**, bukan pembangunan dari nol.
>
> **Konsistensi definisi.** `DPD` = hari keterlambatan kontraktual atas piutang kotor; `DPK` = kolektibilitas OJK 11–90 hari kalender atas *outstanding principal* (1–10 DPD masih *Lancar*) ditambah faktor kualitatif/one-obligor; `NPF` = kolektibilitas 3–5 (>90 hari); `Stage 2 PSAK 109` = klasifikasi akuntansi *lifetime ECL* (SICR, *backstop* 31–90 hari) (`C-38`). Keempatnya tidak dipertukarkan.

---

## 1. Perbedaan Nyata Cakupan Ketiga Alternatif

Ketiga alternatif dibedakan oleh **titik akhir rantai keputusan yang dicakup**, bukan oleh nama:

| Dimensi pembeda | **A — Early-Warning Dashboard Enhancement** | **B — Guided Risk Diagnosis Dashboard** | **C — Integrated Risk Monitoring & Action Prioritization Dashboard** |
|---|---|---|---|
| Tahap rantai keputusan | `DETECT` saja | `DIAGNOSE` saja (mengasumsikan sinyal sudah ada) | `DETECT → DIAGNOSE → PRIORITIZE` secara berurutan dan terhubung |
| Pertanyaan pengguna yang dijawab | "Di mana risiko mulai bergeser?" | "Mengapa angka segmen ini bergerak, dan kontrak/grup mana pemicunya?" | "Di mana bergeser, mengapa, dan **akun/grup mana yang ditinjau lebih dulu** oleh manusia?" |
| Unit analisis | Segmen/portofolio (agregat) | Segmen → kohort → grup debitur → kontrak | Segmen → kohort → grup debitur → kontrak + daftar tinjauan berperingkat |
| Keluaran utama | Indikator laju migrasi + pita ambang | Jalur *drill-down* + atribut konteks | Indikator + *drill-down* + matriks prioritas + status tindak lanjut (*read-only*) |
| Akar penyebab yang dijawab | `RCH-1` | `RCH-2` | `RCH-1` + `RCH-2` + `RCH-3` |
| Ketergantungan data | Histori *snapshot* DPD berkala | Atribut kontrak/grup/agunan tergabung | Keduanya + indikator tingkat kontrak + log tindak lanjut (bila ada) |
| Risiko utama | Peringatan tanpa kemampuan menelusuri | Penelusuran tanpa pemicu dan urutan | Cakupan terlalu lebar bagi satu intern |

Hubungan inklusi: **A ⊂ C** dan **B ⊂ C** (Alternatif C memuat komponen A dan B, ditambah lapisan prioritisasi). Implikasinya dibahas di `Solution_Selection.md`.

---

## 2. Alternatif A — *Early-Warning Dashboard Enhancement*

**Konsep solusi.** Menambahkan satu modul pemantauan dini pada Tableau yang menampilkan **laju perpindahan antar-*bucket* DPD** dan **kohort angsuran kritis** berdampingan dengan pita ambang, sehingga pergeseran pra-NPF terlihat sebelum saldo `DPK`/`Stage 2` membesar. Tidak ada jalur penelusuran baru dan tidak ada pengurutan akun.

**Komponen utama.**
1. Panel *roll-rate* (matriks transisi `0 → 1–10 → 11–30 → 31–60 → 61–90 → >90 DPD`), berbasis saldo dan jumlah kontrak.
2. Kurva *vintage* untuk tonggak angsuran ke-6 dan ke-9 (untuk skema bertenor memadai; lihat catatan tenor di `Statistical_Methodology.md`).
3. Pita ambang berbasis persentil historis (*Normal / Watch / Action*), diberi label "rujukan analitik, bukan limit resmi".
4. Panel penjembatan definisi `DPD` ↔ `DPK` ↔ `NPF` ↔ `Stage 2 PSAK 109` dan kamus metrik pada *tooltip*.

**Hubungan dengan akar penyebab.** Menjawab langsung `RCH-1` (`C-40`). Hanya menyentuh `RCH-2` dan `RCH-3` secara tidak langsung (sinyal muncul, tetapi tidak ada alur lanjutan).

**Kebutuhan data.** *Snapshot* kontrak berkala (bulanan atau lebih rapat) dengan DPD, saldo, skema, tanggal pencairan, nomor angsuran; riwayat minimal yang cukup untuk distribusi (jumlah bulan **belum diketahui**, `[PERLU VERIFIKASI]`). Tidak memerlukan atribut grup/agunan.

**Metode analisis.** Statistik deskriptif, analisis tren, *roll-rate*, *vintage*, ambang berbasis persentil.

**Teknologi.** `SQL` (*read-only analytical view*), `Python`/`R` untuk kalibrasi dan *backtest* di luar produksi, `Tableau` (*reference lines*, *conditional color*, *tooltip*).

**Manfaat operasional.** Peringatan lebih awal untuk analis risiko dan manajer; pelabelan basis metrik mengurangi salah tafsir lintas fungsi.

**Keterbatasan.** Peringatan tanpa kemampuan menjelaskan pemicu: pengguna tetap perlu menelusuri di luar dashboard (kesenjangan `DIAGNOSE`), dan tidak ada panduan urutan tinjauan (kesenjangan `PRIORITIZE`). Risiko "*alert without actionability*" (`Problem_Selection.md` §1.1).

**Risiko implementasi.** Riwayat *snapshot* ternyata tidak cukup; ambang terkalibrasi pada data yang tidak stabil; jumlah debitur B2B kecil sehingga rasio bergejolak.

**Kesulitan bagi intern.** **Rendah–sedang.** Seluruhnya analitik agregat dan visual; tidak butuh penggabungan atribut kontrak yang kompleks.

---

## 3. Alternatif B — *Guided Risk Diagnosis Dashboard*

**Konsep solusi.** Membangun **jalur penelusuran terpandu** (*guided drill-down*) dari tampilan portofolio ke segmen, kohort, grup debitur, dan daftar kontrak yang tersamarkan, dengan atribut konteks yang relevan. Fokusnya pada **menjelaskan** perubahan angka; pemicu sinyal tidak dibangun ulang (mengandalkan indikator yang sudah ada).

**Komponen utama.**
1. *Analytical view* tingkat kontrak yang menggabungkan umur tunggakan, skema, sektor, KSKC, kategori objek/merek, kelas *Rule 96* (bila tersedia), nomor angsuran, dan penanda grup/*payor* tersamarkan.
2. Hierarki navigasi berjenjang dengan *filter/highlight actions* dan dekomposisi varians (kontribusi segmen terhadap perubahan).
3. Segmentasi berbasis aturan dari dimensi yang sudah ada (bukan klaster otomatis).
4. Pemisahan tampilan Eksekutif (ringkas) dan Operasional (meja kerja penelusuran).

**Hubungan dengan akar penyebab.** Menjawab `RCH-2` (`C-41`). Tidak menyelesaikan `RCH-1` (tanpa spesifikasi laju migrasi) maupun `RCH-3` (tanpa urutan prioritas).

**Kebutuhan data.** Gabungan banyak tabel (kontrak, akuisisi/grading, relasi grup, objek pembiayaan) pada kunci yang konsisten; ketersediaan dan kualitas gabungan ini **belum diketahui** — risiko terbesar alternatif ini.

**Metode analisis.** Statistik deskriptif, dekomposisi kontribusi (*variance attribution*), segmentasi berbasis aturan, tabulasi silang.

**Teknologi.** `SQL` (*view* gabungan), `Tableau` (*dashboard actions*, *set actions*, *parameter*), *row-level security* konseptual.

**Manfaat operasional.** Memperpendek waktu dari "angka berubah" ke "sumber perubahan"; mengurangi kebutuhan ekspor dan olah ulang manual (`F-07`).

**Keterbatasan.** Tanpa indikator pemicu dini yang terstandar, pengguna baru menelusuri **setelah** ada yang memperhatikan angka; tanpa matriks prioritas, hasil penelusuran tidak otomatis menjadi urutan tinjauan.

**Risiko implementasi.** Kunci penggabungan tidak konsisten; kinerja *Tableau* menurun pada tingkat kontrak; paparan data sensitif pada level kontrak (butuh penyamaran dan RLS).

**Kesulitan bagi intern.** **Sedang–tinggi** akibat ketergantungan data dan kebutuhan kontrol akses.

---

## 4. Alternatif C — *Integrated Risk Monitoring & Action Prioritization Dashboard*

**Konsep solusi.** Satu alur terhubung `DETECT → DIAGNOSE → PRIORITIZE` di atas satu *analytical view* bersama: sinyal dini (A) memicu penelusuran terpandu (B), dan hasilnya menjadi **daftar tinjauan berperingkat untuk manusia** menggunakan **matriks aturan yang transparan** (tanpa bobot arbitrer). Sistem **mendukung** tinjauan; **tidak** menetapkan tindakan kredit atau keputusan pembiayaan.

**Komponen utama.**
1. Modul `DETECT` (isi Alternatif A, dengan seleksi indikator berdasarkan ketersediaan data).
2. Modul `DIAGNOSE` (isi Alternatif B, dengan atribut minimum yang benar-benar diperlukan).
3. Modul `PRIORITIZE`: matriks *signal level × exposure tier*, penanda *watchlist/LAR* dan status tindak lanjut **hanya baca** (bila sumber log tersedia).
4. Dua persona: tampilan Eksekutif (kepatuhan terhadap limit/rujukan, tren, penyumbang utama) dan tampilan Operasional (daftar tinjauan, konteks kontrak/grup).
5. Kamus metrik, definisi ambang, dan catatan kewenangan (rujukan analitik vs limit resmi).

**Hubungan dengan akar penyebab.** Menjawab `RCH-1`, `RCH-2`, dan `RCH-3` secara berurutan (`C-40`–`C-42`); hanya alternatif ini yang menutup rantai sampai tahap `PRIORITIZE`.

**Kebutuhan data.** Gabungan kebutuhan A dan B, ditambah indikator tingkat kontrak/grup serta (opsional) log status tindak lanjut. **Dirancang bertahap** dengan gerbang data: bila atribut tertentu tidak tersedia, modul terkait diturunkan ke data agregat atau sintetis (`Proposed_Solution_Architecture.md` §6).

**Metode analisis.** Deskriptif, tren, *roll-rate*, *vintage*, persentil, segmentasi berbasis aturan, serta **matriks prioritas berbasis aturan** (bukan *weighted scoring*, bukan *machine learning*).

**Teknologi.** `SQL`, `Python`/`R` (kalibrasi dan *backtest* di luar produksi), `Tableau`.

**Manfaat operasional.** Menjawab tiga pertanyaan beruntun pada satu alur; daftar tinjauan berperingkat dapat dijelaskan kepada pengguna; konsisten dengan sasaran Inisiatif TI #6 sebagai alat bantu keputusan (`S-01` hlm. 154).

**Keterbatasan.** Cakupan terluas; ketergantungan data terbesar; ringkasan prioritas hanya valid bila definisi dan ambang divalidasi bersama mentor; tidak menggantikan penilaian analis kredit.

**Risiko implementasi.** Cakupan melebar (*scope creep*); kalibrasi ambang dan matriks keliru (positif/negatif palsu); beban pemeliharaan; adopsi pengguna.

**Kesulitan bagi intern.** **Tinggi bila dikerjakan serentak; sedang bila dikerjakan bertahap dengan gerbang keputusan** (Tahap 1 = isi Alternatif A). Karena itu Alternatif C hanya layak dalam bentuk **bertahap dan dapat berhenti di setiap gerbang**.

---

## 5. Ringkasan Perbandingan Kualitatif

| Aspek | A | B | C |
|---|---|---|---|
| Cakupan rantai keputusan | 1 dari 3 tahap | 1 dari 3 tahap | 3 dari 3 tahap |
| Akar penyebab dijawab | `RCH-1` | `RCH-2` | `RCH-1`–`RCH-3` |
| Ketergantungan data | Sedang | Tinggi | Tinggi (bertahap) |
| Kesulitan intern | Rendah–sedang | Sedang–tinggi | Tinggi (sedang bila bertahap) |
| Titik gagal utama | Tanpa tindak lanjut | Tanpa pemicu dan urutan | Cakupan terlalu lebar |
| Dapat berdiri sendiri bila data terbatas | Ya | Sulit | Ya, sebagai Tahap 1 (= A) |

Penilaian berbobot dan keputusan dilakukan pada [Solution_Selection.md](file:///c:/Users/HP/Downloads/SANF%20Study%20Case/05_Solution_Development/Solution_Selection.md).
