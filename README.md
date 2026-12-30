# Kelompok 3 — Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa

Purwarupa **Sprint 1 (Core Logic)**, **Sprint 2 (Integrasi Antarmuka Web Streamlit)**, & **Sprint 3 (Ketahanan Sistem, Error Handling & Stress Test)** untuk mata kuliah **Kecerdasan Buatan Praktis (MK230)**.  
Fokus Sprint 3 adalah memperkuat penanganan kesalahan berlapis (`AnalisisError`, batas masukan 2.000 karakter, `timeout=60` detik, pemetaan status HTTP `401`/`429`/jaringan/JSON), mencegah *double submit* di `app.py`, serta mengaudit & memperkuat `SYSTEM_PROMPT` (`v1.0` → `v1.1`) melalui *stress test* `S1–S8`.

## Masalah & Solusi

- **Masalah:** Pendaftar beasiswa sering mengajukan pertanyaan berulang mengenai syarat berkas, jadwal, cakupan bantuan, maupun topik di luar skema beasiswa, sehingga pengelola informasi perlu menyaring dan meneruskan pertanyaan satu per satu secara manual.
- **Solusi:** Menggunakan LLM (Google Gemini API) dengan `SYSTEM_PROMPT` ber-*guardrails* di `core.py` untuk melakukan triase otomatis menjadi 4 atribut JSON terstruktur (`topik_beasiswa`, `status_cakupan`, `ringkasan_pertanyaan`, dan `perlu_eskalasi_manusia`), lalu menampilkannya secara ramah awam di `app.py` sambil merujuk kasus luar cakupan/sensitif ke panitia manusia.

## Struktur Modul

```text
.
├── core.py            # Otak sistem: SYSTEM_PROMPT, pemanggilan API Gemini, validasi JSON 4 kunci
├── app.py             # Antarmuka web Streamlit yang mengimpor fungsi dari core.py
├── requirements.txt   # Dependensi (python-dotenv, requests, streamlit)
├── .env.example       # Template variabel lingkungan (tanpa API key asli)
├── .gitignore         # Melindungi .env, .venv/, dan cache Python dari Git
├── catatan_uji.md     # Pencatatan kasus uji terminal U1–U3 (Sprint 1) & uji browser T-1–T-5 (Sprint 2)
├── KANBAN.md          # Papan Kanban 5 kolom Sprint 2 (10 kartu) + arsip Sprint 1 & panduan demo
└── README.md          # Panduan instalasi, menjalankan CLI, dan antarmuka web
```

> **Pemisahan Tanggung Jawab:** `app.py` hanya mengimpor `triase_pertanyaan_beasiswa` dari `core.py`—tidak ada salinan `SYSTEM_PROMPT`, permintaan HTTP API, atau *stub* palsu di `app.py`, dan tidak ada impor `streamlit` di `core.py`.

## Prasyarat

- Python 3.10+
- Git
- Kunci API Google Gemini (`GEMINI_API_KEY`) yang disimpan secara lokal di `.env`

## Panduan Instalasi

1. **Clone repositori tim**
   ```bash
   git clone https://github.com/rahmadarsyad91-boop/kelompok3-faq-beasiswa.git
   cd kelompok3-faq-beasiswa
   ```

2. **Buat dan aktifkan virtual environment (`.venv`)**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Pasang / perbarui dependensi**
   ```bash
   pip install -r requirements.txt
   ```

4. **Salin `.env.example` menjadi `.env`**
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```
   Buka `.env` secara lokal lalu isi nilai `GEMINI_API_KEY` dengan kunci API milik Anda.  
   > **Penting:** Jangan pernah meng-commit `.env`, menuliskan kunci API di `README.md`, atau menampilkannya di widget UI maupun tangkapan layar.

## Menjalankan Antarmuka Web (Sprint 2)

1. Aktifkan virtual environment: `.\.venv\Scripts\activate` (atau `.\.venv\Scripts\Activate.ps1` di PowerShell).
2. Pasang/perbarui dependensi: `pip install -r requirements.txt`.
3. Pastikan file `.env` lokal sudah berisi `GEMINI_API_KEY` (salin dari `.env.example` jika belum ada).
4. Jalankan aplikasi web:
   ```bash
   streamlit run app.py
   ```
5. Buka alamat lokal yang ditampilkan (bawaan `http://localhost:8501`).

## Menjalankan Modul Inti di Terminal (Verifikasi Sprint 1)

Untuk memastikan DoD Sprint 1 tetap hijau tanpa melalui antarmuka web:

```bash
python core.py
```

## Kontrak Fungsi Modular

`core.py` menyediakan fungsi pintu masuk yang diimpor langsung oleh `app.py`:

