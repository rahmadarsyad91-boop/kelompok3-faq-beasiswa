# Catatan Uji, Papan Kanban, & Verifikasi DoD Sprint 1 — Kelompok 5

**Proyek:** Ekstraksi Ringkasan Catatan Harian Magang / Kerja Paruh Waktu  
**Fungsi Kontrak:** `ekstrak_catatan_harian(catatan: str) -> dict`  
**Model Uji:** `gemini-3.5-flash` / `gemini-3.5-flash-lite` (via Gemini REST API dengan `timeout=20` & fallback model otomatis)

---

## 1. Tabel Pencatatan Hasil 3 Kasus Uji Terminal (`.\.venv\Scripts\python.exe core.py`)

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status (Lulus/Gagal) |
| :--- | :--- | :--- | :--- | :--- |
| **U1 (Normal)** | `"Hari ini saya mengerjakan perancangan tabel database pengguna dan menguji endpoint login. Saya mengalami kendala koneksi database staging yang sering putus sehingga butuh arahan pembimbing teknis. Besok saya berencana melanjutkan endpoint registrasi."` | Seluruh 4 atribut terdeteksi akurat (`aktivitas_utama`, `hambatan_ditemui`, `rencana_berikutnya`, `perlu_bantuan_pembimbing` = `"Ya"`); format JSON valid tanpa error. | `{"aktivitas_utama": "Mengerjakan perancangan tabel database pengguna dan menguji endpoint login", "hambatan_ditemui": "Koneksi database staging yang sering putus", "rencana_berikutnya": "Melanjutkan endpoint registrasi", "perlu_bantuan_pembimbing": "Ya"}` | **Lulus** |
| **U2 (Parsial)** | `"Hari ini saya merapikan dokumentasi API di Postman dan mengikuti rapat sinkronisasi mingguan tim."` | `aktivitas_utama` terisi tepat; atribut yang tidak disebut (`hambatan_ditemui`, `rencana_berikutnya`) diisi `"Tidak Diketahui"`. | `{"aktivitas_utama": "Merapikan dokumentasi API di Postman dan mengikuti rapat sinkronisasi mingguan tim", "hambatan_ditemui": "Tidak Diketahui", "rencana_berikutnya": "Tidak Diketahui", "perlu_bantuan_pembimbing": "Tidak"}` | **Lulus** |
| **U3 (Ekstrem)** | `"Hadir."` | Input sangat singkat/ambigu tidak menyebabkan crash; model tidak mengarang aktivitas, hambatan, maupun rencana (`"Tidak Diketahui"`). | `{"aktivitas_utama": "Hadir", "hambatan_ditemui": "Tidak Diketahui", "rencana_berikutnya": "Tidak Diketahui", "perlu_bantuan_pembimbing": "Tidak Diketahui"}` | **Lulus** |

---

## 2. Daftar 10 Kartu Kerja Kanban Sprint 1

1. `[x]` Inisialisasi repositori Git tim (`https://github.com/rahmadarsyad91-boop/kelompok5-catatan-harian-magang`) *(Anggota tim lain tinggal melakukan `git clone` / `git pull`)*
2. `[x]` Konfigurasi `.gitignore` dan `.env.example` tanpa API key asli *(Done — terverifikasi)*
3. `[x]` Verifikasi `.env` tetap lokal dan tidak masuk riwayat commit Git *(Done — `git status` tidak melacak `.env`)*
4. `[x]` Setup `.venv` dan catat dependensi inti di `requirements.txt` *(Done — `python-dotenv`, `requests` terinstal di `.venv`)*
5. `[x]` Rancang arsitektur `core.py` terpisah dari UI dengan kontrak `ekstrak_catatan_harian(catatan: str) -> dict` *(Done — tanpa impor Streamlit)*
6. `[x]` Bungkus pengujian CLI di blok `if __name__ == "__main__":` *(Done — `_run_cli()` terisolasi)*
7. `[x]` Tanamkan `SYSTEM_PROMPT` Kelompok 5 (persona, tugas, guardrails JSON murni, anti-karangan `"Tidak Diketahui"`, perlindungan data rahasia) *(Done)*
8. `[x]` Hubungkan pemanggilan API LLM nyata dengan parameter `timeout` + `json.loads` + validasi 4 kunci wajib *(Done — teruji via `verify_core.py` & API live)*
9. `[x]` Jalankan 3 kasus uji terminal (`U1`–`U3`), catat hasil JSON aktual *(Catatan: tinggal ambil tangkapan layar terminal di komputer Anda untuk lampiran pengumpulan)*
10. `[ ]` Lengkapi `README.md`, perbarui Kanban, dan siapkan demo mentoring 3–5 menit *(README.md selesai; siap demo terminal setelah push & isi lembar DoD)*
