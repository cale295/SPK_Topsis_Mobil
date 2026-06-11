import streamlit as st
import pandas as pd
import numpy as np

CSV_FILE = "mobil_toyota.csv"

def simpan_csv():
    st.session_state.data_mobil.to_csv(
        CSV_FILE,
        index=False
    )

st.set_page_config(
    page_title="SPK Mobil Toyota - TOPSIS",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 SPK Pemilihan Mobil Toyota Menggunakan TOPSIS")

# =====================================================
# SESSION STATE
# =====================================================

if "data_mobil" not in st.session_state:
    try:
        st.session_state.data_mobil = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        st.session_state.data_mobil = pd.DataFrame(
            columns=[
                "Mobil",
                "Harga",
                "BBM",
                "Keamanan",
                "SparePart",
                "AfterSales"
            ]
        )

df = st.session_state.data_mobil

# =====================================================
# CREATE DATA
# =====================================================

st.sidebar.header("➕ Tambah Data Mobil")

with st.sidebar.form("form_tambah"):

    nama = st.text_input("Nama Mobil")
    harga = st.number_input("Harga", min_value=1)
    bbm = st.number_input("BBM", min_value=1)
    keamanan = st.number_input("Keamanan", min_value=1, max_value=5)
    sparepart = st.number_input("Spare Part", min_value=1, max_value=5)
    aftersales = st.number_input("After Sales", min_value=1, max_value=5)

    submit_tambah = st.form_submit_button("Tambah Data")

    if submit_tambah:

        data_baru = pd.DataFrame({
            "Mobil": [nama],
            "Harga": [harga],
            "BBM": [bbm],
            "Keamanan": [keamanan],
            "SparePart": [sparepart],
            "AfterSales": [aftersales]
        })

        st.session_state.data_mobil = pd.concat(
            [st.session_state.data_mobil, data_baru],
            ignore_index=True
        )

        simpan_csv()

        st.success("Data berhasil ditambahkan!")
        st.rerun()

# =====================================================
# READ DATA
# =====================================================

st.subheader("📋 Data Alternatif")

st.dataframe(
    st.session_state.data_mobil,
    use_container_width=True
)

if df.empty:
    st.warning("Belum ada data mobil.")
    st.stop()
# =====================================================
# UPDATE DATA
# =====================================================

st.subheader("✏️ Edit Data Mobil")

pilih_edit = st.selectbox(
    "Pilih Mobil",
    df["Mobil"]
)

index_edit = df[df["Mobil"] == pilih_edit].index[0]

with st.form("form_edit"):

    edit_nama = st.text_input(
        "Nama Mobil",
        df.loc[index_edit, "Mobil"]
    )

    edit_harga = st.number_input(
        "Harga",
        value=int(df.loc[index_edit, "Harga"])
    )

    edit_bbm = st.number_input(
        "BBM",
        value=int(df.loc[index_edit, "BBM"])
    )

    edit_keamanan = st.number_input(
        "Keamanan",
        min_value=1,
        max_value=5,
        value=int(df.loc[index_edit, "Keamanan"])
    )

    edit_sparepart = st.number_input(
        "Spare Part",
        min_value=1,
        max_value=5,
        value=int(df.loc[index_edit, "SparePart"])
    )

    edit_aftersales = st.number_input(
        "After Sales",
        min_value=1,
        max_value=5,
        value=int(df.loc[index_edit, "AfterSales"])
    )

    submit_edit = st.form_submit_button("Update Data")

    if submit_edit:

        st.session_state.data_mobil.loc[index_edit] = [
            edit_nama,
            edit_harga,
            edit_bbm,
            edit_keamanan,
            edit_sparepart,
            edit_aftersales
        ]

        simpan_csv()

        st.success("Data berhasil diupdate!")
        st.rerun()
        
if df.empty:
    st.warning("Belum ada data mobil.")
    st.stop()
# =====================================================
# DELETE DATA
# =====================================================

st.subheader("🗑️ Hapus Data")

pilih_hapus = st.selectbox(
    "Pilih Mobil yang Akan Dihapus",
    df["Mobil"],
    key="hapus"
)

if st.button("Hapus Data"):

    st.session_state.data_mobil = (
        st.session_state.data_mobil[
            st.session_state.data_mobil["Mobil"] != pilih_hapus
        ]
        .reset_index(drop=True)
    )

    simpan_csv()

    st.success("Data berhasil dihapus!")
    st.rerun()
# Refresh dataframe
df = st.session_state.data_mobil

# =====================================================
# BOBOT
# =====================================================

st.subheader("⚖️ Bobot Kriteria")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    b_harga = st.number_input(
        "Harga",
        min_value=0.1,
        max_value=10.0,
        value=5.0,
        step=0.1,
        format="%.1f"
    )

with col2:
    b_bbm = st.number_input(
        "BBM",
        min_value=0.1,
        max_value=10.0,
        value=6.0,
        step=0.1,
        format="%.1f"
    )

with col3:
    b_keamanan = st.number_input(
        "Keamanan",
        min_value=0.1,
        max_value=10.0,
        value=4.0,
        step=0.1,
        format="%.1f"
    )

with col4:
    b_sparepart = st.number_input(
        "Spare Part",
        min_value=0.1,
        max_value=10.0,
        value=3.0,
        step=0.1,
        format="%.1f"
    )

with col5:
    b_aftersales = st.number_input(
        "After Sales",
        min_value=0.1,
        max_value=10.0,
        value=2.0,
        step=0.1,
        format="%.1f"
    )

bobot = np.array([
    b_harga,
    b_bbm,
    b_keamanan,
    b_sparepart,
    b_aftersales
])

bobot = bobot / bobot.sum()

st.write("Bobot Normalisasi:")

st.write({
    "Harga": round(bobot[0], 3),
    "BBM": round(bobot[1], 3),
    "Keamanan": round(bobot[2], 3),
    "SparePart": round(bobot[3], 3),
    "AfterSales": round(bobot[4], 3)
})

# =====================================================
# TOPSIS
# =====================================================

if st.button("🚀 Proses TOPSIS"):

    X = df[
        [
            "Harga",
            "BBM",
            "Keamanan",
            "SparePart",
            "AfterSales"
        ]
    ].values

    # =================================================
    # 1. Normalisasi
    # =================================================

    pembagi = np.sqrt((X ** 2).sum(axis=0))
    R = X / pembagi

    st.subheader("Matriks Normalisasi")

    st.dataframe(
        pd.DataFrame(
            R,
            columns=[
                "Harga",
                "BBM",
                "Keamanan",
                "SparePart",
                "AfterSales"
            ],
            index=df["Mobil"]
        ),
        use_container_width=True
    )

    # =================================================
    # 2. Matriks Terbobot
    # =================================================

    Y = R * bobot

    st.subheader("Matriks Terbobot")

    st.dataframe(
        pd.DataFrame(
            Y,
            columns=[
                "Harga",
                "BBM",
                "Keamanan",
                "SparePart",
                "AfterSales"
            ],
            index=df["Mobil"]
        ),
        use_container_width=True
    )

    # =================================================
    # 3. Solusi Ideal
    # =================================================

    benefit = [False, True, True, True, True]

    ideal_pos = []
    ideal_neg = []

    for i in range(len(benefit)):

        if benefit[i]:
            ideal_pos.append(Y[:, i].max())
            ideal_neg.append(Y[:, i].min())
        else:
            ideal_pos.append(Y[:, i].min())
            ideal_neg.append(Y[:, i].max())

    ideal_pos = np.array(ideal_pos)
    ideal_neg = np.array(ideal_neg)

    st.subheader("✅ Solusi Ideal")
    st.write("Ideal Positif (A+)")
    st.dataframe(
        pd.DataFrame(
            [ideal_pos],
            columns=[
                "Harga",
                "BBM",
                "Keamanan",
                "SparePart",
                "AfterSales"
            ]
        ),
        use_container_width=True
    )

    st.write("Ideal Negatif (A-)")
    st.dataframe(
        pd.DataFrame(
            [ideal_neg],
            columns=[
                "Harga",
                "BBM",
                "Keamanan",
                "SparePart",
                "AfterSales"
            ]
        ),
        use_container_width=True
    )

    # =================================================
    # 4. Jarak Solusi Ideal
    # =================================================

    D_plus = np.sqrt(
        ((Y - ideal_pos) ** 2).sum(axis=1)
    )

    D_minus = np.sqrt(
        ((Y - ideal_neg) ** 2).sum(axis=1)
    )

    # =================================================
    # 5. Nilai Preferensi
    # =================================================

    V = D_minus / (D_plus + D_minus)

    hasil = pd.DataFrame({
        "Mobil": df["Mobil"],
        "Nilai Preferensi": V
    })

    hasil = hasil.sort_values(
        by="Nilai Preferensi",
        ascending=False
    )

    hasil["Ranking"] = range(
        1,
        len(hasil) + 1
    )

    st.subheader("🏆 Hasil Ranking")

    st.dataframe(
        hasil,
        use_container_width=True
    )

    terbaik = hasil.iloc[0]

    st.success(
        f"Rekomendasi Mobil Terbaik: "
        f"{terbaik['Mobil']} "
        f"(Skor: {terbaik['Nilai Preferensi']:.4f})"
    )

    st.bar_chart(
        hasil.set_index("Mobil")[
            "Nilai Preferensi"
        ]
    )