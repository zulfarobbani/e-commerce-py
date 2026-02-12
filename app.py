import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS untuk tampilan profesional
st.markdown("""
    <style>
    .main { background-color: #f9fbff; }
    div[data-testid="stMetricValue"] { font-size: 28px; color: #1E3A8A; }
    div[data-testid="stExpander"] { border: 1px solid #1E3A8A; border-radius: 8px; }
    </style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD DATA
# ============================================================
@st.cache_data
def load_data():
    # Pastikan file CSV berada di folder 'data/'
    orders = pd.read_csv("data/orders_dataset.csv")
    items = pd.read_csv("data/order_items_dataset.csv")
    products = pd.read_csv("data/products_dataset.csv")
    customers = pd.read_csv("data/customers_dataset.csv")
    payments = pd.read_csv("data/order_payments_dataset.csv")
    translation = pd.read_csv("data/product_category_name_translation.csv")

    orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])

    df = items.merge(products, on='product_id')
    df = df.merge(translation, on='product_category_name')
    df = df.merge(orders, on='order_id')

    return df, customers, payments, orders

df_all, customers, payments, orders_raw = load_data()

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.title("🧭 Navigasi")
    selection = st.radio(
        "Pilih Halaman:",
        [
            "Overview",
            "Kategori Produk dengan Pendapatan Tertinggi",
            "Kategori Produk Paling Sering Muncul",
            "Tingkat Keberhasilan Pemenuhan Pesanan",
            "Metode Pembayaran Paling Populer",
            "Kota dengan Jumlah Transaksi Terbanyak",
            "Rata-rata Penjualan Produk Cool Stuff (3 Tahun)",
            "🚀 Insight & Kesimpulan"
        ]
    )
    st.markdown("---")
    st.info("**Anggota Kelompok:**\n- 10124329 - Abidzar Al Ghifari\n- 10124904 - Ariel Pedrosa\n- 10124903 - Didit Setiana\n- 10124163 - Iqbal Sheva Maulana\n- 10124902 - Shevia Rinjani\n- 10124906 - Zulfa Robbani Satianingislam")

# ============================================================
# 1. OVERVIEW
# ============================================================
if selection == "Overview":
    st.header("1. 🧩 Overview Performa E-Commerce")

    st.markdown("""
    Halaman ini menyajikan gambaran umum performa Olist E-Commerce, 
    mencakup total pendapatan, volume pesanan, serta cakupan wilayah pelanggan.
    """)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"R$ {df_all['price'].sum():,.2f}")
    col2.metric("Total Orders", f"{orders_raw.shape[0]:,}")
    col3.metric("Total Cities", f"{customers['customer_city'].nunique():,}")

    df_all['month_year'] = df_all['order_purchase_timestamp'].dt.to_period('M').astype(str)
    trend = df_all.groupby('month_year')['price'].sum().reset_index()

    fig = px.area(trend, x='month_year', y='price', title="Tren Penjualan Bulanan", color_discrete_sequence=['#1E3A8A'])
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Pola penjualan menunjukkan fluktuasi yang relatif konsisten, mengindikasikan adanya pengaruh musiman 
    serta aktivitas promosi tertentu pada periode waktu tertentu.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Analisis lanjutan seperti *month-over-month* dan *year-over-year growth* dapat membantu 
        mengidentifikasi periode pertumbuhan tertinggi serta menjadi dasar evaluasi strategi pemasaran.
        """)

