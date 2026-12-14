# banding_wilayah.py - Tugas Pengembangan 2: Perbandingan Dua Wilayah
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")

df = muat_data()
st.title("Perbandingan Omzet Antar Wilayah")

daftar_wilayah = sorted(df["wilayah"].unique())
kol1, kol2 = st.columns(2)
with kol1:
    wilayah_1 = st.selectbox("Pilih Wilayah Pertama", daftar_wilayah, index=0)
with kol2:
    index_kedua = 1 if len(daftar_wilayah) > 1 else 0
    wilayah_2 = st.selectbox("Pilih Wilayah Kedua", daftar_wilayah, index=index_kedua)

# Hitung total omzet masing-masing wilayah dan selisihnya
omzet_1 = df[df["wilayah"] == wilayah_1]["total"].sum()
omzet_2 = df[df["wilayah"] == wilayah_2]["total"].sum()
selisih = abs(omzet_1 - omzet_2)

k1, k2, k3 = st.columns(3)
k1.metric(f"Omzet {wilayah_1}", rupiah(omzet_1))
k2.metric(f"Omzet {wilayah_2}", rupiah(omzet_2))
k3.metric("Selisih Omzet", rupiah(selisih))

# Grafik garis omzet bulanan untuk kedua wilayah
st.subheader("Tren Omzet Bulanan Kedua Wilayah")
df_pilihan = df[df["wilayah"].isin([wilayah_1, wilayah_2])]
tren_bulanan = (
    df_pilihan.set_index("tanggal")
    .groupby("wilayah")["total"]
    .resample("MS")
    .sum()
    .unstack(0)
    .fillna(0)
)

st.line_chart(tren_bulanan)