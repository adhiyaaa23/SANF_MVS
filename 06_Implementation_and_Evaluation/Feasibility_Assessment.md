# Feasibility Assessment — Evaluasi Kelayakan Teknis, Data, Organisasi, dan Skenario Alternatif

**Tahap:** Checkpoint 5 — *Implementation, KPI & Risk Evaluation* (Bagian 5: *Feasibility Assessment*)  
**Posisi Studi Kasus:** Risk Management Information System (RMIS) Intern  
**Solusi Utama (`C-43`):** *Integrated Risk Monitoring & Action Prioritization Dashboard* (`DETECT → DIAGNOSE → PRIORITIZE`)  
**Tanggal Penyusunan:** 11 Desember 2026  

---

## 1. Evaluasi Kelayakan pada Sembilan Dimensi Implementasi

Tabel dan uraian berikut menilai kelayakan implementasi solusi secara jujur berdasarkan fakta infrastruktur SANF yang telah terverifikasi (`[VF]`), batas wewenang posisi magang, serta ketidakpastian kondisi data internal (`[PH]`):

| No | Dimensi Kelayakan | Tingkat Kelayakan | Analisis Kesiapan & Pijakan Bukti di SANF | Syarat Pengaman (*Condition for Success*) |
|---:|---|---|---|---|
| 1 | **SQL** | **Tinggi** | `SQL` tercantum eksplisit pada kualifikasi resmi *RMIS Analyst* SANF (`S-05`). Seluruh transformasi inti (agregasi saldo per *bucket* `DPD`, pembentukan *cohort snapshot*, penyamaran ID dengan fungsi *hash/mapping*, dan penggabungan dimensi) dapat ditulis dengan konstruksi SQL standar (`CTE`, `CASE WHEN`, `LAG/LEAD` *window functions*, `GROUP BY`) tanpa prosedur tersimpan yang mengubah data. | Kueri dibatasi pada *SELECT* di lapisan *analytical/staging* dan ditinjau efisiensinya bersama mentor sebelum dihubungkan ke *extract* Tableau. |
| 2 | **Python (atau R)** | **Tinggi** | `Python` dan `R` merupakan perangkat analisis resmi tim RMIS SANF (`S-05`). Dalam solusi ini, Python **tidak** perlu dipasang sebagai layanan produksi waktu-nyata (*no production ML microservice*), melainkan dipakai secara *offline* di lingkungan kerja resmi untuk profil kualitas data, eksperimen kalibrasi persentil ambang, perhitungan interval kepercayaan (*Wilson / bootstrap*), dan evaluasi *backtesting* historis. | Hasil parameter ambang yang telah disetujui ditanamkan kembali sebagai parameter sederhana di SQL/Tableau sehingga dashboard produksi/prototipe tidak bergantung pada eksekusi skrip Python harian. |
| 3 | **Tableau** | **Sangat Tinggi** | **Tableau** adalah perangkat resmi yang digunakan fungsi RMIS SANF untuk membangun *management dashboard* bagi *executive level* dan *operational level* (`S-05`). Seluruh fitur visual yang dirancang—*roll-rate heatmap*, kurva *vintage*, *bullet/reference band*, *Dashboard Filter & Highlight Actions* untuk *guided drill-down*, matriks 3×3, dan *tooltip* kamus metrik—merupakan fitur bawaan (*native*) Tableau tanpa *extension* berbayar tambahan. | Menggunakan *Tableau Extract* (`.hyper`) terjadwal atau pra-agregasi *view* SQL agar performa interaksi tetap responsif. |
| 4 | **Data Availability** | **Sedang (Bergantung Audit)** | Laporan Keuangan Auditan SANF (`S-02` Catatan 5–8, 32a) dan Laporan Tahunan (`S-01` hlm. 117–119, 263–266) membuktikan bahwa data umur `DPD`, tahapan `PSAK 109`, kolektibilitas `DPK/NPF` OJK, segmen sektor, merek, serta konsep *Rule 96* dan *first 6th/9th installment* tercatat di perusahaan `[VF]`. Namun, **panjang riwayat *monthly snapshot* kontrak dan keterhubungan kunci antar-tabel di dalam *Risk Management Data Warehouse* belum diketahui publik (`[PH]`)**. | Diterapkan desain bertahap bergerbang (*Stage Gates*): Modul `DETECT` hanya membutuhkan tabel *snapshot* umur piutang dasar, sedangkan `DIAGNOSE` dan `PRIORITIZE` menyesuaikan atribut yang benar-benar lolos audit Minggu 1–2. |
| 5 | **Read-Only Access** | **Sangat Tinggi** | Solusi dirancang 100% berbasis akses **baca-saja (*read-only*)**. Tidak ada operasi `INSERT/UPDATE/DELETE` ke pangkalan data operasional, tidak ada fitur *write-back ticketing*, dan tidak ada perubahan pada *core system*. Pendekatan ini sepenuhnya selaras dengan prinsip pemisahan tugas dan keamanan informasi `ISO 27001:2022` serta `POJK 4/POJK.05/2021` (`S-01` hlm. 152; `S-17`). | Permohonan akses dibatasi ketat pada kolom non-PII (*least-privilege*) yang disetujui kepala unit terkait. |
| 6 | **Infrastruktur** | **Tinggi** | SANF telah memiliki *database* pembiayaan terintegrasi, ***Risk Management Data Warehouse* yang dikelola sendiri oleh fungsi manajemen risiko** (`S-01` hlm. 264), lingkungan Tableau eksisting (`S-05`), serta dukungan *Security Operation Center* (SOC) dan *Data Loss Prevention* (DLP) (`S-01` hlm. 152–153). Proyek ini tidak memerlukan pengadaan server, lisensi perangkat lunak baru, maupun infrastruktur *streaming* baru. | Bekerja di dalam kapasitas jadwal *extract refresh* yang sudah berlaku pada lingkungan Tableau RMIS. |
| 7 | **Kompetensi Intern (Statistika)** | **Sangat Tinggi** | Metode yang dipilih—statistik deskriptif distribusi menceng, peluang transisi Markov/*roll-rate*, analisis ketahanan kohort (*vintage*), estimasi kuantil empiris, interval ketidakpastian sampel kecil, serta pengujian *precision/recall*—merupakan materi inti kurikulum sarjana **Statistika**. Tidak ada tuntutan rekayasa perangkat lunak *backend* skala penuh atau pemodelan *deep learning* yang melampaui kapasitas magang. | Fokus pada ketelitian definisi penyebut (*denominator*), validasi silang angka terhadap laporan resmi, dan kejelasan komunikasi bisnis. |
| 8 | **Waktu Pengerjaan (3–6 Bulan)** | **Sedang–Tinggi (dengan MVS)** | Membangun ketiga modul sekaligus tanpa pentahapan berisiko melampaui waktu apabila masa magang hanya 3 bulan. Dengan menetapkan **Modul `DETECT` sebagai *Minimum Viable Solution* (Minggu 1–12)** dan membuka `DIAGNOSE` serta `PRIORITIZE` pada Bulan ke-4 s.d. ke-6 (`Implementation_Roadmap.md`), proyek memiliki kepastian selesai tepat waktu baik pada durasi 3 bulan maupun 6 bulan. | Disiplin mematuhi kriteria berhenti pada **Gerbang 1** (akhir Minggu 8) dan **Gerbang 2** (akhir Minggu 13) untuk mencegah *scope creep*. |
| 9 | **Dukungan Mentor RMIS** | **Tinggi (Terukur)** | Beban waktu yang diminta dari Mentor RMIS dijaga sangat efisien dan terstruktur: peninjauan arah & izin akses di Minggu 1–2, validasi rekonsiliasi definisi metrik di akhir Minggu 4, keputusan Gerbang 1 di Minggu 8, keputusan aturan matriks Gerbang 2 di Minggu 13, dan evaluasi serah terima akhir (~30–45 menit sesi tinjauan mingguan/dwimingguan). | Intern menyiapkan ringkasan opsi tertulis satu halaman pada setiap sesi tinjauan agar mentor dapat mengambil keputusan dengan cepat. |

---

## 2. Rencana Kontinjensi Empat Skenario Keterbatasan Internal (*Fallback Playbook*)

Untuk memastikan proyek **tetap menghasilkan keluaran analitik yang valid, dapat diuji, dan bernilai tambah bagi tim RMIS SANF** dalam kondisi keterbatasan akses apa pun, ditetapkan empat skenario alternatif berikut:

### Skenario Alternatif 1 — Data Tingkat Kontrak Tidak Tersedia / Tidak Diizinkan bagi Intern
- **Pemicu:** Kebijakan kerahasiaan data internal membatasi akses intern hanya pada tabel ringkasan agregat (misalnya saldo piutang per skema × sektor × KSKC × pita umur `DPD` bulanan), tanpa baris kontrak atau grup debitur individual.
- **Penyesuaian Teknis Solusi:**
  1. **Pada `DETECT`:** Mengganti *contract-level cohort roll-rate* dengan ***Net Balance Flow / Aggregate Bucket Migration Ratio*** tingkat segmen (mengukur rasio saldo *bucket* `11–30 DPD` bulan $t+1$ terhadap saldo *bucket* `0–10 DPD` bulan $t$ per segmen, dengan catatan keterbatasan efek pelunasan/pencairan baru dinyatakan eksplisit) disertai pita persentil historis segmen.
  2. **Pada `DIAGNOSE`:** Membatasi jalur *guided drill-down* hingga level **Sub-Segmen (Skema × Sektor × KSKC)** disertai dekomposisi kontribusi perubahan saldo (*segment variance attribution*).
  3. **Pada `PRIORITIZE`:** Mengubah unit prioritisasi dari *Account Prioritization Matrix* menjadi ***Segment & Branch Watchlist Prioritization Matrix*** (mengurutkan kombinasi KSKC–Sektor yang paling memerlukan tinjauan portofolio mendalam oleh analis RMIS tetap), ditambah demonstrasi *proof-of-concept* matriks tingkat kontrak menggunakan **100% dataset sintetis (*synthetic dummy contracts*)** yang dibangkitkan dengan Python mengacu pada proporsi agregat publik Laporan Keuangan Auditan SANF (`S-02`).

---

### Skenario Alternatif 2 — Data Angsuran Ke-6 dan Ke-9 Tidak Lengkap atau Tidak Terhubung
- **Pemicu:** Kolom nomor urut angsuran (*installment sequence number*) atau histori tanggal jatuh tempo per angsuran tidak tersedia lengkap di *Risk Management Data Warehouse*, atau sebagian kontrak mengalami perubahan jadwal yang membuat penentuan angsuran ke-6/ke-9 ambigu.
- **Penyesuaian Teknis Solusi:**
  1. **Substitusi Berbasis Usia Kalender Kontrak (*Calendar Month-on-Book / MOB Proxy*):** Untuk kontrak pembiayaan berangsuran bulanan tetap (*Finance Lease* 36–60 bulan dan Modal Usaha 24–36 bulan), usia kalender sejak bulan pencairan (`MOB = selisih bulan laporan terhadap bulan pencairan`) digunakan sebagai proksi terukur untuk tonggak bulan ke-6 (`MOB 6`) dan bulan ke-9 (`MOB 9`), dengan memberi label eksplisit *"MOB Calendar Proxy"*.
  2. **Eksklusi Ketat Kontrak Tidak Relevan:** Skema *Factoring* (`1–6 bulan`), kontrak dengan jadwal pembayaran non-bulanan (misalnya musiman/termin khusus bila ada), dan kontrak yang tanggal pencairannya kosong dikeluarkan dari kurva *vintage* dan dipantau hanya melalui panel *roll-rate* `DPD` umum.
  3. Apabila tanggal pencairan awal pun tidak lengkap pada sebagian besar populasi, komponen *vintage* dinonaktifkan dari layar utama dan dicatat sebagai rekomendasi peningkatan kelengkapan atribut *Data Warehouse* bagi tim RMIS.

---

### Skenario Alternatif 3 — Data Historis Tidak Mencukupi untuk Kalibrasi Persentil & *Backtesting*
- **Pemicu:** *Risk Management Data Warehouse* hanya menyimpan *snapshot* posisi berjalan atau riwayat *snapshot* bulanan yang tersimpan kurang dari `12 bulan` (misalnya baru tersedia `3–6 bulan` terakhir untuk modul *Productive Financing* baru tahun 2026; `S-01` hlm. 153).
- **Penyesuaian Teknis Solusi:**
  1. **Penangguhan Pita Persentil Historis:** Tidak memaksakan perhitungan persentil kuantil ($Q_{p_w}, Q_{p_a}$) pada deret waktu yang terlalu pendek ($N < 12$ titik bulanan) karena akan menghasilkan estimasi kuantil berbias tinggi.
  2. **Penggunaan Pembanding Lintas-Seksi & Limit Resmi (*Cross-Sectional & Policy Benchmark*):** Sebagai pengganti sementara, tampilan `DETECT` menyandingkan: (a) garis *risk limit/threshold* resmi dari Komite Manajemen Risiko (bila tersedia), (b) perubahan arah jangka pendek (*Month-over-Month delta*), dan (c) perbandingan posisi satu KSKC/segmen terhadap median lintas-KSKC pada bulan yang sama, dengan label jelas ***"Mode Pemantauan Awal — Menunggu Akumulasi Histori >=12 Bulan untuk Kalibrasi Persentil"***.
  3. **Pengumpulan *Baseline* melalui Simulasi Skenario & *Shadow Run*:** *Backtesting* metodologi perhitungan diuji secara matematis menggunakan **generator data sintetis multi-siklus** untuk memverifikasi ketepatan logika kode, sementara evaluasi kegunaan keputusan tetap diukur penuh melalui pengujian skenario tugas (*task walkthrough*) bersama pengguna internal selama periode *shadow run* magang.

---

### Skenario Alternatif 4 — Dashboard Aktual (Produksi) Tidak Dapat Dimodifikasi oleh Intern
- **Pemicu:** Kebijakan tata kelola perubahan TI/RMIS melarang intern menyunting langsung *workbook* Tableau produksi yang sedang dipakai rutin oleh Direksi dan unit bisnis.
- **Penyesuaian Teknis Solusi:**
  1. **Pengembangan Prototipe Terisolasi (*Standalone Sandbox Proof-of-Concept*):** Kondisi ini justru sudah menjadi asumsi desain utama proyek. Intern membangun *workbook* prototipe terpisah (`RMIS_Decision_Support_PoC.twbx`) di dalam *folder sandbox* internal divisi *Risk Management* (atau menggunakan *dataset* tersamarkan/sintetis yang disetujui mentor) tanpa menyentuh *workbook* produksi sama sekali.
  2. **Uji Komparasi Berdampingan (*Side-by-Side Usability Evaluation*):** Evaluasi pada Tahap 6 dilakukan dengan meminta pengguna menjalankan skenario tugas di lingkungan *sandbox* prototipe, lalu membandingkan waktu penyelesaian dan kejelasan keputusannya terhadap catatan *baseline* Minggu 2.
  3. **Paket Spesifikasi Adopsi Modul (*Modular Blueprint Handover*):** Pada akhir magang, intern menyerahkan dokumentasi formula *calculated fields*, kueri *SQL view*, dan komponen lembar kerja Tableau yang modular sehingga analis RMIS tetap dapat memilih komponen mana yang ingin disalin/diintegrasikan ke dashboard produksi melalui prosedur rilis resmi perusahaan.

---

## 3. Kesimpulan Kelayakan Keseluruhan

Secara keseluruhan, rancangan solusi memiliki **tingkat kelayakan tinggi untuk posisi RMIS Intern** karena: (1) bekerja sepenuhnya di atas teknologi yang sudah terbukti digunakan tim RMIS SANF (`SQL`, `Python`/`R`, `Tableau`, dan *Risk Management Data Warehouse*), (2) menjaga batas keamanan *read-only* tanpa menyentuh *core system* maupun kewenangan keputusan kredit, (3) melindungi kepastian penyelesaian tepat waktu melalui penetapan **`DETECT` sebagai MVS mandiri**, dan (4) memiliki skenario *fallback* berbasis data agregat maupun data sintetis untuk setiap kemungkinan keterbatasan akses internal.
