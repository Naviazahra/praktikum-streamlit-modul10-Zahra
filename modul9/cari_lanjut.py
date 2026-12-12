# cari_lanjut.py - Tugas Pengembangan 3: Pencarian Multi-Kata & Rentang Harga
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Data Lanjutan", layout="wide")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data()
st.title("Pencarian Data Penjualan Lanjutan")

# Input beberapa kata kunci dipisahkan koma
kata_input = st.text_input(
    "Kata kunci (pisahkan dengan koma jika lebih dari satu)",
    placeholder="mis. buku, mouse, jakarta",
)

# Filter rentang harga satuan dengan slider
harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())
rentang_harga = st.slider(
    "Rentang harga satuan (Rp)",
    min_value=harga_min,
    max_value=harga_max,
    value=(harga_min, harga_max),
    step=1000,
)

# Terapkan filter rentang harga
hasil = df[df["harga_satuan"].between(rentang_harga[0], rentang_harga[1])]

# Terapkan filter kata kunci majemuk (logika OR)
kolom_teks = ["produk", "kategori", "wilayah"]
if kata_input.strip():
    daftar_kunci = [k.strip().lower() for k in kata_input.split(",") if k.strip()]
    mask_total = pd.Series(False, index=hasil.index)
    for kunci in daftar_kunci:
        cocok_kunci = hasil[kolom_teks].apply(
            lambda s: s.str.contains(kunci, case=False, na=False, regex=False)
        ).any(axis=1)
        mask_total = mask_total | cocok_kunci
    hasil = hasil[mask_total]

st.write(f"Ditemukan **{len(hasil)}** baris transaksi yang sesuai.")

if hasil.empty:
    st.warning("Tidak ada data yang cocok dengan kombinasi kata kunci dan harga.")
else:
    st.dataframe(hasil, hide_index=True)
    st.download_button(
        label="Unduh Hasil Pencarian (CSV)",
        data=hasil.to_csv(index=False).encode("utf-8"),
        file_name="hasil_pencarian_lanjut.csv",
        mime="text/csv",
    )