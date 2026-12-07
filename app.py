
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import date

# ============================================================
# SHOPPOINT | INDONESIA E-COMMERCE INTELLIGENCE
# ============================================================
st.set_page_config(
    page_title="ShopPoint | E-Commerce Intelligence",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#07172D"
PANEL = "#0B203B"
PANEL_2 = "#102944"
BORDER = "rgba(115, 157, 211, .16)"
TEXT = "#E7F0FF"
MUTED = "#91A7C5"
CYAN = "#17C7B2"
BLUE = "#5B8DEF"
PURPLE = "#9B8CFF"
ORANGE = "#F4B860"
RED = "#FF6B81"
GREEN = "#27C7A5"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { color-scheme: dark; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: radial-gradient(circle at 78% 0%, #102747 0%, #07172D 42%, #061326 100%); color: #E7F0FF; }
[data-testid="stHeader"] { background: rgba(4,15,30,0.88); }
[data-testid="stSidebar"] { background: #061326; border-right: 1px solid rgba(105,150,210,.16); }
[data-testid="stSidebar"] > div { padding-top: 1.1rem; }
.block-container { padding-top: 1.3rem; padding-bottom: 2.2rem; max-width: 1600px; }
h1,h2,h3 { font-family: 'Manrope', sans-serif !important; letter-spacing: -.5px; color: #EAF2FF !important; }
p, label, span { color: inherit; }
div[data-testid="stMetric"] { background: transparent; }
div[data-testid="stSelectbox"] label, div[data-testid="stDateInput"] label, div[data-testid="stMultiSelect"] label { color:#A9BEDA !important; font-size: .82rem; font-weight:600; }
div[data-testid="stSelectbox"] > div > div, div[data-testid="stDateInput"] > div > div, div[data-testid="stMultiSelect"] > div > div {
 background:#0B203B !important; border:1px solid rgba(115,157,211,.25) !important; border-radius:10px !important;
}
div[data-testid="stTabs"] button { color:#A9BEDA !important; font-weight:700; }
div[data-testid="stTabs"] button[aria-selected="true"] { color:#20D6C0 !important; border-bottom-color:#20D6C0 !important; }
div[data-testid="stDataFrame"] { border:1px solid rgba(115,157,211,.18); border-radius:12px; overflow:hidden; }
.stDownloadButton button, .stButton button { border-radius:9px; font-weight:700; }
hr { border-color: rgba(115,157,211,.15); }
.brand { display:flex; align-items:center; gap:11px; padding:8px 4px 22px 4px; }
.brand-mark { width:38px; height:38px; border-radius:13px; background:linear-gradient(135deg,#20D6C0,#3478F6); display:flex; align-items:center; justify-content:center; font-size:20px; box-shadow:0 8px 25px #0d8caa55; }
.brand-name { font-family:Manrope,sans-serif; font-size:21px; font-weight:800; color:#EAF2FF; letter-spacing:-.7px; }
.brand-sub { color:#7893B7; font-size:10px; letter-spacing:1.5px; text-transform:uppercase; margin-top:-2px; }
.eyebrow { color:#22D5BE; font-size:11px; font-weight:800; letter-spacing:1.8px; text-transform:uppercase; }
.hero { background:linear-gradient(110deg,rgba(14,40,70,.96),rgba(8,26,49,.92)); border:1px solid rgba(100,151,220,.2); border-radius:16px; padding:22px 26px; box-shadow:0 12px 40px rgba(0,0,0,.14); margin-bottom:17px; }
.hero-title { font-family:Manrope,sans-serif; font-size:29px; line-height:1.2; font-weight:800; color:#EDF4FF; letter-spacing:-1px; }
.hero-caption { color:#8FA8C8; font-size:13px; margin-top:7px; }
.live-pill { display:inline-flex; align-items:center; gap:7px; padding:7px 11px; border-radius:30px; color:#39D9BC; background:rgba(23,199,178,.10); border:1px solid rgba(23,199,178,.24); font-size:11px; font-weight:700; }
.live-dot { width:7px; height:7px; border-radius:50%; background:#20D6B2; box-shadow:0 0 10px #20D6B2; }
.kpi { background:linear-gradient(145deg,rgba(15,40,68,.98),rgba(8,26,48,.98)); border:1px solid rgba(111,154,213,.17); border-radius:15px; padding:17px 18px 15px 18px; min-height:135px; box-shadow:0 8px 25px rgba(0,0,0,.13); }
.kpi-top { display:flex; align-items:center; justify-content:space-between; gap:8px; }
.kpi-label { color:#9CB1CE; font-size:12px; font-weight:600; }
.kpi-icon { width:32px; height:32px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:16px; }
.kpi-value { color:#F0F6FF; font-family:Manrope,sans-serif; font-weight:800; font-size:25px; letter-spacing:-.8px; margin-top:13px; }
.kpi-foot { color:#8FA8C8; font-size:11px; margin-top:5px; }
.section-head { display:flex; align-items:center; justify-content:space-between; margin:17px 0 10px; }
.section-title { color:#E5EEFC; font-family:Manrope,sans-serif; font-weight:800; font-size:16px; }
.section-note { color:#7892B4; font-size:11px; }
.panel { background:linear-gradient(145deg,rgba(12,33,58,.96),rgba(7,24,45,.96)); border:1px solid rgba(111,154,213,.16); border-radius:15px; padding:17px 18px 10px; box-shadow:0 8px 26px rgba(0,0,0,.12); }
.panel-title { color:#E5EEFC; font-weight:800; font-family:Manrope,sans-serif; font-size:15px; margin-bottom:2px; }
.panel-sub { color:#829AB9; font-size:11px; margin-bottom:10px; }
.insight { background:rgba(20,55,86,.55); border:1px solid rgba(23,199,178,.20); border-left:3px solid #17C7B2; padding:12px 14px; border-radius:10px; color:#BBD0E9; font-size:12px; }
.footer { color:#617B9F; font-size:10px; text-align:center; padding:20px 0 5px; letter-spacing:.3px; }
.small-muted { color:#7F98B9; font-size:11px; }
</style>
""", unsafe_allow_html=True)

# ------------------------- DATA ------------------------------
DATA_PATH = Path(__file__).parent / "data" / "all_months_clean.xlsx"

@st.cache_data(show_spinner="Memuat dataset transaksi...")
def load_data(path):
    d = pd.read_excel(path)
    d.columns = [str(c).strip() for c in d.columns]
    d["Waktu Pesanan Dibuat"] = pd.to_datetime(d["Waktu Pesanan Dibuat"], errors="coerce")
    numeric_cols = [
        "total_qty", "total_weight_gr", "total_returned_qty", "Total Diskon",
        "num_product_categories", "Ongkos Kirim Dibayar oleh Pembeli",
        "Estimasi Potongan Biaya Pengiriman", "Total Pembayaran", "Perkiraan Ongkos Kirim"
    ]
    for c in numeric_cols:
        if c in d.columns:
            d[c] = pd.to_numeric(d[c], errors="coerce").fillna(0)
    raw = d["Status Pesanan"].fillna("Tidak diketahui").astype(str).str.strip()
    d["Status Ringkas"] = "Status lainnya"
    d.loc[raw.eq("Selesai") | raw.str.startswith("Pesanan diterima, namun Pembeli"), "Status Ringkas"] = "Selesai"
    d.loc[raw.eq("Batal"), "Status Ringkas"] = "Batal"
    d.loc[raw.isin(["Sedang Dikirim", "Telah Dikirim"]), "Status Ringkas"] = "Dalam Pengiriman"
    d["Tanggal"] = d["Waktu Pesanan Dibuat"].dt.date
    d["Bulan"] = d["Waktu Pesanan Dibuat"].dt.to_period("M").astype(str)
    d["Tahun"] = d["Waktu Pesanan Dibuat"].dt.year
    d["Hari"] = d["Waktu Pesanan Dibuat"].dt.day_name()
    d["Jam"] = d["Waktu Pesanan Dibuat"].dt.hour
    return d

if not DATA_PATH.exists():
    st.error("File dataset tidak ditemukan. Pastikan file berada di folder data/all_months_clean.xlsx.")
    st.stop()

df_all = load_data(str(DATA_PATH))
df = df_all.dropna(subset=["Waktu Pesanan Dibuat"]).copy()
missing_dates = len(df_all) - len(df)

# ------------------------- SIDEBAR ---------------------------
with st.sidebar:
    st.markdown("""
    <div class="brand">
      <div class="brand-mark">◈</div>
      <div><div class="brand-name">ShopPoint</div><div class="brand-sub">Commerce intelligence</div></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="eyebrow">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio(
        "NAVIGATION",
        ["Overview", "Sales Analytics", "Shipping & Operations", "Data Explorer"],
        index=0,
        label_visibility="collapsed",
        format_func=lambda x: {"Overview":"◫  Executive Overview","Sales Analytics":"▥  Sales Analytics","Shipping & Operations":"⇄  Shipping & Operations","Data Explorer":"▤  Data Explorer"}[x],
    )
    st.divider()
    st.markdown('<div class="eyebrow">FILTERS</div>', unsafe_allow_html=True)
    min_date = df["Waktu Pesanan Dibuat"].min().date()
    max_date = df["Waktu Pesanan Dibuat"].max().date()
    date_range = st.date_input("Periode transaksi", value=(min_date, max_date), min_value=min_date, max_value=max_date, format="DD/MM/YYYY")
    categories = sorted(df["product_categories"].dropna().astype(str).unique())
    provinces = sorted(df["Provinsi"].dropna().astype(str).unique())
    statuses = ["Selesai", "Batal", "Dalam Pengiriman", "Status lainnya"]
    selected_categories = st.multiselect("Kategori produk", categories, default=[], placeholder="Semua kategori")
    selected_provinces = st.multiselect("Provinsi", provinces, default=[], placeholder="Semua provinsi")
    selected_status = st.multiselect("Status pesanan", statuses, default=[], placeholder="Semua status")
    st.divider()
    st.markdown('<div class="small-muted">DATA SOURCE</div>', unsafe_allow_html=True)
    st.markdown("**Indonesia E-Commerce**  \nSales & Shipping 2023–2025")
    st.caption(f"{len(df_all):,} baris sumber • {missing_dates:,} tanggal kosong".replace(",", "."))

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

f = df[(df["Waktu Pesanan Dibuat"].dt.date >= start_date) & (df["Waktu Pesanan Dibuat"].dt.date <= end_date)].copy()
if selected_categories:
    f = f[f["product_categories"].astype(str).isin(selected_categories)]
if selected_provinces:
    f = f[f["Provinsi"].astype(str).isin(selected_provinces)]
if selected_status:
    f = f[f["Status Ringkas"].isin(selected_status)]

# ------------------------- HELPERS ---------------------------
def rupiah(value, compact=False):
    value = float(value or 0)
    if compact:
        if abs(value) >= 1_000_000_000: return f"Rp{value/1_000_000_000:.2f} M"
        if abs(value) >= 1_000_000: return f"Rp{value/1_000_000:.1f} jt"
        if abs(value) >= 1_000: return f"Rp{value/1_000:.0f} rb"
    return "Rp" + f"{value:,.0f}".replace(",", ".")

def num(value):
    return f"{int(value):,}".replace(",", ".")

def panel_title(title, subtitle=""):
    st.markdown(f'<div class="section-head"><div class="section-title">{title}</div><div class="section-note">{subtitle}</div></div>', unsafe_allow_html=True)

def style_fig(fig, height=310, legend=True):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#AFC2DC", size=11),
        margin=dict(l=8,r=12,t=18,b=8),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    font=dict(size=10,color="#AFC2DC")) if legend else dict(visible=False),
        hoverlabel=dict(bgcolor="#102944", bordercolor="#31577D", font_color="#EAF2FF"),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="rgba(130,160,200,.15)", tickfont=dict(color="#8FA8C8"))
    fig.update_yaxes(showgrid=True, gridcolor="rgba(130,160,200,.10)", zeroline=False, tickfont=dict(color="#8FA8C8"))
    return fig

def kpi(label, value, foot, icon, color):
    st.markdown(f"""
    <div class="kpi">
      <div class="kpi-top"><div class="kpi-label">{label}</div>
      <div class="kpi-icon" style="background:{color}20;color:{color}">{icon}</div></div>
      <div class="kpi-value">{value}</div><div class="kpi-foot">{foot}</div>
    </div>""", unsafe_allow_html=True)

def empty_chart(message="Tidak ada data untuk filter yang dipilih."):
    st.info(message)

# Core metrics
completed = f[f["Status Ringkas"] == "Selesai"]
cancelled = f[f["Status Ringkas"] == "Batal"]
orders = f["order_id"].nunique()
completed_orders = completed["order_id"].nunique()
cancel_rate = (cancelled["order_id"].nunique() / orders * 100) if orders else 0
sales_value = completed["Total Pembayaran"].sum()
units = completed["total_qty"].sum()
avg_order = sales_value / completed_orders if completed_orders else 0

# ------------------------- HEADER ----------------------------
st.markdown(f"""
<div class="hero">
 <div style="display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap">
  <div><div class="eyebrow">INDONESIA • E-COMMERCE PERFORMANCE</div>
   <div class="hero-title">{page}</div>
   <div class="hero-caption">Monitor sales performance, order health, product mix, and delivery operations in one place.</div>
  </div>
  <div class="live-pill"><span class="live-dot"></span> DATASET CONNECTED</div>
 </div>
</div>
""", unsafe_allow_html=True)

st.markdown(f'<div class="small-muted" style="margin:0 0 12px 2px">PERIODE AKTIF: <b style="color:#DCEAFF">{start_date.strftime("%d %b %Y")} — {end_date.strftime("%d %b %Y")}</b> &nbsp; • &nbsp; {num(len(f))} transaksi terfilter</div>', unsafe_allow_html=True)

# ------------------------- OVERVIEW --------------------------
if page == "Overview":
    c1,c2,c3,c4 = st.columns(4, gap="medium")
    with c1: kpi("TOTAL ORDERS", num(orders), "Jumlah order unik pada filter aktif", "▣", BLUE)
    with c2: kpi("COMPLETED SALES VALUE", rupiah(sales_value, True), "Total pembayaran pesanan berstatus selesai", "↗", CYAN)
    with c3: kpi("UNITS SOLD", num(units), "Kuantitas dari pesanan berstatus selesai", "▦", PURPLE)
    with c4: kpi("CANCELLATION RATE", f"{cancel_rate:.1f}%", f"{num(cancelled['order_id'].nunique())} pesanan dibatalkan", "⊘", RED)

    left,right = st.columns([1.65,1], gap="medium")
    with left:
        panel_title("Sales Performance Trend", "Nilai pembayaran pesanan selesai per bulan")
        if not completed.empty:
            trend = completed.groupby("Bulan", as_index=False).agg(Sales=("Total Pembayaran","sum"), Orders=("order_id","nunique"))
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=trend["Bulan"], y=trend["Sales"], mode="lines+markers", name="Sales value",
                line=dict(color=CYAN,width=3,shape="spline"), marker=dict(size=6,color=CYAN),
                fill="tozeroy", fillcolor="rgba(23,199,178,.10)",
                customdata=trend[["Orders"]], hovertemplate="%{x}<br>Sales: Rp%{y:,.0f}<br>Orders: %{customdata[0]:,}<extra></extra>"))
            fig.update_yaxes(title="", tickprefix="Rp", tickformat="~s")
            fig.update_xaxes(title="", tickangle=-35)
            st.plotly_chart(style_fig(fig,320,False), use_container_width=True)
        else: empty_chart()
    with right:
        panel_title("Order Status Mix", "Komposisi status pesanan")
        if not f.empty:
            status = f.groupby("Status Ringkas")["order_id"].nunique().reset_index(name="Orders")
            fig = px.pie(status, names="Status Ringkas", values="Orders", hole=.72,
                         color="Status Ringkas",
                         color_discrete_map={"Selesai":CYAN,"Batal":RED,"Dalam Pengiriman":BLUE,"Status lainnya":ORANGE})
            fig.update_traces(textposition="outside", textinfo="percent", marker=dict(line=dict(color=NAVY,width=3)))
            fig.add_annotation(text=f"<b>{num(orders)}</b><br><span style='font-size:10px'>ORDERS</span>",showarrow=False,font=dict(size=19,color=TEXT))
            st.plotly_chart(style_fig(fig,320,False), use_container_width=True)
        else: empty_chart()

    left,right = st.columns([1.25,1], gap="medium")
    with left:
        panel_title("Top Product Categories", "10 kategori berdasarkan nilai pembayaran selesai")
        if not completed.empty:
            cat = completed.groupby("product_categories",as_index=False)["Total Pembayaran"].sum().nlargest(10,"Total Pembayaran").sort_values("Total Pembayaran")
            fig=px.bar(cat,x="Total Pembayaran",y="product_categories",orientation="h",text="Total Pembayaran",
                       color_discrete_sequence=[BLUE])
            fig.update_traces(texttemplate="Rp%{x:,.0f}",textposition="outside",cliponaxis=False)
            fig.update_xaxes(title="",showticklabels=False)
            fig.update_yaxes(title="",showgrid=False)
            st.plotly_chart(style_fig(fig,350,False),use_container_width=True)
        else: empty_chart()
    with right:
        panel_title("Top Provinces", "10 provinsi berdasarkan nilai pembayaran selesai")
        if not completed.empty:
            prov=completed.groupby("Provinsi",as_index=False)["Total Pembayaran"].sum().nlargest(10,"Total Pembayaran").sort_values("Total Pembayaran")
            fig=px.bar(prov,x="Total Pembayaran",y="Provinsi",orientation="h",color_discrete_sequence=[PURPLE])
            fig.update_xaxes(title="",tickprefix="Rp",tickformat="~s")
            fig.update_yaxes(title="",showgrid=False)
            st.plotly_chart(style_fig(fig,350,False),use_container_width=True)
        else: empty_chart()

    st.markdown('<div class="insight">ⓘ <b>Interpretasi:</b> Nilai penjualan pada dashboard dihitung dari kolom <i>Total Pembayaran</i> untuk pesanan yang dikelompokkan sebagai selesai. Ini bukan laba bersih karena dataset tidak menyediakan harga modal/biaya produk.</div>',unsafe_allow_html=True)

# ------------------------- SALES -----------------------------
elif page == "Sales Analytics":
    c1,c2,c3,c4=st.columns(4,gap="medium")
    with c1: kpi("SALES VALUE",rupiah(sales_value,True),"Pembayaran pesanan selesai","↗",CYAN)
    with c2: kpi("AVG. ORDER VALUE",rupiah(avg_order,True),"Nilai rata-rata per order selesai","◉",BLUE)
    with c3: kpi("TOTAL DISCOUNT",rupiah(completed["Total Diskon"].sum(),True),"Akumulasi diskon pada order selesai","％",ORANGE)
    with c4: kpi("RETURNED UNITS",num(completed["total_returned_qty"].sum()),"Jumlah unit retur tercatat","↩",RED)

    a,b=st.columns([1.6,1],gap="medium")
    with a:
        panel_title("Monthly Sales & Order Volume","Nilai penjualan dan jumlah order")
        if not completed.empty:
            m=completed.groupby("Bulan",as_index=False).agg(Sales=("Total Pembayaran","sum"),Orders=("order_id","nunique"))
            fig=go.Figure()
            fig.add_trace(go.Bar(x=m["Bulan"],y=m["Sales"],name="Sales",marker_color=BLUE,opacity=.88))
            fig.add_trace(go.Scatter(x=m["Bulan"],y=m["Orders"],name="Orders",mode="lines+markers",yaxis="y2",line=dict(color=CYAN,width=2.5)))
            fig.update_layout(yaxis=dict(title="",tickprefix="Rp",tickformat="~s"),yaxis2=dict(title="Orders",overlaying="y",side="right",showgrid=False))
            st.plotly_chart(style_fig(fig,340),use_container_width=True)
        else: empty_chart()
    with b:
        panel_title("Payment Methods","Jumlah transaksi berdasarkan metode")
        if not completed.empty:
            pay=completed.groupby("Metode Pembayaran",as_index=False)["order_id"].nunique().nlargest(8,"order_id")
            fig=px.bar(pay.sort_values("order_id"),x="order_id",y="Metode Pembayaran",orientation="h",color_discrete_sequence=[CYAN])
            fig.update_xaxes(title="Orders")
            fig.update_yaxes(title="",showgrid=False)
            st.plotly_chart(style_fig(fig,340,False),use_container_width=True)
        else: empty_chart()

    panel_title("Product Category Performance","Perbandingan kategori berdasarkan sales value, quantity, dan order")
    if not completed.empty:
        cat=completed.groupby("product_categories",as_index=False).agg(Sales=("Total Pembayaran","sum"),Units=("total_qty","sum"),Orders=("order_id","nunique"))
        cat=cat.sort_values("Sales",ascending=False)
        st.dataframe(cat.rename(columns={"product_categories":"Product category","Sales":"Sales value (Rp)","Units":"Units sold","Orders":"Orders"}),use_container_width=True,hide_index=True,
                     column_config={"Sales value (Rp)":st.column_config.NumberColumn(format="Rp %d"),"Units sold":st.column_config.NumberColumn(format="%d"),"Orders":st.column_config.NumberColumn(format="%d")})
    else: empty_chart()

# ------------------------- SHIPPING --------------------------
elif page == "Shipping & Operations":
    shipping_orders=f
    ship_cost=shipping_orders["Perkiraan Ongkos Kirim"].sum()
    buyer_ship=shipping_orders["Ongkos Kirim Dibayar oleh Pembeli"].sum()
    avg_weight=shipping_orders["total_weight_gr"].mean() if len(shipping_orders) else 0
    c1,c2,c3,c4=st.columns(4,gap="medium")
    with c1: kpi("EST. SHIPPING COST",rupiah(ship_cost,True),"Total perkiraan ongkos kirim","⇢",BLUE)
    with c2: kpi("BUYER SHIPPING PAID",rupiah(buyer_ship,True),"Ongkir dibayar oleh pembeli","⌁",CYAN)
    with c3: kpi("AVG. PACKAGE WEIGHT",f"{avg_weight/1000:.2f} kg","Rata-rata berat per order","▤",PURPLE)
    with c4: kpi("RETURNED UNITS",num(f["total_returned_qty"].sum()),"Total unit retur tercatat","↩",ORANGE)

    a,b=st.columns(2,gap="medium")
    with a:
        panel_title("Shipping Options","Distribusi pesanan berdasarkan opsi pengiriman")
        if not shipping_orders.empty:
            ship=shipping_orders.groupby("Opsi Pengiriman",as_index=False)["order_id"].nunique().nlargest(10,"order_id")
            fig=px.bar(ship.sort_values("order_id"),x="order_id",y="Opsi Pengiriman",orientation="h",color_discrete_sequence=[BLUE])
            fig.update_xaxes(title="Orders")
            fig.update_yaxes(title="",showgrid=False)
            st.plotly_chart(style_fig(fig,350,False),use_container_width=True)
        else: empty_chart()
    with b:
        panel_title("Order Status by Shipping Option","Status pesanan pada setiap opsi pengiriman")
        if not shipping_orders.empty:
            pivot=shipping_orders.groupby(["Opsi Pengiriman","Status Ringkas"])["order_id"].nunique().reset_index(name="Orders")
            top_ship=shipping_orders["Opsi Pengiriman"].value_counts().head(7).index
            pivot=pivot[pivot["Opsi Pengiriman"].isin(top_ship)]
            fig=px.bar(pivot,x="Opsi Pengiriman",y="Orders",color="Status Ringkas",barmode="stack",
                       color_discrete_map={"Selesai":CYAN,"Batal":RED,"Dalam Pengiriman":BLUE,"Status lainnya":ORANGE})
            fig.update_xaxes(title="",tickangle=-25)
            fig.update_yaxes(title="")
            st.plotly_chart(style_fig(fig,350),use_container_width=True)
        else: empty_chart()

    a,b=st.columns(2,gap="medium")
    with a:
        panel_title("Order Activity by Hour","Waktu pembuatan pesanan")
        if not shipping_orders.empty:
            hour=shipping_orders.groupby("Jam")["order_id"].nunique().reindex(range(24),fill_value=0).reset_index()
            fig=px.area(hour,x="Jam",y="order_id",markers=True,color_discrete_sequence=[PURPLE])
            fig.update_xaxes(title="Hour of day",dtick=2)
            fig.update_yaxes(title="Orders")
            st.plotly_chart(style_fig(fig,280,False),use_container_width=True)
        else: empty_chart()
    with b:
        panel_title("Cancellation Reasons","Alasan pembatalan yang tercatat")
        reasons=cancelled["Alasan Pembatalan"].fillna("Tidak dicantumkan").replace("", "Tidak dicantumkan").value_counts().head(8).reset_index()
        reasons.columns=["Reason","Orders"]
        if len(reasons):
            fig=px.bar(reasons.sort_values("Orders"),x="Orders",y="Reason",orientation="h",color_discrete_sequence=[RED])
            fig.update_xaxes(title="Orders")
            fig.update_yaxes(title="",showgrid=False)
            st.plotly_chart(style_fig(fig,280,False),use_container_width=True)
        else: empty_chart("Tidak ada pesanan batal pada filter aktif.")

    st.markdown('<div class="insight">ⓘ <b>Catatan operasional:</b> Kolom ongkos kirim pada dataset merupakan nilai perkiraan dan nilai yang dibayar pembeli. Keduanya tidak otomatis sama dengan biaya aktual yang ditanggung penjual atau kurir.</div>',unsafe_allow_html=True)

# ------------------------- DATA EXPLORER ---------------------
elif page == "Data Explorer":
    c1,c2,c3=st.columns(3,gap="medium")
    with c1: kpi("FILTERED ROWS",num(len(f)),"Baris sesuai filter aktif","▤",BLUE)
    with c2: kpi("UNIQUE ORDERS",num(f["order_id"].nunique()),"Order ID unik","▣",CYAN)
    with c3: kpi("MISSING ORDER DATE",num(missing_dates),"Baris tanpa tanggal dari dataset asli","!",ORANGE)

    st.markdown('<div class="section-head"><div class="section-title">Transaction Records</div><div class="section-note">Search, inspect, and export the filtered dataset</div></div>',unsafe_allow_html=True)
    search=st.text_input("Cari order ID / kategori / kota / provinsi",placeholder="Contoh: ORD_00001, Celengan, JAWA BARAT")
    view=f.copy()
    if search:
        mask=pd.Series(False,index=view.index)
        for col in ["order_id","product_categories","Kota/Kabupaten","Provinsi","Status Pesanan"]:
            mask=mask | view[col].astype(str).str.contains(search,case=False,na=False)
        view=view[mask]
    display_cols=["order_id","Waktu Pesanan Dibuat","product_categories","total_qty","Total Pembayaran","Status Pesanan","Opsi Pengiriman","Metode Pembayaran","Kota/Kabupaten","Provinsi"]
    st.caption(f"Menampilkan {num(len(view))} baris")
    st.dataframe(view[display_cols].sort_values("Waktu Pesanan Dibuat",ascending=False),use_container_width=True,hide_index=True,
                 column_config={"Waktu Pesanan Dibuat":st.column_config.DatetimeColumn(format="DD MMM YYYY, HH:mm"),"Total Pembayaran":st.column_config.NumberColumn(format="Rp %d"),"total_qty":st.column_config.NumberColumn(format="%d")})
    csv=view.to_csv(index=False).encode("utf-8-sig")
    st.download_button("⬇  Download filtered data (CSV)",data=csv,file_name="shoppoint_filtered_transactions.csv",mime="text/csv",use_container_width=False)

# ------------------------- FOOTER ----------------------------
st.markdown('<div class="footer">SHOPPOINT ANALYTICS • INDONESIA E-COMMERCE SALES & SHIPPING 2023–2025 • BUILT WITH STREAMLIT & PLOTLY</div>',unsafe_allow_html=True)
