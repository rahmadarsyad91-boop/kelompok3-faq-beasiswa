# Kelompok 5 — Ekstraksi Ringkasan Catatan Harian Magang / Kerja Paruh Waktu

Purwarupa **Sprint 1 (Core Logic)** untuk mata kuliah **Kecerdasan Buatan Praktis (MK230)**.  
Fokus Sprint 1 adalah membangun modul otak sistem (`core.py`) yang terpisah dari antarmuka pengguna (UI), menjaga kerahasiaan kredensial API melalui `.env` + `.gitignore`, serta memvalidasi keluaran JSON dari LLM langsung di terminal.

## Struktur Proyek

```text
.
├── core.py            # Modul inti: SYSTEM_PROMPT, pemanggilan API LLM, dekode & validasi JSON
├── app.py             # Placeholder UI Streamlit (ditunda ke Sprint 2)
├── requirements.txt   # Dependensi inti (python-dotenv, requests)
├── .env.example       # Template variabel lingkungan (tanpa API key asli)
├── .gitignore         # Melindungi .env, venv/, dan cache Python dari Git
├── catatan_uji.md     # Template pencatatan kasus uji U1-U3, Kanban, & DoD Sprint 1
└── README.md          # Panduan instalasi dan pengujian terminal
```

## Prasyarat

- Python 3.10+
- Git
- Kunci API Google Gemini (`GEMINI_API_KEY`) yang disimpan secara lokal di `.env`

## Panduan Instalasi & Menjalankan di Terminal

1. **Clone repositori tim**
   ```bash
   git clone https://github.com/rahmadarsyad91-boop/kelompok5-catatan-harian-magang.git
   cd kelompok5-catatan-harian-magang
   ```

2. **Buat dan aktifkan virtual environment (`venv`)**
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

3. **Instal dependensi inti**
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
   > **Penting:** Jangan pernah meng-commit `.env`, menuliskan kunci API di `README.md`, atau menampilkannya di tangkapan layar.

5. **Jalankan modul inti melalui terminal**
   ```bash
   python core.py
   ```

## Kontrak Fungsi Modular

Untuk kebutuhan integrasi di Sprint 2, `core.py` menyediakan fungsi:

```python
from core import ekstrak_catatan_harian

hasil = ekstrak_catatan_harian("Hari ini membuat halaman login, namun terhambat error CORS. Besok lanjut integrasi API.")
```

Keluaran fungsi berupa `dict` Python dengan 4 kunci wajib sesuai skema proposal Kelompok 5:
- `aktivitas_utama`
- `hambatan_ditemui`
- `rencana_berikutnya`
- `perlu_bantuan_pembimbing` (`"Ya"`, `"Tidak"`, atau `"Tidak Diketahui"`)

## Skenario Uji Terminal (U1–U3)

Jalankan `python core.py` dan uji minimal tiga skenario berikut, lalu catat hasilnya di [catatan_uji.md](catatan_uji.md) dan Lembar Kerja Sprint 1:

1. **U1 (Normal):**  
   `"Hari ini saya mengerjakan perancangan tabel database pengguna dan menguji endpoint login. Saya mengalami kendala koneksi database staging yang sering putus sehingga butuh arahan pembimbing teknis. Besok saya berencana melanjutkan endpoint registrasi."`
2. **U2 (Parsial):**  
   `"Hari ini saya merapikan dokumentasi API di Postman dan mengikuti rapat sinkronisasi mingguan tim."`
3. **U3 (Ekstrem/Ambigu):**  
   `"Hadir."`
