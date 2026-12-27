# Papan Kanban Sprint 2 — Kelompok 3

**Proyek:** Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa  
**Repositori:** https://github.com/rahmadarsyad91-boop/kelompok3-faq-beasiswa  
**Aturan Kanban:** Alur kerja melewati `Backlog -> To Do -> In Progress -> Review -> Done`. Kartu hanya dipindahkan ke **Done** setelah bukti verifikasi Definition of Done (DoD) lengkap.

---

## Ringkasan Papan Sprint 2 (5 Kolom — 10 Kartu)

| Backlog | To Do | In Progress | Review | Done |
| :--- | :--- | :--- | :--- | :--- |
| *(Kosong — semua kartu Sprint 2 sudah selesai)* | *(Kosong)* | *(Kosong)* | *(Kosong)* | **S2-K1.** Verifikasi prasyarat Sprint 1 (`.env` aman, `core.py` utuh, U1–U3 lulus ulang)<br>**S2-K2.** Perbarui `requirements.txt` (`streamlit`) & instal di `.venv`<br>**S2-K3.** Bangun `app.py` mengimpor `triase_pertanyaan_beasiswa` dari `core.py` (tanpa duplikasi prompt/API/stub)<br>**S2-K4.** Rancang *layout* minimal (*title*, *caption*, *sidebar*, `on_click`, `st.text_area`, `Periksa Pertanyaan`)<br>**S2-K5.** Uji *empty state* (`T-1`) & peringatan input kosong (`T-2`) di browser lulus<br>**S2-K6.** Implementasi *rendering* ramah awam & peringatan HITL<br>**S2-K7.** Implementasi `st.spinner`, `st.session_state`, `st.warning`, & `st.error`<br>**S2-K8.** Verifikasi `T-3` (U1), `T-4` (U2/U3), & `T-5` (putus koneksi) di browser lulus<br>**S2-K9.** Perbarui `README.md`, `KANBAN.md`, & `catatan_uji.md` tanpa API key<br>**S2-K10.** Audit *peer review* (Tabel 10.5), checklist DoD Sprint 2, & kesiapan demo 5 menit selesai |

---

## Detail 10 Kartu Kerja Sprint 2

| ID | Kartu Kerja | Bidang | Status Kolom | Bukti Verifikasi / Tindak Lanjut |
| :--- | :--- | :--- | :--- | :--- |
| **S2-K1** | Verifikasi gerbang prasyarat Sprint 1 (`.env` aman, `core.py` utuh, 4 kunci JSON terkunci) | Quality | **Done** | `git ls-files` & `git log -- .env` bersih; `core.py` tidak diubah; uji ulang U1–U3 via `core.triase_pertanyaan_beasiswa` lulus 3/3. |
| **S2-K2** | Perbarui `requirements.txt` dengan menambahkan `streamlit` | Integration | **Done** | `python-dotenv 1.2.5`, `requests 2.34.2`, dan `streamlit 1.69.0` terinstal di `.venv` dan lulus uji impor. |
| **S2-K3** | Integrasi `app.py` → `core.py` tanpa duplikasi `SYSTEM_PROMPT`, HTTP API, atau *stub* | Integration | **Done** | `app.py` mengimpor `from core import triase_pertanyaan_beasiswa`; terverifikasi via pemeriksaan AST. |
| **S2-K4** | Rancang *layout* minimal ramah pengguna non-TI (Kelompok 3) | Business / UI | **Done** | Judul, *caption*, *sidebar* petunjuk, tombol `Isi contoh pertanyaan` (`on_click`), `st.text_area`, dan tombol utama `Periksa Pertanyaan` tampil rapi. |
| **S2-K5** | Uji *empty state* (`T-1`) dan peringatan input kosong (`T-2`) di browser | Quality | **Done** | `T-1` render bersih (0 console error); `T-2` memunculkan `st.warning` kuning tanpa *crash*/*traceback*. |
| **S2-K6** | Implementasi *rendering* ramah awam & peringatan HITL khusus Kelompok 3 | Business / UI | **Done** | Terverifikasi di `T-3` (U1 tanpa HITL, JSON di *expander*) dan `T-4` (U2 eskalasi `Ya` + HITL; U3 `Luar Cakupan`/`Tidak Diketahui` + HITL). |
| **S2-K7** | Penanganan *state* UI (`st.spinner`, `st.session_state`, `st.warning`, `st.error` ramah) | Integration | **Done** | `hasil_terakhir` tersimpan di `st.session_state`; tidak ditemukan *double-submit glitch* saat uji browser. |
| **S2-K8** | Verifikasi `T-3`, `T-4`, dan `T-5` di browser dengan `.env` aktif | Quality | **Done** | `T-3` (U1), `T-4` (U2, U3), dan `T-5` (uji manual putus koneksi → `st.error` ramah tanpa *traceback*) seluruhnya **Lulus**. |
| **S2-K9** | Perbarui dokumentasi `README.md`, `KANBAN.md`, & `catatan_uji.md` | Business | **Done** | `README.md` memuat panduan `streamlit run app.py`, struktur modul, skenario `T-1`–`T-5`, dan alur demo 5 menit tanpa API key. |
| **S2-K10** | Sesi *peer review* internal (30–45 menit), Tabel 10.5, tanda tangan DoD, & demo 5 menit | Quality | **Done** | 8 poin audit Tabel 10.5 terkonfirmasi aman, `U1`–`U3` & `T-1`–`T-5` lulus, alur demo 5 menit dan paket pengumpulan Sprint 2 siap. |

---

## Panduan Demo Mentoring Sprint 2 (5 Menit)

1. **Uji singkat terminal:** `.\.venv\Scripts\python.exe core.py` (membuktikan DoD Sprint 1 tetap hijau).
2. **Input normal di browser:** Jalankan `.\.venv\Scripts\streamlit.exe run app.py`, klik **Isi contoh pertanyaan**, lalu **Periksa Pertanyaan** (tunjukkan metrik ramah awam & expander JSON).
3. **Input kosong di browser:** Kosongkan kotak teks lalu klik **Periksa Pertanyaan** (tunjukkan `st.warning` tanpa *crash*).
4. **Simulasi error koneksi:** Putuskan internet sementara lalu klik **Periksa Pertanyaan** (tunjukkan `st.error` ramah tanpa *traceback*).

---

## Arsip Sprint 1 (K1–K10 — Done)

Seluruh 10 kartu Sprint 1 telah berstatus **Done** dan disahkan pada 07 Desember 2026:
- **K1** Repositori GitHub aktif (`kelompok3-faq-beasiswa`) — Done
- **K2** Konfigurasi `.gitignore` dan `.env.example` tanpa API key — Done
- **K3** Verifikasi `.env` tidak masuk riwayat commit Git — Done
- **K4** Setup `.venv` dan `requirements.txt` inti — Done
- **K5** `core.py` terpisah dari UI (`triase_pertanyaan_beasiswa`) — Done
- **K6** CLI dibungkus `if __name__ == "__main__":` — Done
- **K7** `SYSTEM_PROMPT` Kelompok 3 & guardrails tertanam — Done
- **K8** Pemanggilan Gemini REST API nyata + `timeout=20` + validasi 4 kunci — Done
- **K9** 3 kasus uji terminal (`U1`–`U3`) lulus & tercatat — Done
- **K10** `README.md`, `KANBAN.md`, & panduan demo 3–5 menit selesai — Done
