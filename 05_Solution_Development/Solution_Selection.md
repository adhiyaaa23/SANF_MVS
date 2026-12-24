# Pemilihan Solusi Utama (*Weighted Scoring*) — Checkpoint 4

**Tahap:** Checkpoint 4 — *Solution Development* (Bagian 3: Pemilihan Solusi Utama)  
**Tanggal:** 11 Desember 2026

> **Penegasan.** *Weighted scoring* adalah **alat bantu keputusan**, bukan fakta objektif. Skor didasarkan pada bukti terverifikasi dan asumsi yang dinyatakan; kondisi internal (data, *workbook*) yang belum diketahui ditandai sebagai risiko pada skor terkait, **tidak** ditutup dengan skor tinggi di kriteria lain.

---

## 1. Kriteria, Bobot, dan Skala

| Kriteria | Bobot | Makna skor (1–5) |
|---|---:|---|
| Dampak terhadap keputusan operasional | 25% | 5 = mengubah kualitas keputusan sepanjang `DETECT→DIAGNOSE→PRIORITIZE`; 1 = hampir tanpa efek |
| Kesesuaian dengan root cause | 20% | 5 = menjawab ketiga `RCH`; 3 = menjawab satu secara penuh; 1 = tidak terkait |
| Kelayakan teknis | 20% | 5 = sepenuhnya dalam lingkup alat dan wewenang intern; 1 = butuh perubahan sistem inti |
| Ketersediaan data | 15% | 5 = data yang dibutuhkan hampir pasti tersedia; 1 = data tidak mungkin tersedia |
| Efisiensi implementasi | 10% | 5 = usaha kecil untuk hasil yang berguna; 1 = usaha sangat besar |
| Kemudahan evaluasi | 10% | 5 = keberhasilan dapat diukur objektif dengan *baseline* mudah; 1 = sulit diukur |

Catatan: "ketersediaan data" dinilai terhadap kebutuhan, **bukan** terhadap fakta internal yang tidak diketahui; skor yang bergantung pada asumsi diberi catatan.

---

## 2. Alasan Setiap Skor

### Alternatif A — *Early-Warning Dashboard Enhancement*
| Kriteria | Skor | Alasan |
|---|---:|---|
| Dampak keputusan | **3** | Menggeser deteksi lebih awal (nilai nyata: lapisan pra-NPF bergerak lebih dulu daripada `NPF Gross`, `C-10`, `C-35`), tetapi peringatan tanpa penelusuran dan urutan tinjauan berisiko berhenti sebagai sinyal pasif (`Problem_Selection.md` §1.1). |
| Kesesuaian root cause | **3** | Menjawab `RCH-1` secara penuh; `RCH-2` dan `RCH-3` tidak terjawab. |
| Kelayakan teknis | **5** | Analitik agregat dan visual; selaras kompetensi Statistika dan alat resmi (`S-05`); tidak butuh perubahan sistem. |
| Ketersediaan data | **4** | Hanya butuh *snapshot* kontrak berkala; laporan keuangan SANF menunjukkan analisis umur dan tahapan tersedia secara pelaporan (`S-02`), namun **riwayat *snapshot* di *warehouse* belum diketahui** — itu sebabnya bukan 5. |
| Efisiensi | **5** | Cakupan sempit, hasil berguna segera. |
| Kemudahan evaluasi | **5** | *Backtest* historis (waktu lead, presisi, *false alert*) dapat dilakukan tanpa menunggu pengguna. |

### Alternatif B — *Guided Risk Diagnosis Dashboard*
| Kriteria | Skor | Alasan |
|---|---:|---|
| Dampak keputusan | **3** | Mempercepat penjelasan penyebab, tetapi tanpa pemicu dini dan urutan tinjauan; penelusuran terjadi setelah ada yang memperhatikan angka. |
| Kesesuaian root cause | **3** | Menjawab `RCH-2` penuh; `RCH-1` dan `RCH-3` tidak. |
| Kelayakan teknis | **4** | Teknik Tableau terjangkau, tetapi *view* tingkat kontrak, kinerja, dan RLS menambah kompleksitas. |
| Ketersediaan data | **3** | Butuh gabungan banyak atribut (grading, grup, objek) pada kunci konsisten; ketersediaan **tidak diketahui**. |
| Efisiensi | **4** | Usaha sedang; sebagian besar usaha ada di pembentukan *view* gabungan. |
| Kemudahan evaluasi | **3** | Butuh uji pengguna untuk membuktikan manfaat; tidak ada *backtest* objektif sederhana. |

