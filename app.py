import streamlit as st

# Data Mockup Komponen (Bisa dikembangin pake database beneran/CSV)
data_pc = {
    "Entry (6-8jt)": {
        "CPU": "Intel Core i3-12100F / Ryzen 3 4100",
        "GPU": "GTX 1650 / RX 6400",
        "RAM": "8GB DDR4 3200MHz",
        "PSU": "450W 80+ Bronze"
    },
    "Mid-Range (10-15jt)": {
        "CPU": "Intel Core i5-13400F / Ryzen 5 7600",
        "GPU": "RTX 4060 / RX 7600",
        "RAM": "16GB DDR5 5200MHz",
        "PSU": "550W - 650W 80+ Gold"
    },
    "High-End (>20jt)": {
        "CPU": "Intel Core i7-14700K / Ryzen 7 7800X3D",
        "GPU": "RTX 4070 Ti / RX 7900 XT",
        "RAM": "32GB DDR5 6000MHz",
        "PSU": "750W - 850W 80+ Gold"
    }
}

st.set_page_config(page_title="RakitPC Cerdas", page_icon="💻")

st.title("🖥️ Sistem Rekomendasi Rakit PC")
st.subheader("Bantu lu milih komponen sesuai dompet")

# Input User
budget = st.slider("Berapa budget lu? (Juta Rupiah)", 5, 30, 10)
kebutuhan = st.selectbox("Kebutuhan Utama:", ["Gaming", "Editing/Rendering", "Koding/Office"])

st.divider()

# Logic Penentuan Tier
if budget <= 9:
    tier = "Entry (6-8jt)"
elif 10 <= budget <= 18:
    tier = "Mid-Range (10-15jt)"
else:
    tier = "High-End (>20jt)"

# Output
st.header(f"Rekomendasi PC: {tier}")
res = data_pc[tier]

col1, col2 = st.columns(2)
with col1:
    st.info(f"**Processor:** \n{res['CPU']}")
    st.info(f"**Graphics Card:** \n{res['GPU']}")
with col2:
    st.success(f"**Memory (RAM):** \n{res['RAM']}")
    st.success(f"**Power Supply:** \n{res['PSU']}")

# Tips tambahan berdasarkan kebutuhan
st.warning("### 💡 Tips Pro:")
if kebutuhan == "Gaming":
    st.write("- Fokus ke GPU yang lebih kuat. \n- Pastikan monitor lu support Refresh Rate tinggi.")
elif kebutuhan == "Editing/Rendering":
    st.write("- Prioritaskan RAM besar (minimal 32GB) dan CPU banyak core. \n- Pake SSD NVMe yang kenceng buat scratch disk.")
else:
    st.write("- RAM 16GB udah lebih dari cukup. \n- Pake dual monitor buat produktivitas koding.")