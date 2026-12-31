# Panduan Deploy & Update AURA RMIS ke GitHub + Streamlit Community Cloud

Seluruh kode platform **AURA RMIS (*Actionable Unified Risk Analytics*)**, tema futuristik *Cyber-FinTech HUD* (`.streamlit/config.toml`), *entrypoint* utama (`streamlit_app.py`), mesin unggah data CSV/Excel (`09_Working_PoC_Prototype/live_data_adapter.py`), `requirements.txt` (`streamlit==1.58.0`), `.gitignore`, dan *GitHub Actions CI* (`.github/workflows/ci.yml`) telah siap dan teruji (`8/8 pytest PASSED`, `0 errors` pada `qa_check.py`).

---

## 1. Perlindungan Otomatis File Pribadi (`.gitignore`)

File `.gitignore` menjaga agar **catatan persiapan wawancara pribadimu TIDAK ikut terpublikasi ke GitHub publik**:
- `08_User_Interview_Prep/` dan `08_User_Interview_Prep.zip` (**tetap utuh di laptopmu, diabaikan oleh Git**)
- `MASTER_PROMPT_SANF_ANTIGRAVITY.md`, `REVISION_REPORT.md`, dan `07_Presentation/backup_pre_employee_perspective/` (**diabaikan oleh Git**)
- Cache Python (`__pycache__/`, `.pytest_cache/`) dan biner SQLite lokal (`*.db`, otomatis dibangun ulang oleh *self-bootstrap* & GitHub Actions)

---

## 2. Perintah Update ke GitHub (`origin/main`)

Buka **PowerShell** di folder `c:\Users\HP\Downloads\SANF Study Case`, lalu jalankan:

```powershell
# 1. Periksa file yang berubah (pastikan 08_User_Interview_Prep tidak muncul)
git status

# 2. Simpan & kirim pembaruan AURA RMIS ke GitHub
git add .
git commit -m "feat(brand): rebrand platform to AURA RMIS (Actionable Unified Risk Analytics)"
git push
```

Setiap `git push` otomatis memicu pipeline **SANF RMIS MVS v1.0.0 CI & QA Gate** pada tab **Actions** di GitHub.

---

## 3. Mengganti Nama URL Subdomain Menjadi `aura-rmis.streamlit.app` & Mode Fullscreen

1. **Mengubah URL Aplikasi di Streamlit Community Cloud (10 Detik):**
   - Buka dashboard [https://share.streamlit.io](https://share.streamlit.io).
   - Klik ikon titik tiga **`⋮`** di sebelah aplikasimu → pilih **`Settings`** → buka menu **`General`**.
   - Pada kolom **Custom subdomain (App URL)**, ketik **`aura-rmis`** (atau **`aura-rmis-sanf`** jika sudah terpakai) → klik **`Save`**.
2. **Membuka Aplikasi Live Tanpa Top Bar (`Fullscreen Mode`):**  
   Gunakan akhiran **`?embed=true`** saat membuka atau membagikan tautan **AURA RMIS**:
   ```text
   https://aura-rmis.streamlit.app/?embed=true
   ```
   Dengan `?embed=true`, baik *top bar* internal maupun *outer bar* Streamlit Cloud tersembunyi sepenuhnya sehingga **AURA RMIS** tampil layaknya sistem komando perusahaan mandiri (*PIN Demo Login: `2026`*).
