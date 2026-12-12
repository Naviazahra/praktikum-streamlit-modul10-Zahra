import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kasir Kantin Kampus", layout="centered")


if "transaksi_kantin" not in st.session_state:
    st.session_state.transaksi_kantin = []

# 1. Sidebar: Nama kasir, shift kerja, dan tombol reset
with st.sidebar:
    st.header("Pengaturan Kasir")
    nama_kasir = st.text_input("Nama Kasir Bertugas", value="Zahra")
    shift_kerja = st.selectbox("Shift Kerja", ["Pagi", "Siang"])
    
    st.divider()
    if st.button("Reset Seluruh Transaksi", use_container_width=True):
        st.session_state.transaksi_kantin = []
        st.rerun()

# 2. Judul, Keterangan, dan Subheader
st.title("Kasir Kantin Kampus")
st.caption(f"Kasir: **{nama_kasir or 'Belum Diisi'}** | Shift: **{shift_kerja}**")
st.divider()


daftar_menu = {
    "Nasi Goreng Spesial - Rp 15.000": 15000,
    "Mie Ayam Bakso - Rp 13.000": 13000,
    "Ayam Geprek + Es Teh - Rp 16.000": 16000,
    "Soto Ayam Kampung - Rp 12.000": 12000,
    "Es Kopi Susu - Rp 10.000": 10000,
    "Es Teh Manis - Rp 5.000": 5000
}

# 3. Formulir Pemesanan (st.form dengan clear_on_submit=True)
st.subheader("Formulir Pemesanan")
with st.form(key="form_kantin", clear_on_submit=True):
    nama_pemesan = st.text_input("Nama Pemesan", placeholder="Masukkan nama pemesan...")
    menu_dipilih = st.selectbox("Pilih Menu", list(daftar_menu.keys()))
    jumlah_porsi = st.number_input("Jumlah Porsi", min_value=1, max_value=50, value=1, step=1)
    bungkus = st.checkbox("Bungkus / Take-away (+Rp 2.000)")
    
    tombol_tambah = st.form_submit_button("Tambah Pesanan", type="primary")


if tombol_tambah:
    if nama_pemesan.strip() == "":
        st.error("Galat: Nama pemesan wajib diisi!")
    elif nama_kasir.strip() == "":
        st.warning("Peringatan: Nama kasir di sidebar belum diisi.")
    else:
        harga_satuan = daftar_menu[menu_dipilih]
        biaya_bungkus = 2000 if bungkus else 0
        total_harga = (harga_satuan * jumlah_porsi) + biaya_bungkus
        
        st.session_state.transaksi_kantin.append({
            "Nama Pemesan": nama_pemesan.strip(),
            "Menu": menu_dipilih.split(" - ")[0],
            "Harga Satuan": harga_satuan,
            "Porsi": jumlah_porsi,
            "Take-away": "Ya (+Rp 2.000)" if bungkus else "Tidak",
            "Total": total_harga
        })
        st.success(f"Pesanan atas nama **{nama_pemesan.strip()}** (Rp {total_harga:,}) berhasil ditambahkan!")

# 4. Rekap Daftar Pesanan & Total Pendapatan
st.divider()
st.subheader("Rekap Pesanan & Pendapatan")

if len(st.session_state.transaksi_kantin) > 0:
    df_pesanan = pd.DataFrame(st.session_state.transaksi_kantin)
    st.dataframe(df_pesanan, use_container_width=True)
    
    total_pendapatan = df_pesanan["Total"].sum()
    st.subheader(f"Total Pendapatan Shift {shift_kerja}: Rp {total_pendapatan:,}")
else:
    st.warning("Belum ada pesanan yang masuk pada shift ini.")