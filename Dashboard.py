# Import Library
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Pengaturan Halaman
st.set_page_config(
    page_title="Dashboard Diamonds",
    page_icon="💎",
    layout="wide"
)

# Pengaturan Tampilan
st.markdown("""
<style>
.stApp {
    background-color: #111827;
    color: white;
}
.bg_kpi, .bg_box, .bg_bar, .bg_pie,
.bg_histogram, .bg_heatmap {
    background-color: #1f2937;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

sns.set_theme(style="darkgrid")

# Membaca Dataset
path = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv"
df_dashboard = pd.read_csv(path)

# Judul Dashboard
st.title("💎 Dashboard Analisis Data Diamonds")
st.caption("Visualisasi dan Eksplorasi Dataset Diamonds")

# Sidebar Filter
st.sidebar.header("Filter Dataset")

pilihan_cut = st.sidebar.multiselect(
    "Pilih Cut",
    options=df_dashboard["cut"].unique(),
    default=df_dashboard["cut"].unique()
)

pilihan_color = st.sidebar.multiselect(
    "Pilih Color",
    options=sorted(df_dashboard["color"].unique()),
    default=sorted(df_dashboard["color"].unique())
)

pilihan_clarity = st.sidebar.multiselect(
    "Pilih Clarity",
    options=sorted(df_dashboard["clarity"].unique()),
    default=sorted(df_dashboard["clarity"].unique())
)

carat_min = float(df_dashboard["carat"].min())
carat_max = float(df_dashboard["carat"].max())

rentang_carat = st.sidebar.slider(
    "Rentang Carat",
    min_value=carat_min,
    max_value=carat_max,
    value=(carat_min, carat_max)
)

# Proses Filter
df_filter = df_dashboard[
    (df_dashboard["cut"].isin(pilihan_cut)) &
    (df_dashboard["color"].isin(pilihan_color)) &
    (df_dashboard["clarity"].isin(pilihan_clarity)) &
    (df_dashboard["carat"] >= rentang_carat[0]) &
    (df_dashboard["carat"] <= rentang_carat[1])
]

if df_filter.empty:
    st.warning("Tidak ada data yang sesuai dengan filter.")
    st.stop()

# KPI Card
st.subheader("KPI Card")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="bg_kpi">', unsafe_allow_html=True)
    st.metric("Total Data", f"{len(df_filter):,}")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="bg_kpi">', unsafe_allow_html=True)
    st.metric("Rata-rata Harga", f"${df_filter['price'].mean():,.2f}")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="bg_kpi">', unsafe_allow_html=True)
    st.metric("Rata-rata Carat", f"{df_filter['carat'].mean():.2f}")
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="bg_kpi">', unsafe_allow_html=True)
    st.metric("Harga Tertinggi", f"${df_filter['price'].max():,}")
    st.markdown('</div>', unsafe_allow_html=True)

# Grafik Boxplot dan Barplot
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="bg_box">', unsafe_allow_html=True)
    st.subheader("Graph Boxplot")
    
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(
        data=df_filter,
        x="cut",
        y="price",
        ax=ax
    )
    ax.set_title("Distribusi Harga Berdasarkan Cut")
    ax.set_xlabel("Cut")
    ax.set_ylabel("Price")
    plt.xticks(rotation=30)
    st.pyplot(fig)
    plt.close(fig)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="bg_bar">', unsafe_allow_html=True)
    st.subheader("Graph Barplot")

    data_bar = (
        df_filter.groupby("cut", as_index=False)["price"]
        .mean()
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(
        data=data_bar,
        x="cut",
        y="price",
        ax=ax
    )
    ax.set_title("Rata-rata Harga Berdasarkan Cut")
    ax.set_xlabel("Cut")
    ax.set_ylabel("Rata-rata Price")
    plt.xticks(rotation=30)
    st.pyplot(fig)
    plt.close(fig)
    st.markdown('</div>', unsafe_allow_html=True)

# Grafik Pie Chart dan Histogram
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="bg_pie">', unsafe_allow_html=True)
    st.subheader("Graph Pie Chart")

    data_pie = df_filter["cut"].value_counts()

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(
        data_pie,
        labels=data_pie.index,
        autopct="%1.1f%%",
        startangle=90
    )
    ax.set_title("Persentase Jenis Cut Berlian")
    st.pyplot(fig)
    plt.close(fig)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="bg_histogram">', unsafe_allow_html=True)
    st.subheader("Graph Histogram")

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(
        data=df_filter,
        x="price",
        bins=30,
        kde=True,
        ax=ax
    )
    ax.set_title("Distribusi Harga Berlian")
    ax.set_xlabel("Price")
    ax.set_ylabel("Frekuensi")
    st.pyplot(fig)
    plt.close(fig)
    st.markdown('</div>', unsafe_allow_html=True)

# Grafik Heatmap
st.markdown('<div class="bg_heatmap">', unsafe_allow_html=True)
st.subheader("Graph Heatmap")

kolom_numerik = [
    "carat", "depth", "table",
    "price", "x", "y", "z"
]

korelasi = df_filter[kolom_numerik].corr()

fig, ax = plt.subplots(figsize=(9, 6))
sns.heatmap(
    korelasi,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax
)
ax.set_title("Korelasi Antarvariabel Numerik")
st.pyplot(fig)
plt.close(fig)

st.markdown('</div>', unsafe_allow_html=True)

# View Dataset
st.subheader("View Dataset")

with st.expander("Lihat Data Diamonds"):
    st.write("Jumlah Data:", len(df_filter))
    st.dataframe(df_filter, use_container_width=True)

# Informasi Dataset
st.subheader("Informasi Dataset")
st.write("Jumlah Baris:", df_filter.shape[0])
st.write("Jumlah Kolom:", df_filter.shape[1])
st.write("Nama Kolom:", list(df_filter.columns))
