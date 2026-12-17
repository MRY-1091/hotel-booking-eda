from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Hotel Booking Demand EDA", layout="wide")


@st.cache_data
def load_data():
    path = Path(__file__).parent / "data" / "hotel_bookings.csv"
    df = pd.read_csv(path)
    df = df.drop_duplicates()

    df = df.drop(columns=["company"])
    df["agent"] = df["agent"].fillna(0).astype(int)
    df["country"] = df["country"].fillna("Unknown")
    df["children"] = df["children"].fillna(0).astype(int)

    df["total_tamu"] = df["adults"] + df["children"] + df["babies"]
    df["total_malam"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df = df[(df["total_tamu"] > 0) & (df["adr"] >= 0) & (df["adr"] < 5000)]
    df = df.drop_duplicates()

    urutan_bulan = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    df["arrival_date_month"] = pd.Categorical(
        df["arrival_date_month"], categories=urutan_bulan, ordered=True
    )
    return df


df_clean = load_data()

st.sidebar.header("Filter Data")
pilihan_hotel = st.sidebar.multiselect(
    "Jenis Hotel",
    options=sorted(df_clean["hotel"].unique()),
    default=sorted(df_clean["hotel"].unique())
)
pilihan_tahun = st.sidebar.multiselect(
    "Tahun Kedatangan",
    options=sorted(df_clean["arrival_date_year"].unique()),
    default=sorted(df_clean["arrival_date_year"].unique())
)

data_filter = df_clean[
    df_clean["hotel"].isin(pilihan_hotel) & df_clean["arrival_date_year"].isin(pilihan_tahun)
]

st.title("Analisis Hotel Booking Demand")
st.write("Sumber data: hotel_bookings.csv (Kaggle). Catatan: hanya tahun 2016 yang memiliki data 12 bulan penuh.")

if data_filter.empty:
    st.warning("Pilih minimal satu jenis hotel dan satu tahun.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Booking", f"{len(data_filter):,}")
col2.metric("Tingkat Batal", f"{data_filter['is_canceled'].mean() * 100:.2f}%")
col3.metric("Rata-rata ADR", f"{data_filter['adr'].mean():.2f}")
col4.metric("Rata-rata Lead Time", f"{data_filter['lead_time'].mean():.1f} hari")

st.divider()

kiri, kanan = st.columns(2)

with kiri:
    st.subheader("Tingkat Pembatalan per Tipe Deposit")
    tabel_deposit = data_filter.groupby(["hotel", "deposit_type"])["is_canceled"].mean().reset_index()
    tabel_deposit["is_canceled"] = tabel_deposit["is_canceled"] * 100
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.barplot(data=tabel_deposit, x="deposit_type", y="is_canceled", hue="hotel", ax=ax1)
    ax1.set_xlabel("Tipe Deposit")
    ax1.set_ylabel("Persen Batal (%)")
    plt.tight_layout()
    st.pyplot(fig1)
    plt.close(fig1)

with kanan:
    st.subheader("Rata-rata ADR per Bulan (sesuai filter tahun)")
    bulanan = data_filter.groupby(["arrival_date_month", "hotel"], observed=True)["adr"].mean().reset_index()
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.lineplot(data=bulanan, x="arrival_date_month", y="adr", hue="hotel", marker="o", ax=ax2)
    ax2.set_xlabel("Bulan")
    ax2.set_ylabel("Rata-rata ADR")
    ax2.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

st.subheader("Tingkat Pembatalan per Segmen Pasar")
segmen = data_filter.groupby("market_segment")["is_canceled"].agg(
    jumlah_booking="count",
    persen_batal="mean"
).reset_index()
segmen["persen_batal"] = segmen["persen_batal"] * 100
segmen = segmen.sort_values("jumlah_booking", ascending=False)

fig3, ax3 = plt.subplots(figsize=(10, 4))
sns.barplot(data=segmen, x="market_segment", y="persen_batal", ax=ax3)
ax3.set_xlabel("Market Segment")
ax3.set_ylabel("Persen Batal (%)")
ax3.tick_params(axis="x", rotation=25)
plt.tight_layout()
st.pyplot(fig3)
plt.close(fig3)

st.divider()
st.subheader("Ringkasan Insight (Keseluruhan Data Bersih)")
st.markdown("""
- Dari 87.221 data bersih, tingkat pembatalan keseluruhan adalah 27,53% (City Hotel 30,10% dan Resort Hotel 23,49%).
- Booking yang dibatalkan cenderung dibuat lebih jauh hari; median `lead_time` naik dari 40 ke 75 hari di City Hotel dan dari 34 ke 91 hari di Resort Hotel.
- Pada tahun 2016, puncak pemesanan kedua hotel terjadi di Agustus (City Hotel 2.808 booking, Resort Hotel 1.607 booking). ADR tertinggi Resort Hotel terjadi di Agustus (191,92) dan City Hotel di September (126,34).
- Segmen `Online TA` menyumbang booking terbanyak (51.550) sekaligus tingkat pembatalan tinggi (35,39%), sedangkan `Direct` (14,75%), `Offline TA/TO` (14,84%), dan `Corporate` (12,13%) jauh lebih rendah.
- Tipe deposit `Non Refund` mencatat angka batal sangat tinggi (97,16% di City Hotel dan 83,94% di Resort Hotel), sehingga perlu dicek lebih lanjut pada sistem pencatatan hotel.
""")