### Alternatif C — *Integrated Risk Monitoring & Action Prioritization Dashboard*
| Kriteria | Skor | Alasan |
|---|---:|---|
| Dampak keputusan | **5** | Satu-satunya yang menutup `DETECT→DIAGNOSE→PRIORITIZE`; sinyal berujung pada daftar tinjauan berperingkat yang dapat dijelaskan. |
| Kesesuaian root cause | **5** | Menjawab `RCH-1`, `RCH-2`, `RCH-3`. |
| Kelayakan teknis | **3** | Cakupan terluas bagi satu intern dalam 3–6 bulan; dimitigasi dengan tahapan modular, tetapi tetap lebih berat daripada A dan B. |
| Ketersediaan data | **3** | Kebutuhan gabungan A dan B ditambah log tindak lanjut; rancangan bertahap dengan data agregat/sintetis sebagai cadangan menjaga skor di tengah (bukan 2). |
| Efisiensi | **3** | Usaha terbesar, tetapi komponen dipakai bersama (satu *analytical view* bersama, satu kamus metrik) sehingga lebih efisien daripada membangun A dan B terpisah; Tahap 1 menghasilkan nilai sebelum tahap berikutnya. |
| Kemudahan evaluasi | **4** | Sinyal dievaluasi dengan *backtest*; penelusuran dan prioritas dievaluasi dengan uji tugas (*task walkthrough*) terhadap *baseline* Minggu 3. |

---

## 3. Perhitungan Transparan

Skor berbobot = Σ (skor × bobot). Kontribusi per kriteria:

| Kriteria (bobot) | A | B | C |
|---|---:|---:|---:|
| Dampak (25%) | 3×0,25 = **0,75** | 3×0,25 = **0,75** | 5×0,25 = **1,25** |
| Kesesuaian RC (20%) | 3×0,20 = **0,60** | 3×0,20 = **0,60** | 5×0,20 = **1,00** |
| Kelayakan teknis (20%) | 5×0,20 = **1,00** | 4×0,20 = **0,80** | 3×0,20 = **0,60** |
| Data (15%) | 4×0,15 = **0,60** | 3×0,15 = **0,45** | 3×0,15 = **0,45** |
| Efisiensi (10%) | 5×0,10 = **0,50** | 4×0,10 = **0,40** | 3×0,10 = **0,30** |
| Evaluasi (10%) | 5×0,10 = **0,50** | 3×0,10 = **0,30** | 4×0,10 = **0,40** |
| **Total** | **3,95** | **3,30** | **4,00** |

Peringkat: **C (4,00) > A (3,95) > B (3,30).**

> **Catatan kejujuran.** Selisih C dan A hanya **0,05** — di dalam rentang ketidakpastian skor ordinal. Ini harus dibaca sebagai "C dan A hampir setara pada bobot dasar", bukan "C jelas menang".

---

## 4. Uji Sensitivitas Bobot (dihitung dengan skrip, bukan manual)

| Skenario bobot (Dampak / RC / Teknis / Data / Efisiensi / Evaluasi) | A | B | C | Peringkat 1 |
|---|---:|---:|---:|---|
| Dasar (25/20/20/15/10/10) | 3,95 | 3,30 | **4,00** | C |
| Kelayakan ditekankan (20/15/25/15/15/10) | **4,15** | 3,40 | 3,80 | **A** |
| Dampak dan RC ditekankan (30/25/15/10/10/10) | 3,80 | 3,25 | **4,20** | C |
| Data dan evaluasi ditekankan (20/15/20/20/10/15) | **4,10** | 3,30 | 3,85 | **A** |
| Bobot merata (≈16,7 setiap kriteria) | **4,17** | 3,33 | 3,83 | **A** |