# ============================================================
# 2. DIDIT SETIANA
# ============================================================
elif selection == "Kategori Produk dengan Pendapatan Tertinggi":
    st.header("2. 📈 Kategori Produk dengan Pendapatan Tertinggi")
    st.markdown("**Penganalisis:** 10124903 - Didit Setiana")

    st.markdown("""
    Analisis ini bertujuan untuk mengidentifikasi kategori produk yang memberikan 
    kontribusi pendapatan terbesar terhadap total penjualan.
    """)

    res = df_all.groupby('product_category_name_english')['price'].sum().nlargest(10).reset_index()
    res.columns = ['Category', 'Revenue']

    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.bar(res, x='Revenue', y='Category', orientation='h', color='Revenue', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(res, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Kategori **Health & Beauty** mendominasi pendapatan, mencerminkan permintaan yang stabil 
    serta kecenderungan pembelian berulang.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Fokus pada kategori ini dapat menjadi strategi jangka menengah melalui optimalisasi promosi, 
        pengelolaan stok, serta analisis perilaku pelanggan berbasis *customer segmentation*.
        """)

# ============================================================
# 3. ARIEL PEDROSA
# ============================================================
elif selection == "Kategori Produk Paling Sering Muncul":
    st.header("3. 📦 Kategori Produk Paling Sering Dibeli")
    st.markdown("**Penganalisis:** 10124904 - Ariel Pedrosa")

    st.markdown("""
    Analisis ini mengamati frekuensi kemunculan kategori produk dalam transaksi 
    untuk memahami pola permintaan pelanggan.
    """)

    res = df_all['product_category_name_english'].value_counts().nlargest(10).reset_index()
    res.columns = ['Category', 'Total']

    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.bar(res, x='Total', y='Category', orientation='h', color='Total', color_continuous_scale='Reds')
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(res, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Kategori **Bed Bath Table** memiliki volume transaksi tertinggi, namun tidak selalu sejalan 
    dengan kontribusi pendapatan yang besar.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Diperlukan analisis lanjutan antara volume penjualan, harga rata-rata, dan margin keuntungan 
        untuk menghindari risiko overstock pada kategori ber-margin rendah.
        """)

# ============================================================
# 4. ABIDZAR
# ============================================================
elif selection == "Tingkat Keberhasilan Pemenuhan Pesanan":
    st.header("4. ✔️ Efektivitas Pemenuhan Pesanan (Order Success Rate)")
    st.markdown("**Penganalisis:** 10124329 - Abidzar Al Ghifari")

    st.markdown("""
    Analisis ini bertujuan untuk mengevaluasi efektivitas sistem dalam menyelesaikan pesanan 
    serta mengidentifikasi rasio keberhasilan dibandingkan dengan kendala transaksi.
    """)

    res = orders_raw['order_status'].value_counts().reset_index()
    res.columns = ['Status', 'Total']

    col1, col2 = st.columns([2, 1])
    with col1:
        # Menggunakan warna yang lebih bermakna (Biru untuk Delivered, Merah untuk Canceled)
        fig = px.pie(res, values='Total', names='Status', hole=0.4,
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(res, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Tingkat keberhasilan pemenuhan pesanan sangat tinggi (didominasi oleh status **Delivered**). 
    Namun, terdapat sebagian kecil pesanan dengan status **Canceled** dan **Unavailable** yang menunjukkan adanya hambatan dalam ketersediaan stok atau pembatalan transaksi.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Fokus utama untuk meningkatkan performa adalah menekan angka pesanan *Unavailable* dengan 
        sinkronisasi inventori yang lebih akurat dan mempercepat proses validasi pada status 
        *Invoiced* agar tidak berujung pada pembatalan oleh pelanggan.
        """)
        
# ============================================================
# 5. IQBAL SHEVA
# ============================================================
elif selection == "Metode Pembayaran Paling Populer":
    st.header("5. 💳 Preferensi Metode Pembayaran Pelanggan")
    st.markdown("**Penganalisis:** 10124163 - Iqbal Sheva Maulana")

    st.markdown("""
    Analisis ini bertujuan untuk memahami preferensi pelanggan dalam memilih metode pembayaran 
    saat menyelesaikan transaksi di platform.
    """)

    res = payments['payment_type'].value_counts().reset_index()
    res.columns = ['Metode', 'Total']

    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.pie(res, values='Total', names='Metode', hole=0.5)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(res, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Metode **Credit Card** mendominasi transaksi secara mutlak, menunjukkan ketergantungan 
    pelanggan terhadap fleksibilitas pembayaran dan fitur cicilan.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Optimalisasi promosi untuk metode pembayaran alternatif dapat membantu menurunkan 
        ketergantungan pada satu metode utama serta memperluas inklusi opsi pembayaran.
        """)

# ============================================================
# 6. SHEVIA RINJANI
# ============================================================
elif selection == "Kota dengan Jumlah Transaksi Terbanyak":
    st.header("6. 🏙️ Kota dengan Volume Transaksi Tertinggi")
    st.markdown("**Penganalisis:** 10124902 - Shevia Rinjani")

    st.markdown("""
    Analisis ini memetakan distribusi geografis transaksi pelanggan untuk mengidentifikasi 
    wilayah dengan aktivitas ekonomi e-commerce tertinggi.
    """)

    res = customers['customer_city'].value_counts().nlargest(10).reset_index()
    res.columns = ['Kota', 'Total']

    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.bar(res, x='Total', y='Kota', orientation='h', color='Total', color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(res, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Kota **São Paulo** menjadi pusat gravitasi utama transaksi, mencerminkan konsentrasi 
    populasi dan kematangan infrastruktur digital di wilayah tersebut.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Analisis biaya logistik dan waktu pengiriman per wilayah dapat dimanfaatkan untuk menentukan 
        lokasi gudang regional (*hub*) serta optimalisasi jalur distribusi di luar wilayah utama.
        """)

# ============================================================
# 7. ZULFA ROBBANI
# ============================================================
elif selection == "Rata-rata Penjualan Produk Cool Stuff (3 Tahun)":
    st.header("7. ⏳️ Tren Penjualan Produk Cool Stuff")
    st.markdown("**Penganalisis:** 10124906 - Zulfa Robbani Satianingislam")

    st.markdown("""
    Analisis ini mengamati tren penjualan kategori *Cool Stuff* dari waktu ke waktu 
    untuk melihat pola pertumbuhan dan stabilitas kategori niche.
    """)

    cool = df_all[df_all['product_category_name_english'] == 'cool_stuff'].copy()
    cool['year'] = cool['order_purchase_timestamp'].dt.year
    penjualan_tahunan = cool.groupby('year')['price'].sum().reset_index()

    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.line(penjualan_tahunan, x='year', y='price', markers=True)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.dataframe(penjualan_tahunan, use_container_width=True)

    st.markdown("""
    ### 🔍 Insight Utama
    Penjualan kategori ini relatif stabil dengan fluktuasi tertentu, mengindikasikan 
    permintaan yang konsisten namun tetap sensitif terhadap perubahan tren gaya hidup.
    """)

    with st.expander("✨ Implikasi & Rekomendasi"):
        st.markdown("""
        Analisis *seasonality* serta peramalan penjualan (*forecasting*) sangat disarankan 
        untuk membantu perencanaan stok dan efisiensi kampanye pemasaran.
        """)

# ============================================================
# 8. FINAL INSIGHT
# ============================================================
elif selection == "🚀 Insight & Kesimpulan":
    st.header("8. 🚀 Insight & Kesimpulan Akhir")
    st.balloons()

    st.markdown("""
    ### Kesimpulan Utama
    - **Dominasi Kategori:** Pendapatan bisnis didorong kuat oleh kategori kebutuhan sehari-hari dan kecantikan.
    - **Konsentrasi Geografis:** Aktivitas transaksi terkonsentrasi di wilayah ekonomi utama seperti São Paulo.
    - **Perilaku Pembayaran:** Kartu kredit tetap menjadi instrumen pembayaran paling krusial bagi pelanggan.
    - **Bottleneck Logistik:** Efisiensi penyiapan barang oleh penjual menjadi faktor penentu ketepatan waktu pengiriman.

    ### Rekomendasi Strategis
    1. **Optimalisasi Rantai Pasok:** Fokus pada pengurangan waktu proses internal penjual melalui monitoring SLA yang ketat.
    2. **Diversifikasi Pasar:** Memperluas jangkauan logistik dan promosi ke wilayah di luar São Paulo untuk pertumbuhan basis pelanggan.
    3. **Pemanfaatan Data:** Menerapkan analisis prediktif untuk manajemen inventori guna mendukung pengambilan keputusan yang lebih akurat.
    """)
