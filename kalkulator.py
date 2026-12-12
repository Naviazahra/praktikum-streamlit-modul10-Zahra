import streamlit as st

st.set_page_config(page_title="Kalkulator Sederhana", layout="centered")
st.title("Kalkulator Sederhana")

# 1. Widget masukan angka dan jenis operasi
angka1 = st.number_input("Masukkan Angka Pertama", value=0.0)
angka2 = st.number_input("Masukkan Angka Kedua", value=0.0)
operasi = st.selectbox("Pilih Operasi", ["+", "-", "x", ":", "pangkat"])

# 2. Logika perhitungan saat tombol ditekan
if st.button("Hitung"):
    if operasi == "+":
        hasil = angka1 + angka2
        st.success(f"Hasil dari {angka1} + {angka2} = {hasil}")
    elif operasi == "-":
        hasil = angka1 - angka2
        st.success(f"Hasil dari {angka1} - {angka2} = {hasil}")
    elif operasi == "x":
        hasil = angka1 * angka2
        st.success(f"Hasil dari {angka1} x {angka2} = {hasil}")
    elif operasi == ":":
        # Penanganan pembagian dengan nol
        if angka2 == 0:
            st.error("Error: Pembagian dengan nol tidak diperbolehkan!")
        else:
            hasil = angka1 / angka2
            st.success(f"Hasil dari {angka1} : {angka2} = {hasil}")
    elif operasi == "pangkat":
        hasil = angka1 ** angka2
        st.success(f"Hasil dari {angka1} ^ {angka2} = {hasil}")