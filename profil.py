import streamlit as st

st.set_page_config(page_title="Profil Mahasiswa", layout="centered")
st.title("Halaman Profil Mahasiswa")

# Widget input
nama = st.text_input("Nama Lengkap", value="Mahasiswa")
nim = st.text_input("NIM", value="230000001")
prodi = st.selectbox("Program Studi", ["Informatika", "Sistem Informasi", "Sains Data"])

st.divider()

# Menampilkan hasil menggunakan st.columns dan st.metric
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Nama", value=nama)

with col2:
    st.metric(label="NIM", value=nim)

with col3:
    st.metric(label="Program Studi", value=prodi)