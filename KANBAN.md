# Papan Kanban Sprint 3 — Kelompok 3

**Proyek:** Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa  
**Repositori:** https://github.com/rahmadarsyad91-boop/kelompok3-faq-beasiswa  
**Fokus Sprint 3 (Bab 11, Minggu 13–14):** Ketahanan Sistem, *Error Handling* Berlapis, Audit Prompt (`v1.0` → `v1.1`), & *Stress Test* (`S1–S8`).  
**Aturan Kanban:** Kartu hanya dipindahkan ke **Done** setelah bukti verifikasi lengkap dan teruji.

---

## Ringkasan Papan Sprint 3 (5 Kolom — 5 Kartu Kerja)

| Backlog | To Do | In Progress | Review | Done |
| :--- | :--- | :--- | :--- | :--- |
| *(Kosong — semua kartu Sprint 3 sudah selesai)* | *(Kosong)* | *(Kosong)* | *(Kosong)* | **S3-K1.** Audit `core.py` & `app.py` (`v1.0`) + penguatan *error handling* berlapis (`AnalisisError`, validasi 2000 karakter, `timeout=60`, mapping `401`/`429`/timeout/jaringan/JSON)<br>**S3-K2.** Integrasi `AnalisisError`, validasi 2000 karakter, & proteksi *double submit* (`sedang_memproses`) di `app.py`<br>**S3-K3.** Audit & penguatan `SYSTEM_PROMPT` (`v1.0` → `v1.1`) berbasis bukti uji `U1–U3`, `S3–S6`, & `S6b`<br>**S3-K4.** Verifikasi browser *end-to-end* `S1`, `S2`, `S6`, & `S8` lulus (0 error konsol) + `S7` terverifikasi unit test & `T-5`<br>**S3-K5.** Finalisasi dokumentasi, Lembar Tugas PDF Sprint 3, commit/push Git, & kesiapan masuk Sprint 4 |

---

## Detail 5 Kartu Kerja Sprint 3

| ID | Kartu Kerja | Bidang | Status Kolom | Bukti Verifikasi / Tindak Lanjut |
| :--- | :--- | :--- | :--- | :--- |
| **S3-K1** | Perkuat *error handling* berlapis di `core.py` (`AnalisisError`, batas 2000 karakter, `timeout=60`, CLI aman) | Integration / Quality | **Done** | 9/9 uji unit lulus (kosong, `>2000`, key kosong, HTTP `401` tanpa retry fallback, `429`, `Timeout`, `ConnectionError`, JSON rusak/kurang kunci); AST bebas `streamlit`. |
| **S3-K2** | Tangkap `AnalisisError`, validasi 2000 karakter, & proteksi *double submit* di `app.py` | Integration / UI | **Done** | `app.py` mengimpor `AnalisisError`, menampilkan penghitung karakter, memakai pola *two-phase rerun* `sedang_memproses` untuk `disabled=True` selama panggilan API, dan lulus `py_compile`. |
| **S3-K3** | Audit `SYSTEM_PROMPT` berbasis bukti (`v1.0` → `v1.1`) & uji regresi `U1–U3` + `S3–S6`/`S6b` | Prompt / Quality | **Done** | Baseline `v1.0` dan hasil `v1.1` tercatat di Tabel B `catatan_uji.md`; 8/8 kasus *live* (`U1–U3`, `S3–S6`, `S6b`) **Lulus**. |
| **S3-K4** | Uji browser *end-to-end* `S1`, `S2`, `S6`, `S7`, & `S8` | Quality | **Done** | `S1`, `S2`, `S6`, & `S8` lulus di Chrome (0 error konsol, tombol *disabled* terkonfirmasi); `S7` lulus 9/9 unit test + uji manual `T-5`. |
| **S3-K5** | Finalisasi dokumentasi, tanda tangan DoD Sprint 3, commit/push Git, & kesiapan Sprint 4 | Business / Quality | **Done** | Dokumentasi & PDF Lembar Tugas Sprint 3 selesai, `.env` aman tidak masuk Git, commit/push Sprint 3 selesai, siap lanjut ke Sprint 4 (*Cross-UAT* & *code freeze*). |

---

## Arsip Sprint 2 (`S2-K1`–`S2-K10` — Done)
Seluruh 10 kartu Sprint 2 (integrasi UI Streamlit, `requirements.txt`, *rendering* ramah awam, HITL, uji browser `T-1`–`T-5`, *peer review*, dan dokumentasi) selesai dan telah di-push pada commit `f81eb22`.

## Arsip Sprint 1 (`K1`–`K10` — Done)
Seluruh 10 kartu Sprint 1 (setup repositori, `.gitignore`/`.env.example`, `core.py` modular, `SYSTEM_PROMPT v1.0`, Gemini API, uji `U1–U3`, dan demo CLI) selesai dan disahkan pada 07 Desember 2026.
