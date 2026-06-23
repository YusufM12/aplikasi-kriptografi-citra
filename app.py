import streamlit as st
from PIL import Image
from io import BytesIO

from crypto_image import encrypt_image, decrypt_image
from metrics import (
    calculate_entropy,
    calculate_npcr,
    calculate_uaci,
    calculate_psnr,
    calculate_ssim,
    plot_histogram
)

st.set_page_config(
    page_title="Enkripsi Citra Digital",
    page_icon="🔐",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F8FBFF;
}

section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E4EEF9;
}

.hero {
    background: linear-gradient(135deg, #0D6EFD, #4EA8FF);
    padding: 42px;
    border-radius: 28px;
    color: white;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px rgba(13,110,253,0.25);
}

.hero h1 {
    color: white !important;
    font-size: 42px;
    margin-bottom: 10px;
}

.hero h4, .hero p {
    color: white !important;
}

.info-card {
    background-color: #FFFFFF;
    padding: 24px;
    border-radius: 22px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.06);
    border: 1px solid #EAF2FF;
    margin-bottom: 20px;
}

.info-card h3 {
    color: #0D3B66 !important;
}

.info-card p {
    color: #334155 !important;
    font-size: 16px;
    line-height: 1.7;
}

.stButton > button {
    background-color: #0D6EFD;
    color: white;
    border-radius: 999px;
    border: none;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
}

.stDownloadButton > button {
    background-color: #0D6EFD;
    color: white;
    border-radius: 999px;
    border: none;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
}
            
/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
}

/* Semua text sidebar */
section[data-testid="stSidebar"] * {
    color: #0D3B66 !important;
}

/* Radio button label */
div[role="radiogroup"] label {
    color: #0D3B66 !important;
    font-weight: 500;
}

/* Tulisan Menu */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #0D3B66 !important;
}

/* Pilih Halaman */
section[data-testid="stSidebar"] p {
    color: #0D3B66 !important;
}
            
