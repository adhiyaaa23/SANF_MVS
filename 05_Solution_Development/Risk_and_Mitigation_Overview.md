# Risiko dan Mitigasi — Ikhtisar Solusi (Checkpoint 4)

**Cakupan:** solusi terpilih Alternatif C bertahap (`Solution_Selection.md`).  
**Label:** semua penilaian adalah **estimasi studi kasus**, bukan hasil *risk register* internal SANF. Kemungkinan (K) dan Dampak (D): Rendah / Sedang / Tinggi.  
**Catatan:** *risk register* formal, pemilik risiko, dan KPI berada di luar checkpoint ini.  
**Tanggal:** 11 Desember 2026

---

## 1. Matriks Risiko

| # | Risiko | Penyebab | Dampak jika terjadi | K | D | Mitigasi | Sisa risiko |
|---|---|---|---|---|---|---|---|
| R1 | **Kualitas data** | Atribut kosong/tidak konsisten; basis `DPD` kotor, `DPK`/`NPF` pokok, `Stage 2` berbeda | Indikator menyesatkan | S | T | Profiling kelengkapan dan konsistensi sebelum dipakai (`S-25`, `S-26`); satu kamus metrik; pelabelan basis; hentikan modul bila kualitas tidak memadai | Sedang |
| R2 | **Positif palsu (alarm palsu)** | Ambang terlalu sensitif | Beban tinjauan; pengguna mengabaikan peringatan | S | S | *Backtest* tingkat alarm palsu; pita dua tingkat; tinjauan kalibrasi berkala | Rendah–sedang |
| R3 | **Negatif palsu (kejadian terlewat)** | Ambang terlalu longgar; sampel kecil | Pemburukan tidak terdeteksi | S | T | Laporkan *recall*; tampilkan versi saldo dan jumlah; jangan menjadikan dashboard satu-satunya kontrol (kontrol yang ada tetap berjalan, `S-01` hlm. 263–266) | Sedang |
| R4 | **Salah kalibrasi ambang** | Riwayat pendek; periode stres; perubahan sistem | Pita tidak mewakili kondisi sebenarnya | S | S | Tandai "belum terkalibrasi" bila riwayat tidak cukup; bandingkan jendela; persetujuan mentor atas parameter; limit resmi tetap rujukan utama | Sedang |
| R5 | **Interpretabilitas** | Peringkat sulit dijelaskan | Pengguna tidak percaya atau salah pakai | R | S | Matriks aturan dua kolom; tidak ada skor tersembunyi; *tooltip* definisi; tidak memakai ML | Rendah |
| R6 | **Privasi data** | Data tingkat kontrak, ekspor tidak sah | Pelanggaran kerahasiaan nasabah/regulasi | S | T | Akses *read-only* dan *least-privilege*; pengenal tersamarkan; RLS; larangan ekspor baris nasabah; sintetis/agregat untuk prototipe dan dokumentasi eksternal; kepatuhan kebijakan DLP/`ISO 27001:2022` (`S-01` hlm. 152–153; `S-17`) | Rendah |
| R7 | **Adopsi pengguna** | Tidak sesuai alur kerja; tampilan terlalu padat; tidak dilibatkan | Dashboard tidak dipakai | S | S | Wawancara dan uji tugas pada *baseline audit*; dua persona; rilis bertahap; masukan pengguna sebelum tahap berikutnya | Sedang |
| R8 | **Integrasi sistem** | Kunci penggabungan tidak konsisten; log tindak lanjut tidak terstruktur | Modul `DIAGNOSE`/`PRIORITIZE` tidak dapat dibangun | S | S | Gerbang data antar-tahap; pendekatan agregat/sintetis; status tindak lanjut hanya-baca; **tidak** mengubah sistem inti | Sedang |
| R9 | **Kinerja dashboard** | Tampilan tingkat kontrak berat | Lambat, tidak dipakai | S | S | Pra-agregasi di *view*; batasi detail kontrak pada langkah *drill* terakhir; uji waktu muat | Rendah–sedang |
| R10 | **Cakupan melebar** | Tiga tahap, satu intern | Tidak ada tahap selesai | T | T | Gerbang berurutan; Tahap 1 = Alternatif A sebagai hasil minimum yang sah; hentikan di gerbang bila data/waktu tidak cukup | Sedang |
| R11 | **Penyalahgunaan sebagai keputusan otomatis** | Peringkat dibaca sebagai perintah | Keputusan kredit tidak tepat | R | T | Label "alat bantu tinjauan manusia"; tidak ada keluaran tindakan kredit; kewenangan keputusan tetap pada fungsi berwenang | Rendah |
| R12 | **Salah tafsir sebab-akibat** | Data makro dikaitkan dengan DPK internal | Kesimpulan tidak sah | S | S | Aturan non-kausal (`Source_Validation.md` §4); dekomposisi hanya deskriptif | Rendah |

---

## 2. Risiko yang Memerlukan Perhatian Paling Awal

1. **R1 dan R8 (data dan integrasi)** menentukan apakah Tahap 2–3 layak; keduanya diuji pada *baseline audit* Minggu 1 (`Internal_Validation_Plan.md` Kegiatan 2).
2. **R3 dan R4 (negatif palsu dan kalibrasi)** adalah risiko analitik paling bermakna; kontrol utamanya adalah *backtest* dan limit resmi sebagai rujukan.
3. **R6 (privasi)** bersifat tidak dapat ditawar; berlaku sejak hari pertama.

## 3. Batasan yang Menjadi Mitigasi Struktural

| Batasan proyek | Risiko yang diredam |
|---|---|
| Akses *read-only* | R6, R8 |
| Memakai *warehouse* dan Tableau yang ada | R8, R9 |
| Tanpa modifikasi sistem inti | R8 |
| Tanpa keputusan kredit otomatis | R5, R11 |
| Tanpa ekspor data nasabah tidak sah | R6 |
| Prototipe/bukti konsep, bukan produk produksi | R7, R10 |
| Data agregat atau sintetis bila integrasi tidak mungkin | R1, R6, R8 |
