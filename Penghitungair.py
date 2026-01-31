import streamlit as st

# Data standar tanaman hidroponik
tanaman_data = {
    "Pakcoy": {"ppm": (1050, 1400), "ph": (6.5, 7.0)},
    "Kangkung": {"ppm": (1050, 1400), "ph": (5.5, 6.5)},
    "Sawi": {"ppm": (1050, 1400), "ph": (5.5, 6.5)},
    "Kailan": {"ppm": (1050, 1400), "ph": (5.5, 6.5)},
    "Cabe": {"ppm": (1260, 1540), "ph": (6.0, 6.5)},
    "Bayam": {"ppm": (1260, 1610), "ph": (6.0, 7.0)},
    "Seledri": {"ppm": (1260, 1680), "ph": (6.5, 6.5)},
    "Tomat": {"ppm": (1400, 3500), "ph": (6.0, 6.5)},
    "Selada": {"ppm": (560, 840), "ph": (6.0, 7.0)},
    "Strawberry": {"ppm": (1260, 1540), "ph": (6.0, 6.0)},
    "Ketimun": {"ppm": (1190, 1750), "ph": (5.5, 5.5)},
}

st.set_page_config(page_title="Cek pH & PPM Hidroponik", layout="centered")

st.title("🌱 Aplikasi Cek pH & PPM Air Hidroponik")
st.write("Masukkan data air dan pilih jenis tanaman")

# Input
tanaman = st.selectbox("🌿 Pilih Jenis Tanaman", list(tanaman_data.keys()))
ph_input = st.number_input("💧 Masukkan pH Air", min_value=0.0, max_value=14.0, step=0.1)
ppm_input = st.number_input("🧪 Masukkan PPM Air", min_value=0)

if st.button("🔍 Cek Kondisi Air"):
    ph_min, ph_max = tanaman_data[tanaman]["ph"]
    ppm_min, ppm_max = tanaman_data[tanaman]["ppm"]

    st.subheader("📊 Standar Ideal")
    st.info(f"""
    **Tanaman:** {tanaman}  
    **pH Ideal:** {ph_min} – {ph_max}  
    **PPM Ideal:** {ppm_min} – {ppm_max}
    """)

    # Cek pH
    st.subheader("🔬 Hasil Analisis pH")
    if ph_input < ph_min:
        st.error("❌ pH TERLALU RENDAH (Kurang dari standar)")
    elif ph_input > ph_max:
        st.warning("⚠️ pH TERLALU TINGGI (Berlebih)")
    else:
        st.success("✅ pH SUDAH SESUAI")

    # Cek PPM
    st.subheader("⚗️ Hasil Analisis PPM")
    if ppm_input < ppm_min:
        st.error("❌ PPM TERLALU RENDAH (Kurang nutrisi)")
    elif ppm_input > ppm_max:
        st.warning("⚠️ PPM TERLALU TINGGI (Nutrisi berlebih)")
    else:
        st.success("✅ PPM SUDAH SESUAI")

st.markdown("---")
st.caption("📘 Aplikasi Edukasi Hidroponik | Streamlit")
