# Papan Kanban Sprint 1 — Kelompok 3

**Proyek:** Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa  
**Repositori:** https://github.com/rahmadarsyad91-boop/kelompok5-catatan-harian-magang  
**Aturan Kanban:** Alur kerja melewati `Backlog -> To Do -> In Progress -> Review -> Done`. Kartu hanya dipindahkan ke **Done** setelah bukti verifikasi Definition of Done (DoD) terpenuhi.

---

## Ringkasan Papan (5 Kolom)

| Backlog | To Do | In Progress | Review | Done |
| :--- | :--- | :--- | :--- | :--- |
| *(Kosong — semua kartu Sprint 1 sudah dialokasikan)* | *(Kosong)* | **K1.** Anggota tim lain melakukan `git clone` / `git pull` & sinkronisasi | *(Kosong)* | **K2.** `.gitignore` & `.env.example` aman tanpa API key<br>**K3.** `.env` lokal tidak masuk riwayat commit Git<br>**K4.** `.venv` & `requirements.txt` terpasang bersih<br>**K5.** `core.py` terpisah dari UI + kontrak `triase_pertanyaan_beasiswa`<br>**K6.** CLI dibungkus dalam `if __name__ == "__main__":`<br>**K7.** `SYSTEM_PROMPT` Kelompok 3 tertanam lengkap<br>**K8.** API Gemini nyata + `timeout=20` + `json.loads` + validasi 4 kunci<br>**K9.** 3 kasus uji terminal (`U1`–`U3`) lulus & tercatat<br>**K10.** `README.md`, Kanban, & panduan demo mentoring 3–5 menit siap |

---

## Detail 10 Kartu Kerja Sprint 1

| ID | Kartu Kerja | Bidang | Status Kolom | Bukti Verifikasi |
| :--- | :--- | :--- | :--- | :--- |
| **K1** | Repositori GitHub aktif & seluruh anggota melakukan `git clone` / `git pull` | Integration | **In Progress** | Repo aktif di GitHub; menunggu seluruh anggota tim selesai `git clone` / `git pull` / `push` kontribusi masing-masing. |
| **K2** | Konfigurasi `.gitignore` dan `.env.example` tanpa API key asli | Integration | **Done** | Berkas `.gitignore` & `.env.example` ada di repo tanpa kunci rahasia. |
| **K3** | Verifikasi `.env` tetap lokal dan tidak masuk riwayat commit Git | Quality | **Done** | `git ls-files` & `git status` tidak menampilkan `.env`. |
| **K4** | Setup `.venv` dan catat dependensi inti di `requirements.txt` | Integration | **Done** | `python-dotenv` dan `requests` terinstal di `.venv` (tanpa library UI). |
| **K5** | Rancang `core.py` terpisah dari UI (`triase_pertanyaan_beasiswa`) | Business / Integration | **Done** | Tidak ada impor `streamlit`; fungsi mengembalikan `dict[str, str]`. |
| **K6** | Bungkus pengujian CLI di blok `if __name__ == "__main__":` | Integration | **Done** | Fungsi `_run_cli()` hanya berjalan saat `core.py` dieksekusi langsung. |
| **K7** | Tanamkan `SYSTEM_PROMPT` Kelompok 3 & guardrails anti-karangan | Prompt | **Done** | Persona FAQ Beasiswa, aturan `"Luar Cakupan"`, anti-karangan kelulusan / `"Tidak Diketahui"` tertanam di `core.py`. |
| **K8** | Pemanggilan API LLM nyata dengan `timeout` + `json.loads` + validasi 4 kunci | Integration / Quality | **Done** | Gemini REST API dengan `timeout=20`, fallback model otomatis, dan 6/6 unit test lulus. |
| **K9** | Jalankan 3 kasus uji terminal (`U1`–`U3`) dan catat hasilnya | Quality | **Done** | Hasil aktual U1, U2, U3 valid dan tercatat di `catatan_uji.md` serta PDF Lembar Tugas. |
| **K10** | Dokumentasi `README.md`, pemutakhiran Kanban, & persiapan demo mentoring | Business / Quality | **Done** | `README.md` & `KANBAN.md` lengkap; alur demo 3–5 menit siap dijalankan. |

---

## Panduan Demo Mentoring Singkat (3–5 Menit)

Saat sesi mentoring bersama Dosen/Asisten, jalankan 4 langkah berikut di terminal:
1. Masuk ke folder proyek dan jalankan modul inti:
   ```powershell
   .\.venv\Scripts\python.exe core.py
   ```
2. Uji **U1 (Normal)** untuk menunjukkan pertanyaan *Dalam Cakupan*:
   `Apa saja syarat berkas pendaftaran beasiswa semester ini dan kapan jadwal penutupan unggah dokumen?`
3. Uji **U3 (Ekstrem/Ambigu)** untuk menunjukkan guardrail `"Luar Cakupan"` & `"Tidak Diketahui"`:
   `Tolong bantu.`
4. Tunjukkan keamanan rahasia dengan memeriksa status Git (`.env` tidak muncul):
   ```powershell
   git status
   ```