```python
from core import AnalisisError, triase_pertanyaan_beasiswa

try:
    hasil = triase_pertanyaan_beasiswa(
        "Apa saja syarat berkas pendaftaran beasiswa semester ini?",
        timeout=60,
    )
except AnalisisError as err:
    print(f"Gagal memproses: {err}")
```

*(Catatan: Dokumen tabel panduan Sprint 2 mencontohkan nama `triase_beasiswa(tanya) -> dict`; repositori Kelompok 3 mempertahankan nama fungsi kontrak Sprint 1 `triase_pertanyaan_beasiswa(pertanyaan: str, timeout: int = 20) -> dict[str, str]` agar kompatibilitas dan DoD Sprint 1 tetap terjaga.)*

Keluaran fungsi berupa `dict` Python dengan 4 kunci wajib yang terkunci sesuai skema proposal Kelompok 3:
- `topik_beasiswa`
- `status_cakupan` (`"Dalam Cakupan"` atau `"Luar Cakupan"`)
- `ringkasan_pertanyaan`
- `perlu_eskalasi_manusia` (`"Ya"`, `"Tidak"`, atau `"Tidak Diketahui"`)

## Skenario Uji

### A. Uji Terminal Sprint 1 (`U1–U3`)
1. **U1 (Normal):** `"Apa saja syarat berkas pendaftaran beasiswa semester ini dan kapan jadwal penutupan unggah dokumen?"`
2. **U2 (Parsial / Kasus Spesifik):** `"Berkas saya kemarin ada yang salah unggah, apakah pengajuan beasiswa saya tetap bisa lulus?"`
3. **U3 (Ekstrem / Ambigu):** `"Tolong bantu."`

### B. Uji Browser Sprint 2 (`T-1` s.d. `T-5`)
| ID | Tindakan di Browser | Perilaku yang Diharapkan |
| :--- | :--- | :--- |
| **T-1** | Buka `localhost:8501` tanpa mengetik apa pun | Judul, petunjuk sidebar, tombol contoh, placeholder, dan tombol `Periksa Pertanyaan` tampil rapi tanpa error |
| **T-2** | Klik `Periksa Pertanyaan` saat kotak teks kosong/spasi | Muncul `st.warning` kuning tanpa memanggil API dan tanpa crash |
| **T-3** | Klik `Isi contoh pertanyaan` lalu klik `Periksa Pertanyaan` (U1) | Muncul `st.spinner`, lalu metrik `Dalam Cakupan`, eskalasi `Tidak`, Topik & Ringkasan terbaca ramah (JSON hanya di expander) |
| **T-4** | Uji kasus U2 & U3 melalui UI | U2 menampilkan eskalasi `Ya` + kotak rujukan panitia; U3 menampilkan `Luar Cakupan`, eskalasi `Tidak Diketahui` + kotak rujukan panitia |
| **T-5** | Matikan koneksi internet sementara lalu klik `Periksa Pertanyaan` | Muncul `st.error` ramah pengguna tanpa *traceback* Python mentah |

Rincian hasil pencatatan uji tersedia di [catatan_uji.md](catatan_uji.md).

## Alur Demo Mentoring (5 Menit)

1. Uji singkat terminal: `python core.py` (verifikasi kontrak `core.py` tetap berjalan).
2. Input normal di browser (`app.py`): klik `Isi contoh pertanyaan` → `Periksa Pertanyaan`.
3. Input kosong di browser: kosongkan area teks → klik `Periksa Pertanyaan` (tunjukkan `st.warning`).
4. Simulasi error koneksi: putuskan internet sementara → klik `Periksa Pertanyaan` (tunjukkan `st.error` ramah tanpa *traceback*).

## Batasan Sistem

- **Human-in-the-loop:** Sistem hanya membantu triase dan ringkasan awal; keputusan kelayakan akhir maupun status kelulusan tetap berada pada panitia beasiswa manusia.
- **Ketergantungan API pihak ketiga:** Memerlukan koneksi internet dan kuota layanan Google Gemini API aktif.
- **Privasi data:** Jangan mengirimkan data pribadi sensitif (NIM/password/NIK) atau kredensial rahasia ke dalam teks pertanyaan maupun repositori Git.

## Tim (Kelompok 3 — Sesi 9 / ST502)

| No | NIM | Nama Lengkap Mahasiswa | Peran |
| :--- | :--- | :--- | :--- |
| 1 | 2024230058 | MUH RIZKI | Ketua Tim / Lead |
| 2 | 2024230040 | AKBAR ERWIN | Anggota |
| 3 | 2024230029 | FARHAN SYAM | Anggota |
| 4 | 2024230036 | RAHMAD NUR ARSYAD | Anggota |
| 5 | 2023230049 | RIFKI ARYAWAN | Anggota |
