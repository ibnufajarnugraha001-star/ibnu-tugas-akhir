import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ====== Konfigurasi Halaman ======
st.set_page_config(page_title="Aplikasi Web Streamlit", layout="wide")

st.title("📊 Aplikasi Web dengan Streamlit")
st.write("Ini adalah contoh aplikasi web sederhana menggunakan **Python + Streamlit**")

# ====== Input Data ======
st.header("📌 Form Input Data Mahasiswa")

nama = st.text_input("Nama Mahasiswa")
nim = st.text_input("NIM")
jurusan = st.selectbox("Pilih Jurusan", ["Informatika", "Sistem Informasi", "Teknik Elektro", "Manajemen"])
ipk = st.slider("IPK", 0.0, 4.0, 3.0)

# Simpan data ke session
if "data" not in st.session_state:
    st.session_state["data"] = []

if st.button("Simpan Data"):
    st.session_state["data"].append({"Nama": nama, "NIM": nim, "Jurusan": jurusan, "IPK": ipk})
    st.success("Data berhasil disimpan!")

# ====== Tabel Data ======
st.header("📑 Data Mahasiswa")
df = pd.DataFrame(st.session_state["data"])
st.dataframe(df)

# ====== Visualisasi ======
if not df.empty:
    st.header("📈 Visualisasi Data")
    fig, ax = plt.subplots()
    df.groupby("Jurusan")["IPK"].mean().plot(kind="bar", ax=ax)
    plt.ylabel("Rata-rata IPK")
    st.pyplot(fig)
