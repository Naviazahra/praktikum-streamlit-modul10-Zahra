# analisis_nilai.py - Tugas Pengembangan 1: Analisis Nilai Mahasiswa
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai Mahasiswa", layout="wide")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/nilai.csv")
    df["nilai_akhir"] = (0.4 * df["nilai_uts"]) + (0.6 * df["nilai_uas"])
    return df

df = muat_data()
st.title("Analisis Nilai Mahasiswa")

# Filter program studi
daftar_prodi = sorted(df["prodi"].unique())
prodi_terpilih = st.sidebar.multiselect(
    "Pilih Program Studi", daftar_prodi, default=daftar_prodi
)

hasil = df[df["prodi"].isin(prodi_terpilih)]

if hasil.empty:
    st.warning("Pilih minimal satu program studi pada sidebar.")
    st.stop()

# KPI: rata-rata, nilai tertinggi, dan persentase lulus (>= 60)
rata_rata = hasil["nilai_akhir"].mean()
nilai_tertinggi = hasil["nilai_akhir"].max()
persen_lulus = (hasil["nilai_akhir"] >= 60).mean() * 100

k1, k2, k3 = st.columns(3)
k1.metric("Rata-rata Nilai Akhir", f"{rata_rata:.2f}")
k2.metric("Nilai Akhir Tertinggi", f"{nilai_tertinggi:.2f}")
k3.metric("Persentase Nilai >= 60", f"{persen_lulus:.1f}%")

# Grafik batang rata-rata per program studi dan histogram nilai akhir
kol_kiri, kol_kanan = st.columns(2)

with kol_kiri:
    st.subheader("Rata-rata Nilai Akhir per Prodi")
    rata_prodi = (
        hasil.groupby("prodi", as_index=False)["nilai_akhir"]
        .mean()
        .rename(columns={"nilai_akhir": "rata_nilai"})
    )
    st.bar_chart(rata_prodi, x="prodi", y="rata_nilai")

with kol_kanan:
    st.subheader("Histogram Distribusi Nilai Akhir")
    cacah, tepi = np.histogram(hasil["nilai_akhir"], bins=5, range=(0, 100))
    label = [f"{int(tepi[i])}-{int(tepi[i+1])}" for i in range(len(cacah))]
    hist_df = pd.DataFrame({"rentang_nilai": label, "jumlah_mahasiswa": cacah})
    st.bar_chart(hist_df, x="rentang_nilai", y="jumlah_mahasiswa")

st.subheader("Data Nilai Mahasiswa")
st.dataframe(hasil, hide_index=True)