"""Antarmuka web Streamlit (UI) Kelompok 3 — Sprint 2.

Domain: Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa.
Modul ini hanya menangani lapisan presentasi dan mengimpor logika inti
dari ``core.py`` tanpa menyalin ``SYSTEM_PROMPT`` maupun panggilan HTTP API.
"""

from __future__ import annotations

import streamlit as st

from core import triase_pertanyaan_beasiswa

st.set_page_config(page_title="FAQ Beasiswa AI - Kelompok 3", layout="centered")

st.title("Triase Pertanyaan FAQ Beasiswa")
st.caption(
    "Masukkan pertanyaan seputar beasiswa. Sistem mengidentifikasi topik, "
    "cakupan layanan, ringkasan, dan kebutuhan eskalasi ke panitia. "
    "Sistem tidak menentukan status kelulusan."
)

if "input_pertanyaan" not in st.session_state:
    st.session_state["input_pertanyaan"] = ""


def isi_contoh_pertanyaan() -> None:
    """Mengisi kotak input dengan contoh pertanyaan normal (kasus U1)."""
    st.session_state["input_pertanyaan"] = (
        "Apa saja syarat berkas pendaftaran beasiswa semester ini "
        "dan kapan jadwal penutupan unggah dokumen?"
    )


with st.sidebar:
    st.header("Petunjuk singkat")
    st.markdown(
        "- Satu pertanyaan per pemeriksaan\n"
        "- Hindari memasukkan data pribadi sensitif (NIM/password/NIK)\n"
        "- Status *Luar Cakupan* atau perlu eskalasi: wajib dirujuk ke panitia beasiswa"
    )
    st.button("Isi contoh pertanyaan", on_click=isi_contoh_pertanyaan)

pertanyaan = st.text_area(
    "Pertanyaan mahasiswa / pendaftar",
    height=130,
    placeholder="Contoh: Apa saja syarat berkas pendaftaran beasiswa semester ini?",
    key="input_pertanyaan",
)

if st.button("Periksa Pertanyaan", type="primary"):
    if not pertanyaan.strip():
        st.session_state.pop("hasil_terakhir", None)
        st.warning(
            "Pertanyaan tidak boleh kosong. Silakan isi teks pertanyaan terlebih dahulu."
        )
    else:
        with st.spinner("Memeriksa pertanyaan dengan AI... mohon tunggu."):
            try:
                hasil = triase_pertanyaan_beasiswa(pertanyaan)
                st.session_state["hasil_terakhir"] = hasil
            except Exception:
                st.session_state.pop("hasil_terakhir", None)
                st.error(
                    "Koneksi ke AI gagal atau respons tidak valid. Silakan coba lagi."
                )
                st.stop()

if "hasil_terakhir" in st.session_state:
    hasil = st.session_state["hasil_terakhir"]
    topik = hasil.get("topik_beasiswa", "-")
    cakupan = hasil.get("status_cakupan", "-")
    eskalasi = hasil.get("perlu_eskalasi_manusia", "-")
    ringkasan = hasil.get("ringkasan_pertanyaan", "-")

    st.subheader("Hasil Pemeriksaan")

    c1, c2 = st.columns(2)
    c1.metric("Status Cakupan", cakupan)
    c2.metric("Perlu Eskalasi Panitia", eskalasi)

    st.markdown(f"**Topik Beasiswa:** {topik}")
    st.markdown(f"**Ringkasan Pertanyaan:** {ringkasan}")

    cakupan_norm = str(cakupan).strip().lower()
    eskalasi_norm = str(eskalasi).strip().lower()

    if cakupan_norm == "luar cakupan" or eskalasi_norm in ("ya", "tidak diketahui"):
        st.info(
            "Perhatian (Human-in-the-Loop): Pertanyaan ini berada di luar cakupan "
            "atau memerlukan verifikasi lebih lanjut. Silakan rujuk langsung ke panitia beasiswa."
        )

    with st.expander("Lihat data teknis (JSON)"):
        st.json(hasil)