**Temuan.**
1. **B konsisten peringkat terakhir** pada semua skenario — dapat dikesampingkan dengan keyakinan.
2. **Peringkat 1 antara A dan C bergantung pada bobot:** C unggul bila dampak dan kesesuaian akar penyebab dominan; A unggul bila kelayakan, data, dan efisiensi ditekankan.
3. Kesimpulan jujur: pilihan sebenarnya adalah **seberapa jauh rantai keputusan ditutup**, bukan skor semata.

---

## 5. Keputusan: Solusi Utama = Alternatif C, Dikerjakan Bertahap dengan *A-First Gating*

**Solusi utama: Alternatif C — *Integrated Risk Monitoring & Action Prioritization Dashboard*, dirancang modular dan dieksekusi dalam tiga tahap berurutan di mana Tahap 1 identik dengan Alternatif A.**

### 5.1 Mengapa C dipilih (bukan A atau B)
1. **Kesesuaian dengan masalah yang sudah dikunci.** Masalah utama didefinisikan sebagai satu rantai `DETECT→DIAGNOSE→PRIORITIZE` (`C-39`). A hanya menutup sepertiga rantai; memilih A berarti secara diam-diam mengganti masalah menjadi "hanya deteksi dini" dan mengulang risiko yang sudah diidentifikasi: sinyal pasif tanpa tindak lanjut.
2. **Dominasi struktural (opsi bernilai).** A dan B adalah **himpunan bagian** dari C. Dengan tahapan bergerbang, memilih C **tidak menghilangkan** hasil A: Tahap 1 menghasilkan A secara utuh. Jika data atau waktu membatasi, proyek berhenti di Tahap 1 dengan hasil yang sama seperti memilih A sejak awal. Biaya tambahan memilih C hanya berupa perencanaan, bukan hasil yang dikorbankan.
3. **Efisiensi komponen bersama.** Satu *analytical view*, satu kamus metrik, dan satu logika ambang melayani ketiga tahap; membangun A dan B secara terpisah akan menduplikasi pekerjaan ini.
4. **Kesesuaian dengan arah SANF yang terverifikasi.** Inisiatif TI #6 menargetkan alat bantu keputusan manajemen secara langsung (`S-01` hlm. 154); alat bantu keputusan menuntut lebih dari peringatan.
5. **Mengapa bukan B.** B konsisten terendah pada seluruh skenario: penelusuran tanpa pemicu dan urutan, dengan ketergantungan data terbesar.

### 5.2 Syarat agar C tetap realistis (menjawab skor teknis 3 dan efisiensi 3)
- **Gerbang keputusan antar-tahap** (konseptual): Tahap 1 (`DETECT`) → Tahap 2 (`DIAGNOSE`) → Tahap 3 (`PRIORITIZE`). Setiap gerbang bergantung pada temuan *baseline audit* (kesiapan data, riwayat *snapshot*, atribut tersedia) dan persetujuan mentor RMIS.
- **Jika riwayat *snapshot* tidak memadai:** turun ke data agregat atau sintetis untuk bukti konsep (`Proposed_Solution_Architecture.md` §6).
- **Jika atribut grup/agunan tidak tersedia:** Tahap 2 dibatasi pada dimensi yang ada; Tahap 3 memakai tingkat segmen/kontrak saja.
- **Kriteria berhenti yang sah:** menyelesaikan Tahap 1 saja adalah hasil yang dapat diterima, bukan kegagalan.

### 5.3 Keputusan yang diminta dari pengguna
Karena selisih skor tipis dan peringkat bergantung bobot, mohon konfirmasi bahwa **orientasi rantai penuh (C bertahap)** memang sesuai preferensi. Bila preferensi lebih pada risiko eksekusi minimal, **Alternatif A** adalah cadangan yang sudah terkandung dalam Tahap 1 dan tidak memerlukan perubahan rancangan lain.

> **Batas klaim.** Hasil pemilihan ini adalah rancangan konseptual (`C-43`), bukan solusi yang diterapkan di SANF, dan seluruh asumsi data masih menunggu validasi internal.
