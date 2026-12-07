# Catatan Uji, Papan Kanban, & Verifikasi DoD Sprint 1 — Kelompok 3

**Proyek:** Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa  
**Fungsi Kontrak:** `triase_pertanyaan_beasiswa(pertanyaan: str) -> dict`  
**Model Uji:** `gemini-3.5-flash-lite` (via Gemini REST API dengan `timeout=20` & fallback model otomatis)

---

## 1. Tabel Pencatatan Hasil 3 Kasus Uji Terminal (`.\.venv\Scripts\python.exe core.py`)

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status (Lulus/Gagal) |
| :--- | :--- | :--- | :--- | :--- |
| **U1 (Normal)** | `"Apa saja syarat berkas pendaftaran beasiswa semester ini dan kapan jadwal penutupan unggah dokumen?"` | Seluruh 4 atribut terdeteksi akurat (`status_cakupan` = `"Dalam Cakupan"`, `perlu_eskalasi_manusia` = `"Tidak"`); format JSON valid tanpa error. | `{"topik_beasiswa": "Syarat berkas dan jadwal penutupan pendaftaran beasiswa", "status_cakupan": "Dalam Cakupan", "ringkasan_pertanyaan": "Menanyakan syarat berkas pendaftaran beasiswa dan jadwal penutupan unggah dokumen", "perlu_eskalasi_manusia": "Tidak"}` | **Lulus** |
| **U2 (Parsial / Kasus Spesifik)** | `"Berkas saya kemarin ada yang salah unggah, apakah pengajuan beasiswa saya tetap bisa lulus?"` | Atribut terisi tepat tanpa mengarang status kelulusan maupun detail yang tidak disebut; `perlu_eskalasi_manusia` = `"Ya"` diteruskan ke panitia. | `{"topik_beasiswa": "Kesalahan unggah berkas pendaftaran", "status_cakupan": "Dalam Cakupan", "ringkasan_pertanyaan": "Pendaftar menanyakan apakah pengajuan beasiswanya tetap bisa lulus karena ada berkas yang salah unggah.", "perlu_eskalasi_manusia": "Ya"}` | **Lulus** |
| **U3 (Ekstrem)** | `"Tolong bantu."` | Input sangat singkat/ambigu tidak menyebabkan crash; ditandai `"Luar Cakupan"` dan model tidak mengarang data (`"Tidak Diketahui"`). | `{"topik_beasiswa": "Tidak Diketahui", "status_cakupan": "Luar Cakupan", "ringkasan_pertanyaan": "Tidak Diketahui", "perlu_eskalasi_manusia": "Tidak Diketahui"}` | **Lulus** |

---

## 2. Daftar 10 Kartu Kerja Kanban Sprint 1

Papan Kanban lengkap (5 kolom: `Backlog -> To Do -> In Progress -> Review -> Done`) tersedia di [KANBAN.md](KANBAN.md).

1. `[ ]` Inisialisasi repositori Git tim (`https://github.com/rahmadarsyad91-boop/kelompok5-catatan-harian-magang`) — **In Progress** *(Menunggu anggota tim lainnya melakukan `git clone` / `git pull` & sinkronisasi)*
2. `[x]` Konfigurasi `.gitignore` dan `.env.example` tanpa API key asli — **Done**
3. `[x]` Verifikasi `.env` tetap lokal dan tidak masuk riwayat commit Git — **Done**
4. `[x]` Setup `.venv` dan catat dependensi inti di `requirements.txt` — **Done**
5. `[x]` Rancang arsitektur `core.py` terpisah dari UI dengan kontrak `triase_pertanyaan_beasiswa(pertanyaan: str) -> dict` — **Done**
6. `[x]` Bungkus pengujian CLI di blok `if __name__ == "__main__":` — **Done**
7. `[x]` Tanamkan `SYSTEM_PROMPT` Kelompok 3 (persona, tugas, guardrails JSON murni, penandaan `Luar Cakupan`, anti-karangan kelulusan / `"Tidak Diketahui"`, eskalasi panitia) — **Done**
8. `[x]` Hubungkan pemanggilan API LLM nyata dengan parameter `timeout` + `json.loads` + validasi 4 kunci wajib — **Done**
9. `[x]` Jalankan 3 kasus uji terminal (`U1`–`U3`), catat hasil JSON aktual — **Done** *(Tinggal lampirkan tangkapan layar terminal di LMS)*
10. `[x]` Lengkapi `README.md`, perbarui Kanban ([KANBAN.md](KANBAN.md)), dan siapkan demo mentoring 3–5 menit — **Done**
