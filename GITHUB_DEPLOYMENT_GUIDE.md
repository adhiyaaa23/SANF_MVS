# Panduan Deploy ke GitHub & Streamlit Community Cloud (1-Click Live Link)

Seluruh kode, konfigurasi tema korporat terang (`.streamlit/config.toml`), *entrypoint* utama (`streamlit_app.py`), `requirements.txt`, `.gitignore`, dan *GitHub Actions CI* (`.github/workflows/ci.yml`) sudah siap di-*deploy*.

---

## 1. Perlindungan Otomatis File Pribadi (`.gitignore`)

File `.gitignore` telah dikonfigurasi agar **catatan persiapan interview pribadimu TIDAK ikut ter-*upload* ke GitHub publik** ketika pewawancara SANF membuka tautan repositorimu:
- `08_User_Interview_Prep/` dan `08_User_Interview_Prep.zip` (**tetap aman di laptopmu, diabaikan oleh Git**)
- `MASTER_PROMPT_SANF_ANTIGRAVITY.md`, `REVISION_REPORT.md`, dan folder `backup_pre_employee_perspective/` (**diabaikan oleh Git**)
- Cache Python (`__pycache__/`, `.pytest_cache/`) dan file biner SQLite (`*.db`, karena otomatis di-*generate* ulang oleh *self-bootstrap* & GitHub Actions)

---

## 2. Langkah Upload ke GitHub (Copy-Paste di PowerShell)

1. Buka [https://github.com/new](https://github.com/new) dan buat repositori baru, misalnya bernama:  
   **`sanf-rmis-dashboard-mvs`** (pilih *Public* jika ingin di-*deploy* gratis ke Streamlit Community Cloud, **tanpa** mencentang *"Add a README file"*).
2. Buka **PowerShell** di folder `c:\Users\HP\Downloads\SANF Study Case`, lalu jalankan perintah berikut satu per satu:

```powershell
# 1. Inisialisasi Git & pastikan branch utama bernama main
git init
git branch -M main

# 2. Periksa daftar file yang akan di-commit (pastikan 08_User_Interview_Prep TIDAK muncul)
git status

# 3. Tambahkan seluruh file proyek & buat commit rilis v1.0.0
git add .
git commit -m "feat(rmis-mvs): release SANF RMIS MVS v1.0.0 standalone DETECT dashboard & case study"

# 4. Hubungkan ke repositori GitHub milikmu (GANTI <USERNAME_GITHUB> dengan username GitHub-mu, misal adhiyaaa23)
git remote add origin https://github.com/<USERNAME_GITHUB>/sanf-rmis-dashboard-mvs.git
git push -u origin main
```

Begitu `git push` selesai, tab **Actions** di repositori GitHub-mu akan otomatis menjalankan pipeline **SANF RMIS MVS v1.0.0 CI & QA Gate** (`pytest` + `qa_check.py --phase 7`) hingga muncul centang hijau!

---

## 3. Langkah Deploy Live Web App ke Streamlit Community Cloud (Gratis, < 2 Menit)

Agar kamu memiliki **tautan web hidup** (`https://sanf-rmis-mvs-adhiya.streamlit.app`) yang bisa dibuka tanpa instalasi saat *User Interview* atau dicantumkan di Portofolio:

1. Buka [https://share.streamlit.io](https://share.streamlit.io) dan login menggunakan akun **GitHub**-mu.
2. Klik tombol **"Create app"** (atau **"New app"**) di pojok kanan atas.
3. Isi formulir *deployment*:
   - **Repository:** `<USERNAME_GITHUB>/sanf-rmis-dashboard-mvs`
   - **Branch:** `main`
   - **Main file path:** `streamlit_app.py` *(sudah otomatis terdeteksi di root!)*
   - **App URL (opsional):** sesuaikan subdomain, misalnya `sanf-rmis-mvs-adhiya`
4. Klik **"Deploy!"**.
5. Tunggu sekitar 45–60 detik. Aplikasi **SANF RMIS MVS `v1.0.0`** akan langsung *live* dengan tema korporat terang yang konsisten di semua perangkat!
