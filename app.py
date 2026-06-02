import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="SPK Mobil Toyota - TOPSIS",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 SPK Pemilihan Mobil Toyota Menggunakan TOPSIS")

# ==========================
# DATA ALTERNATIF
# ==========================

data = {
    "Mobil": [
        "Toyota Avanza",
        "Toyota Rush",
        "Toyota Veloz Hybrid",
        "Toyota Innova Reborn",
        "Toyota Innova Zenix Hybrid"
    ],
    "Harga": [230, 310, 320, 430, 540],
    "BBM": [14, 13, 29, 12, 20],
    "Keamanan": [3, 4, 4, 4, 5],
    "SparePart": [5, 5, 4, 4, 4],
    "AfterSales": [5, 5, 4, 5, 5]
}

df = pd.DataFrame(data)

st.subheader("Data Alternatif")
st.dataframe(df, use_container_width=True)

# ==========================
# BOBOT
# ==========================

st.subheader("Bobot Kriteria")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    b_harga = st.slider("Harga", 1, 10, 5)

with col2:
    b_bbm = st.slider("BBM", 1, 10, 6)

with col3:
    b_keamanan = st.slider("Keamanan", 1, 10, 4)

with col4:
    b_sparepart = st.slider("Spare Part", 1, 10, 3)

with col5:
    b_aftersales = st.slider("After Sales", 1, 10, 2)

bobot = np.array([
    b_harga,
    b_bbm,
    b_keamanan,
    b_sparepart,
    b_aftersales
])

# Normalisasi bobot
bobot = bobot / bobot.sum()

st.write("Bobot Normalisasi:")
st.write({
    "Harga": round(bobot[0], 3),
    "BBM": round(bobot[1], 3),
    "Keamanan": round(bobot[2], 3),
    "SparePart": round(bobot[3], 3),
    "AfterSales": round(bobot[4], 3)
})

# ==========================
# TOPSIS
# ==========================

if st.button("Proses TOPSIS"):

    X = df[
        [
            "Harga",
            "BBM",
            "Keamanan",
            "SparePart",
            "AfterSales"
        ]
    ].values

    # ----------------------
    # 1. Normalisasi
    # ----------------------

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
        )
    )

    # ----------------------
    # 2. Matriks Terbobot
    # ----------------------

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
        )
    )

    # ----------------------
    # 3. Solusi Ideal
    # ----------------------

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

    # ----------------------
    # 4. Jarak Ideal
    # ----------------------

    D_plus = np.sqrt(((Y - ideal_pos) ** 2).sum(axis=1))
    D_minus = np.sqrt(((Y - ideal_neg) ** 2).sum(axis=1))

    # ----------------------
    # 5. Nilai Preferensi
    # ----------------------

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

    st.subheader("Hasil Ranking")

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