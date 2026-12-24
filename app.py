
import streamlit as st
import pandas as pd
import plotly.express as px

from prediction import predict_sentiment

# Konfigurasi halaman
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="📊",
    layout="wide"
)

# Judul aplikasi
st.title("📊 Sistem Analisis Sentimen Otomatis")

st.write(
    "Analisis komentar menggunakan Natural Language Processing "
    "dan Machine Learning."
)

st.divider()

# Menu navigasi
menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Dashboard", "Analisis Komentar", "Upload Dataset"]
)


# ==================================
# MENU 1: DASHBOARD
# ==================================

if menu == "Dashboard":

    st.header("Dashboard Analisis Sentimen")

    if "hasil_analisis" not in st.session_state:
        st.session_state.hasil_analisis = []

    data = pd.DataFrame(st.session_state.hasil_analisis)

    if data.empty:
        st.info(
            "Belum ada komentar dianalisis. "
            "Silakan gunakan menu Analisis Komentar."
        )

    else:
        positif = (data["sentimen"] == "positif").sum()
        negatif = (data["sentimen"] == "negatif").sum()
        netral = (data["sentimen"] == "netral").sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Komentar", len(data))
        col2.metric("Positif", positif)
        col3.metric("Negatif", negatif)
        col4.metric("Netral", netral)

        st.subheader("Distribusi Sentimen")

        distribusi = pd.DataFrame({
            "Sentimen": ["Positif", "Negatif", "Netral"],
            "Jumlah": [positif, negatif, netral]
        })

        fig = px.pie(
            distribusi,
            names="Sentimen",
            values="Jumlah",
            hole=0.4,
            title="Persentase Sentimen"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Grafik Jumlah Sentimen")

        fig_bar = px.bar(
            distribusi,
            x="Sentimen",
            y="Jumlah",
            color="Sentimen",
            text="Jumlah"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

        st.subheader("Riwayat Analisis")
        st.dataframe(data, use_container_width=True)


# ==================================
# MENU 2: ANALISIS KOMENTAR
# ==================================

elif menu == "Analisis Komentar":

    st.header("Analisis Sentimen Komentar")

    komentar = st.text_area(
        "Masukkan komentar:",
        placeholder="Contoh: Aplikasi ini sangat bagus dan membantu!"
    )

    if st.button("Analisis Sentimen"):

        if komentar.strip():

            hasil, confidence = predict_sentiment(komentar)

            st.session_state.hasil_analisis.append({
                "komentar": komentar,
                "sentimen": hasil,
                "confidence": round(confidence, 2)
            })

            st.subheader("Hasil Analisis")

            if hasil == "positif":
                st.success("Sentimen Positif 😊")

            elif hasil == "negatif":
                st.error("Sentimen Negatif 😞")

            else:
                st.info("Sentimen Netral 😐")

            st.write(
                f"Confidence model: {confidence:.2f}%"
            )

        else:
            st.warning("Silakan masukkan komentar terlebih dahulu.")


# ==================================
# MENU 3: UPLOAD DATASET
# ==================================

elif menu == "Upload Dataset":

    st.header("Analisis Dataset CSV")

    st.write(
        "Upload file CSV yang memiliki kolom bernama komentar."
    )

    file = st.file_uploader(
        "Upload Dataset",
        type=["csv"]
    )

    if file is not None:

        data = pd.read_csv(file)

        if "komentar" not in data.columns:
            st.error(
                "Dataset harus memiliki kolom komentar."
            )

        else:

            if st.button("Analisis Semua Komentar"):

                hasil = []

                progress = st.progress(0)

                for i, komentar in enumerate(data["komentar"]):

                    if pd.isna(komentar) or not str(komentar).strip():
                        hasil.append({
                            "komentar": komentar,
                            "sentimen": "tidak diketahui",
                            "confidence": 0
                        })

                    else:
                        sentimen, confidence = predict_sentiment(
                            str(komentar)
                        )

                        hasil.append({
                            "komentar": komentar,
                            "sentimen": sentimen,
                            "confidence": round(confidence, 2)
                        })

                    progress.progress(
                        (i + 1) / len(data)
                    )

                hasil_data = pd.DataFrame(hasil)

                st.success("Analisis dataset selesai!")

                st.dataframe(
                    hasil_data,
                    use_container_width=True
                )

                csv = hasil_data.to_csv(
                    index=False
                ).encode("utf-8-sig")

                st.download_button(
                    "Download Hasil Analisis",
                    data=csv,
                    file_name="hasil_analisis_sentimen.csv",
                    mime="text/csv"
                )

st.divider()

st.caption(
    "Sentiment Analysis System | NLP & Machine Learning | 2026"
)
