from datetime import date, timedelta
import streamlit as st
from logika import (
    DAFTAR_MATKUL,
    TugasIndividu,
    TugasKelompok,
    validasi_input_tugas,
    hitung_statistik_tugas,
    filter_tugas,
    hitung_tugas_selesai_rekursif,
)

st.set_page_config(
    page_title="TaskFlow - Sistem Pengelolaan Tugas & Deadline Mahasiswa",
    page_icon=":material/check_circle:",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --bg: #080d1a;
        --panel: rgba(17, 27, 48, 0.82);
        --panel-strong: #111b30;
        --border: rgba(140, 174, 255, 0.14);
        --text: #eef4ff;
        --muted: #98a8c7;
        --cyan: #66e3ff;
        --violet: #9c87ff;
        --green: #56d9a0;
    }

    .stApp {
        background:
            radial-gradient(circle at 85% 8%, rgba(89, 117, 255, 0.16), transparent 22rem),
            radial-gradient(circle at 10% 28%, rgba(70, 221, 255, 0.08), transparent 20rem),
            var(--bg);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1180px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, p, label, span {
        color: var(--text);
    }

    .hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1.5rem;
        margin-bottom: 1.2rem;
        padding: 1.4rem 1.5rem;
        border: 1px solid var(--border);
        border-radius: 22px;
        background: linear-gradient(135deg, rgba(20, 32, 56, 0.96), rgba(12, 19, 35, 0.82));
        box-shadow: 0 18px 50px rgba(0, 0, 0, 0.22);
        overflow: hidden;
        position: relative;
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 180px;
        height: 180px;
        right: -70px;
        top: -110px;
        border-radius: 50%;
        border: 1px solid rgba(102, 227, 255, 0.24);
        box-shadow: 0 0 40px rgba(102, 227, 255, 0.08);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 0.85rem;
    }

    .brand-mark {
        width: 48px;
        height: 48px;
        display: grid;
        place-items: center;
        border-radius: 15px;
        background: linear-gradient(135deg, var(--cyan), var(--violet));
        color: #07101f;
        font-size: 1.35rem;
        font-weight: 900;
        box-shadow: 0 10px 30px rgba(102, 227, 255, 0.18);
    }

    .hero h1 {
        margin: 0;
        font-size: 1.65rem;
        letter-spacing: -0.03em;
    }

    .hero p {
        margin: 0.25rem 0 0;
        color: var(--muted);
        font-size: 0.92rem;
    }

    .status-chip {
        border: 1px solid rgba(86, 217, 160, 0.22);
        background: rgba(86, 217, 160, 0.08);
        color: #98ecc8;
        border-radius: 999px;
        padding: 0.48rem 0.75rem;
        font-size: 0.78rem;
        font-weight: 700;
        white-space: nowrap;
    }

    .metric-card {
        min-height: 118px;
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 1rem 1.1rem;
        background: var(--panel);
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.16);
    }

    .metric-label {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }

    .metric-value {
        margin-top: 0.55rem;
        color: var(--text);
        font-size: 1.55rem;
        line-height: 1.15;
        font-weight: 800;
    }

    .metric-accent {
        width: 38px;
        height: 3px;
        margin-top: 0.8rem;
        border-radius: 999px;
        background: linear-gradient(90deg, var(--cyan), var(--violet));
    }

    [data-testid="stExpander"] {
        border: 1px solid var(--border);
        border-radius: 14px;
        background: rgba(17, 27, 48, 0.68);
    }

    [data-testid="stExpander"] summary {
        color: var(--text);
    }

    [data-testid="stForm"],
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--border) !important;
        border-radius: 18px;
        background: var(--panel);
        box-shadow: 0 14px 40px rgba(0, 0, 0, 0.14);
    }

    [data-testid="stForm"] {
        padding: 1.15rem;
    }

    .section-heading {
        margin: 0.25rem 0 0.8rem;
        padding-bottom: 0.65rem;
        border-bottom: 1px solid var(--border);
        font-size: 1.12rem;
        font-weight: 800;
    }

    .stTextInput input,
    .stDateInput input,
    [data-baseweb="select"] > div {
        background: #0b1426 !important;
        border-color: var(--border) !important;
        color: var(--text) !important;
        border-radius: 10px !important;
    }

    .stButton > button,
    .stFormSubmitButton > button {
        border: 1px solid rgba(102, 227, 255, 0.28);
        border-radius: 10px;
        background: linear-gradient(135deg, #6adcf7, #8f82ef);
        color: #09111f;
        font-weight: 800;
        min-height: 44px;
        box-shadow: 0 8px 22px rgba(102, 227, 255, 0.12);
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        border-color: rgba(102, 227, 255, 0.55);
        color: #09111f;
        transform: translateY(-1px);
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 16px;
        overflow: hidden;
        background: var(--panel);
    }

    [data-testid="stDivider"] {
        border-color: var(--border);
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    @media (max-width: 700px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 0.7rem;
            padding-right: 0.7rem;
        }
        .hero {
            align-items: flex-start;
        }
        .status-chip {
            display: none;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Inisialisasi data awal pada session_state (contoh tugas kuliah STT-NF)
if "daftar_tugas" not in st.session_state:
    hari_ini = date.today()
    st.session_state.daftar_tugas = [
            TugasKelompok(
                judul="Proyek Akhir Aplikasi Python Streamlit",
                matkul="Dasar-Dasar Pemrograman",
            tanggal_deadline=hari_ini + timedelta(days=2),
            anggota_tim="Rafi, Anggota 2, Anggota 3, Anggota 4",
            tingkat_kesulitan="Sulit",
        ),
        TugasIndividu(
            judul="Tugas 10: Penulisan Bab I Pendahuluan",
            matkul="Bahasa Indonesia",
            tanggal_deadline=hari_ini + timedelta(days=4),
            tingkat_kesulitan="Sedang",
        ),
        TugasIndividu(
            judul="Perancangan Wireframe Low-Fidelity",
            matkul="Desain UI/UX",
            tanggal_deadline=hari_ini + timedelta(days=6),
            tingkat_kesulitan="Sedang",
        ),
        TugasIndividu(
            judul="Latihan Konversi Bilangan & Gerbang Logika",
            matkul="Organisasi dan Arsitektur Komputer",
            tanggal_deadline=hari_ini + timedelta(days=1),
            tingkat_kesulitan="Mudah",
        ),
        TugasIndividu(
            judul="Instalasi & Perintah Dasar Linux",
            matkul="Sistem Operasi",
            tanggal_deadline=hari_ini - timedelta(days=2),
            tingkat_kesulitan="Mudah",
        ),
    ]
    # Tandai tugas Sistem Operasi sebagai contoh yang sudah dikumpulkan
    st.session_state.daftar_tugas[4].tandai_selesai()

st.markdown(
    """
    <section class="hero">
        <div class="brand">
            <div class="brand-mark">TF</div>
            <div>
                <h1>TaskFlow</h1>
                <p>Control center tugas & deadline mahasiswa</p>
            </div>
        </div>
        <div class="status-chip">● SISTEM AKTIF</div>
    </section>
    """,
    unsafe_allow_html=True,
)

# Panduan singkat cara pakai (bisa dibuka/tutup dengan st.expander)
with st.expander("Cara Menggunakan Aplikasi TaskFlow"):
    st.write(
        """
        1. **Pantau ringkasan** melalui kartu total, tugas aktif, urgensi, dan progres.
        2. **Tambah tugas** dengan memilih kategori, mata kuliah, judul, deadline, dan tingkat kesulitan.
        3. **Gunakan filter** untuk menyaring tugas berdasarkan mata kuliah atau status.
        4. **Tandai selesai** pada tugas yang sudah dikumpulkan melalui aksi cepat.
        """
    )

# --- BAGIAN 1: RINGKASAN STATISTIK ---
stats = hitung_statistik_tugas(st.session_state.daftar_tugas)
total_selesai_rekursif = hitung_tugas_selesai_rekursif(st.session_state.daftar_tugas)

col1, col2, col3, col4 = st.columns(4)
metric_items = [
    (col1, "Total Tugas", stats["total"]),
    (col2, "Tugas Aktif", stats["aktif"]),
    (col3, "Mendesak <= 2 Hari", stats["mendesak"]),
    (col4, "Progres Selesai", f"{stats['persen_selesai']}%"),
]
for column, label, value in metric_items:
    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-accent"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()

# --- BAGIAN 2: FORM TAMBAH TUGAS BARU ---
st.markdown('<div class="section-heading">01 &nbsp; Tambah Tugas Kuliah</div>', unsafe_allow_html=True)

kategori_pilih = st.selectbox("Kategori Tugas:", ["Individu", "Kelompok"])

with st.form("form_tambah_tugas", clear_on_submit=True):
    judul_input = st.text_input("Judul Tugas (sesuai tugas di Elena NF)")
    matkul_input = st.selectbox("Mata Kuliah", DAFTAR_MATKUL)
    deadline_input = st.date_input("Tanggal Deadline", value=date.today() + timedelta(days=3))
    kesulitan_input = st.selectbox("Tingkat Kesulitan", ["Mudah", "Sedang", "Sulit"])

    anggota_input = ""
    if kategori_pilih == "Kelompok":
        anggota_input = st.text_input("Anggota Kelompok (pisahkan dengan koma)")

    submit_btn = st.form_submit_button("Simpan Tugas")

    if submit_btn:
        valid, pesan = validasi_input_tugas(
            judul_input, matkul_input, kategori_pilih, anggota_input
        )
        if not valid:
            st.error(pesan)
        else:
            if kategori_pilih == "Individu":
                tugas_baru = TugasIndividu(
                    judul_input, matkul_input, deadline_input, kesulitan_input
                )
            else:
                tugas_baru = TugasKelompok(
                    judul_input, matkul_input, deadline_input, anggota_input, kesulitan_input
                )

            st.session_state.daftar_tugas.append(tugas_baru)
            st.success(f"Tugas '{judul_input}' ({matkul_input}) berhasil ditambahkan!")
            st.rerun()

st.divider()

# --- BAGIAN 3: DAFTAR TUGAS, FILTER, & UPDATE STATUS ---
st.markdown('<div class="section-heading">02 &nbsp; Daftar & Status Deadline</div>', unsafe_allow_html=True)

opsi_filter_matkul = ["Semua"] + list(DAFTAR_MATKUL)

col_f1, col_f2 = st.columns(2)
with col_f1:
    pilih_matkul = st.selectbox("Filter Mata Kuliah:", opsi_filter_matkul)
with col_f2:
    pilih_status = st.selectbox("Filter Status:", ["Semua", "Belum Selesai", "Selesai"])

tugas_tersaring = filter_tugas(st.session_state.daftar_tugas, pilih_matkul, pilih_status)

if not tugas_tersaring:
    st.info("Tidak ada tugas yang sesuai dengan filter saat ini.")
else:
    tabel_tampil = []
    for t in tugas_tersaring:
        label_urgensi, _ = t.cek_urgensi()
        tabel_tampil.append({
            "Mata Kuliah": t.matkul,
            "Judul Tugas": t.judul,
            "Kategori": t.info_kategori(),
            "Deadline": str(t.tanggal_deadline),
            "Kesulitan": t.tingkat_kesulitan,
            "Status / Urgensi": label_urgensi,
        })

    st.dataframe(tabel_tampil, use_container_width=True)

    # Form aksi cepat untuk menandai tugas selesai
    tugas_belum_selesai = [
        t for t in st.session_state.daftar_tugas if t.status == "Belum Selesai"
    ]
    if tugas_belum_selesai:
        st.write("**Tandai Tugas Sudah Selesai:**")
        opsi_judul = [f"{t.matkul} - {t.judul}" for t in tugas_belum_selesai]
        pilihan_selesai = st.selectbox("Pilih tugas yang sudah dikumpulkan:", opsi_judul)

        if st.button("Tandai Selesai"):
            indeks_terpilih = opsi_judul.index(pilihan_selesai)
            tugas_belum_selesai[indeks_terpilih].tandai_selesai()
            st.success("Status tugas diperbarui menjadi Selesai!")
            st.rerun()

