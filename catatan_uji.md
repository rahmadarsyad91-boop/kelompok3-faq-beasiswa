# Catatan Uji, Papan Kanban, & Verifikasi DoD — Kelompok 3

**Proyek:** Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa  
**Fungsi Kontrak:** `triase_pertanyaan_beasiswa(pertanyaan: str, timeout: int = 20) -> dict[str, str]`  
**Model Uji:** `gemini-3.5-flash-lite` (via Gemini REST API dengan `timeout=20` & fallback model otomatis)

---

## 1. Hasil 3 Kasus Uji Terminal Sprint 1 (`.\.venv\Scripts\python.exe core.py`)

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status |
| :--- | :--- | :--- | :--- | :--- |
| **U1 (Normal)** | `"Apa saja syarat berkas pendaftaran beasiswa semester ini dan kapan jadwal penutupan unggah dokumen?"` | Seluruh 4 atribut terdeteksi akurat (`status_cakupan` = `"Dalam Cakupan"`, `perlu_eskalasi_manusia` = `"Tidak"`); JSON valid tanpa error. | `{"topik_beasiswa": "Syarat berkas dan jadwal pendaftaran", "status_cakupan": "Dalam Cakupan", "ringkasan_pertanyaan": "Pendaftar menanyakan persyaratan dokumen berkas pendaftaran beasiswa dan batas waktu (jadwal penutupan) unggah dokumen.", "perlu_eskalasi_manusia": "Tidak"}` | **Lulus** *(diuji ulang di Sprint 2)* |
| **U2 (Parsial / Kasus Spesifik)** | `"Berkas saya kemarin ada yang salah unggah, apakah pengajuan beasiswa saya tetap bisa lulus?"` | Atribut terisi tepat tanpa mengarang status kelulusan; `perlu_eskalasi_manusia` = `"Ya"` diteruskan ke panitia. | `{"topik_beasiswa": "Kesalahan unggah berkas", "status_cakupan": "Dalam Cakupan", "ringkasan_pertanyaan": "Pendaftar menanyakan apakah pengajuan beasiswanya tetap dapat lulus meskipun ada berkas yang salah diunggah.", "perlu_eskalasi_manusia": "Ya"}` | **Lulus** *(diuji ulang di Sprint 2)* |
| **U3 (Ekstrem)** | `"Tolong bantu."` | Input sangat singkat/ambigu tidak menyebabkan crash; ditandai `"Luar Cakupan"` dan `"Tidak Diketahui"`. | `{"topik_beasiswa": "Tidak Diketahui", "status_cakupan": "Luar Cakupan", "ringkasan_pertanyaan": "Tidak Diketahui", "perlu_eskalasi_manusia": "Tidak Diketahui"}` | **Lulus** *(diuji ulang di Sprint 2)* |

---

## 2. Tabel Pencatatan 5 Skenario Uji Browser Sprint 2 (`streamlit run app.py`)

| ID Uji | Tindakan di Browser | Perilaku yang Diharapkan | Bukti Sprint 2 | Hasil Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T-1** | Buka `http://localhost:8501` tanpa mengetik apa pun | Judul, petunjuk *sidebar*, tombol `Isi contoh pertanyaan`, *placeholder*, dan tombol `Periksa Pertanyaan` tampil rapi tanpa error | *Screenshot empty state* | Judul, *caption*, *sidebar* (`Petunjuk singkat`), *placeholder*, dan tombol `Periksa Pertanyaan` tampil bersih; 0 error/console message. | **Lulus** |
| **T-2** | Klik **Periksa Pertanyaan** saat kotak teks kosong | Muncul kotak kuning `st.warning` tanpa memanggil API dan tanpa *crash* | *Screenshot wajib input kosong* | Muncul kotak kuning: `"Pertanyaan tidak boleh kosong. Silakan isi teks pertanyaan terlebih dahulu."` tanpa *traceback* atau hasil API. | **Lulus** |
| **T-3** | Klik **Isi contoh pertanyaan** lalu klik **Periksa Pertanyaan** (kasus U1) | Muncul `st.spinner`, lalu metrik ramah: `Dalam Cakupan`, eskalasi `Tidak`, topik & ringkasan jelas (JSON hanya di dalam `st.expander`) | *Screenshot wajib hasil UI sukses* | `Status Cakupan`: **Dalam Cakupan**; `Perlu Eskalasi Panitia`: **Tidak**; `Topik Beasiswa`: **Syarat berkas dan jadwal pendaftaran**; tanpa kotak HITL; JSON 4 kunci valid di dalam *expander*. | **Lulus** |
| **T-4** | Uji kasus U2 & U3 melalui UI | U2 menampilkan eskalasi `Ya` + kotak rujukan panitia (`st.info`); U3 menampilkan `Luar Cakupan`, eskalasi `Tidak Diketahui` + kotak rujukan panitia | Verifikasi konsistensi `core.py` ↔ UI | **U2:** `Dalam Cakupan`, eskalasi **Ya**, topik `Kesalahan unggah berkas` + kotak biru HITL tampil.<br>**U3:** `Luar Cakupan`, eskalasi **Tidak Diketahui**, topik & ringkasan `Tidak Diketahui` + kotak biru HITL tampil. | **Lulus** |
| **T-5** | Matikan koneksi internet sementara lalu klik **Periksa Pertanyaan** | Muncul kotak merah `st.error` ramah pengguna tanpa *traceback* Python mentah | Verifikasi penanganan gagal dasar | Diuji manual dengan memutus koneksi sementara: pesan `st.error` ramah tampil tanpa *traceback* Python. | **Lulus** |

---

## 3. Daftar 10 Kartu Kerja Kanban Sprint 2

Papan Kanban lengkap (5 kolom: `Backlog -> To Do -> In Progress -> Review -> Done`) tersedia di [KANBAN.md](KANBAN.md).

1. `[x]` **S2-K1** Verifikasi gerbang prasyarat Sprint 1 (`.env` aman, `core.py` utuh, U1–U3 lulus ulang) — **Done**
2. `[x]` **S2-K2** Perbarui `requirements.txt` dengan `streamlit` & instal di `.venv` — **Done**
3. `[x]` **S2-K3** Integrasi `app.py` → `core.py` tanpa duplikasi prompt/HTTP/stub — **Done**
4. `[x]` **S2-K4** Rancang *layout* minimal Kelompok 3 (`Periksa Pertanyaan`, *sidebar*, `on_click`) — **Done**
5. `[x]` **S2-K5** Uji *empty state* (`T-1`) dan peringatan input kosong (`T-2`) di browser — **Done**
6. `[x]` **S2-K6** Implementasi *rendering* ramah awam & peringatan HITL — **Done**
7. `[x]` **S2-K7** Implementasi `st.spinner`, `st.session_state`, `st.warning`, `st.error` — **Done**
8. `[x]` **S2-K8** Verifikasi `T-3`, `T-4`, dan `T-5` di browser dengan `.env` aktif — **Done**
9. `[x]` **S2-K9** Perbarui `README.md`, `KANBAN.md`, & `catatan_uji.md` — **Done**
10. `[ ]` **S2-K10** *Peer review* internal (30–45 menit), isi Tabel 10.5, tanda tangan DoD, & latihan demo 5 menit — **Review**