</style>
""", unsafe_allow_html=True)


def image_to_bytes(image):
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def footer():
    st.markdown("---")
    st.markdown("""
    <center>
    Dikembangkan oleh <b>Yusuf Muhammad</b><br>
    Program Studi Magister Informatika<br>
    Universitas Negeri Semarang
    </center>
    """, unsafe_allow_html=True)


st.sidebar.title("🔐 Menu")
menu = st.sidebar.radio(
    "Pilih Halaman",
    ["Home", "Enkripsi Gambar", "Dekripsi Gambar", "Tentang Metode"]
)


if menu == "Home":
    st.markdown("""
    <div class="hero">
        <h1>🔐 Aplikasi Enkripsi dan Dekripsi Citra Digital</h1>
        <h4>Implementasi Kriptografi Citra Digital Berbasis Python dan Streamlit</h4>
        <p>Analisis Histogram, Entropy, NPCR, UACI, PSNR dan SSIM</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>Deskripsi Aplikasi</h3>
        <p>
        Aplikasi ini digunakan untuk melakukan proses enkripsi dan dekripsi citra digital
        menggunakan metode XOR berbasis kunci. Selain itu, aplikasi ini menampilkan
        hasil pengujian keamanan citra berupa histogram, entropy, NPCR, UACI, PSNR, dan SSIM.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>🖼️ Input Citra</h3>
            <p>Pengguna dapat mengunggah citra digital dalam format JPG, JPEG, atau PNG.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🔒 Enkripsi</h3>
            <p>Citra dienkripsi menggunakan operasi XOR dengan matriks kunci acak.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>📊 Pengujian</h3>
            <p>Hasil enkripsi dianalisis menggunakan histogram, entropy, NPCR, UACI, PSNR, dan SSIM.</p>
        </div>
        """, unsafe_allow_html=True)

    footer()


elif menu == "Enkripsi Gambar":
    st.title("🔒 Enkripsi Gambar")

    uploaded_file = st.file_uploader(
        "Upload gambar yang akan dienkripsi",
        type=["jpg", "jpeg", "png", "tif", "tiff"]
    )

    key = st.text_input("Masukkan kunci enkripsi", type="password")

    if uploaded_file is not None:
        original_image = Image.open(uploaded_file)

        st.image(original_image, caption="Gambar Asli", use_container_width=True)

        if st.button("Enkripsi Gambar"):
            if key == "":
                st.warning("Kunci tidak boleh kosong.")
            else:
                with st.spinner("Proses enkripsi sedang berlangsung..."):
                    encrypted_image = encrypt_image(original_image, key)

                st.subheader("Hasil Enkripsi")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(original_image, caption="Gambar Asli", use_container_width=True)

                with col2:
                    st.image(encrypted_image, caption="Gambar Terenkripsi", use_container_width=True)

                st.subheader("Hasil Pengujian")

                entropy_original = calculate_entropy(original_image)
                entropy_encrypted = calculate_entropy(encrypted_image)
                npcr = calculate_npcr(original_image, encrypted_image)
                uaci = calculate_uaci(original_image, encrypted_image)
                psnr = calculate_psnr(original_image, encrypted_image)
                ssim = calculate_ssim(original_image, encrypted_image)

                col3, col4, col5 = st.columns(3)
                col6, col7, col8 = st.columns(3)

                col3.metric("Entropy Gambar Asli", f"{entropy_original:.4f}")
                col4.metric("Entropy Gambar Enkripsi", f"{entropy_encrypted:.4f}")
                col5.metric("NPCR", f"{npcr:.4f}%")
                col6.metric("UACI", f"{uaci:.4f}%")
                col7.metric("PSNR", f"{psnr:.4f} dB")
                col8.metric("SSIM", f"{ssim:.4f}")

                st.subheader("Analisis Histogram")

                col9, col10 = st.columns(2)

                with col9:
                    st.pyplot(plot_histogram(original_image, "Histogram Gambar Asli"))

                with col10:
                    st.pyplot(plot_histogram(encrypted_image, "Histogram Gambar Terenkripsi"))

                st.download_button(
                    label="Download Gambar Terenkripsi",
                    data=image_to_bytes(encrypted_image),
                    file_name="gambar_terenkripsi.png",
                    mime="image/png"
                )

    footer()


elif menu == "Dekripsi Gambar":
    st.title("🔓 Dekripsi Gambar")

    uploaded_file = st.file_uploader(
        "Upload gambar terenkripsi",
        type=["jpg", "jpeg", "png","tif", "tiff"]
    )

    key = st.text_input("Masukkan kunci dekripsi", type="password")

    if uploaded_file is not None:
        encrypted_image = Image.open(uploaded_file)

        st.image(encrypted_image, caption="Gambar Terenkripsi", use_container_width=True)

        if st.button("Dekripsi Gambar"):
            if key == "":
                st.warning("Kunci tidak boleh kosong.")
            else:
                with st.spinner("Proses dekripsi sedang berlangsung..."):
                    decrypted_image = decrypt_image(encrypted_image, key)

                st.subheader("Hasil Dekripsi")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(encrypted_image, caption="Gambar Terenkripsi", use_container_width=True)

                with col2:
                    st.image(decrypted_image, caption="Gambar Hasil Dekripsi", use_container_width=True)

                st.download_button(
                    label="Download Gambar Hasil Dekripsi",
                    data=image_to_bytes(decrypted_image),
                    file_name="gambar_hasil_dekripsi.png",
                    mime="image/png"
                )

    footer()


elif menu == "Tentang Metode":
    st.title("📘 Tentang Metode")

    st.markdown("""
    <div class="info-card">
        <h3>Metode XOR</h3>
        <p>
        Metode XOR merupakan salah satu operasi dasar dalam kriptografi.
        Pada aplikasi ini, setiap piksel gambar dioperasikan dengan matriks kunci
        acak yang dibangkitkan berdasarkan kunci yang dimasukkan oleh pengguna.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Proses Enkripsi")
    st.code("Cipher Image = Plain Image XOR Key Matrix")

    st.subheader("Proses Dekripsi")
    st.code("Plain Image = Cipher Image XOR Key Matrix")

    st.subheader("Parameter Pengujian")
    st.write("""
    1. Histogram digunakan untuk melihat distribusi nilai piksel.
    2. Entropy digunakan untuk mengukur tingkat keacakan citra.
    3. NPCR digunakan untuk mengukur persentase perubahan piksel.
    4. UACI digunakan untuk mengukur rata-rata intensitas perubahan piksel.
    5. PSNR digunakan untuk mengukur perbedaan kualitas antara citra asli dan citra terenkripsi.
    6. SSIM digunakan untuk mengukur kemiripan struktur antara citra asli dan citra terenkripsi.
    """)

    footer()