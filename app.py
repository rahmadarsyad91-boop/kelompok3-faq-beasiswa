"""Antarmuka web Streamlit (UI) Kelompok 3 — Sprint 2–3.

Domain: Triase Pertanyaan & Kelayakan Dasar FAQ Beasiswa.
Modul ini hanya menangani lapisan presentasi dan mengimpor logika inti
dari ``core.py`` tanpa menyalin ``SYSTEM_PROMPT`` maupun panggilan HTTP API.
"""

from __future__ import annotations

import streamlit as st

from core import AnalisisError, MAX_INPUT_LENGTH, triase_pertanyaan_beasiswa

st.set_page_config(page_title="FAQ Beasiswa AI - Kelompok 3", layout="centered")

st.title("Triase Pertanyaan FAQ Beasiswa")
st.caption(
    "Masukkan pertanyaan seputar beasiswa. Sistem mengidentifikasi topik, "
    "cakupan layanan, ringkasan, dan kebutuhan eskalasi ke panitia. "
    "Sistem tidak menentukan status kelulusan."
)

if "input_pertanyaan" not in st.session_state:
    st.session_state["input_pertanyaan"] = ""
if "sedang_memproses" not in st.session_state:
    st.session_state["sedang_memproses"] = False


def isi_contoh_pertanyaan() -> None:
    """Mengisi kotak input dengan contoh pertanyaan normal (kasus U1)."""
    st.session_state["input_pertanyaan"] = (
        "Apa saja syarat berkas pendaftaran beasiswa semester ini "
        "dan kapan jadwal penutupan unggah dokumen?"
    )
    st.session_state.pop("pesan_warning", None)
    st.session_state.pop("pesan_error", None)


with st.sidebar:
    st.header("Petunjuk singkat")
    st.markdown(
        f"- Satu pertanyaan per pemeriksaan (maks. {MAX_INPUT_LENGTH} karakter)\n"
        "- Hindari memasukkan data pribadi sensitif (NIM/password/NIK)\n"
        "- Status *Luar Cakupan* atau perlu eskalasi: wajib dirujuk ke panitia beasiswa"
    )
    st.button(
        "Isi contoh pertanyaan",
        on_click=isi_contoh_pertanyaan,
        disabled=st.session_state["sedang_memproses"],
    )

pertanyaan = st.text_area(
    "Pertanyaan mahasiswa / pendaftar",
    height=130,
    placeholder="Contoh: Apa saja syarat berkas pendaftaran beasiswa semester ini?",
    key="input_pertanyaan",
    disabled=st.session_state["sedang_memproses"],
)
st.caption(f"Panjang teks: {len(pertanyaan)}/{MAX_INPUT_LENGTH} karakter")

tombol_periksa = st.button(
    "Periksa Pertanyaan",
    type="primary",
    disabled=st.session_state["sedang_memproses"],
)

if tombol_periksa:
    if not pertanyaan.strip():
        st.session_state.pop("hasil_terakhir", None)
        st.session_state.pop("pesan_error", None)
        st.session_state["pesan_warning"] = (
            "Pertanyaan tidak boleh kosong. Silakan isi teks pertanyaan terlebih dahulu."
        )
    elif len(pertanyaan) > MAX_INPUT_LENGTH:
        st.session_state.pop("hasil_terakhir", None)
        st.session_state.pop("pesan_error", None)
        st.session_state["pesan_warning"] = (
            f"Teks terlalu panjang. Ringkas maksimal {MAX_INPUT_LENGTH} karakter."
        )
    else:
        st.session_state.pop("hasil_terakhir", None)
        st.session_state.pop("pesan_warning", None)
        st.session_state.pop("pesan_error", None)
        st.session_state["pertanyaan_proses"] = pertanyaan
        st.session_state["sedang_memproses"] = True
        st.rerun()

if st.session_state["sedang_memproses"]:
    teks_proses = st.session_state.get("pertanyaan_proses", "")
    with st.spinner("Memeriksa pertanyaan dengan AI... mohon tunggu."):
        try:
            hasil = triase_pertanyaan_beasiswa(teks_proses)
            st.session_state["hasil_terakhir"] = hasil
        except AnalisisError as err:
            st.session_state["pesan_error"] = str(err)
        except Exception:
            st.session_state["pesan_error"] = (
                "Terjadi kendala tak terduga pada sistem. Silakan coba beberapa saat lagi."
            )
        finally:
            st.session_state["sedang_memproses"] = False
            st.session_state.pop("pertanyaan_proses", None)
    st.rerun()

if "pesan_warning" in st.session_state:
    st.warning(st.session_state["pesan_warning"])

if "pesan_error" in st.session_state:
    st.error(st.session_state["pesan_error"])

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
