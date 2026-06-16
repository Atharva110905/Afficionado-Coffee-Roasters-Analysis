# ============================================================
# Afficionado Coffee Roasters – Streamlit Dashboard (v3 PREMIUM)
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Afficionado Coffee Roasters",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&family=Playfair+Display:wght@700;800&display=swap');

/* ── BASE ── */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    background-attachment: fixed;
}
.block-container { padding: 3rem 2rem 1rem 2rem; }
header[data-testid="stHeader"] { background: rgba(15,12,41,0.97) !important; border-bottom: 1px solid rgba(255,255,255,0.06); }

/* ── SIDEBAR ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}
section[data-testid="stSidebar"] * { color: #e0e0ff !important; }
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMultiSelect label,
section[data-testid="stSidebar"] .stSlider label,
section[data-testid="stSidebar"] .stRadio label { color: #a0aec0 !important; font-size: 0.78rem !important; text-transform: uppercase; letter-spacing: 0.06em; }

/* ── KPI CARDS ── */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 16px;
    padding: 18px 22px;
    backdrop-filter: blur(10px);
    transition: transform 0.2s;
}
[data-testid="metric-container"]:hover { transform: translateY(-2px); }
[data-testid="metric-container"] label {
    color: #a0aec0 !important;
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="metric-container"] [data-testid="metric-value"] {
    color: #ffffff !important;
    font-size: 1.75rem !important;
    font-weight: 800 !important;
    font-family: 'Inter', sans-serif !important;
}

/* ── SECTION LABELS ── */
.sec-label {
    font-family: 'Inter', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #a0aec0;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.sec-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(255,255,255,0.08);
}

/* ── EXPANDER ── */
.streamlit-expanderHeader { color: #a0aec0 !important; }

/* ── DIVIDER ── */
hr { border-color: rgba(255,255,255,0.06) !important; }

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #1a1a2e; }
::-webkit-scrollbar-thumb { background: #4a4a8a; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── LOAD DATA ─────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\Users\Atharva More\Desktop\UM P2\Afficionado Coffee Roasters.xlsx - Transactions.csv")
    df["revenue"] = df["transaction_qty"] * df["unit_price"]
    df["time_parsed"] = pd.to_datetime(df["transaction_time"], format="%H:%M:%S")
    df["hour"] = df["time_parsed"].dt.hour
    df = df.sort_values("transaction_id").reset_index(drop=True)
    start = pd.Timestamp("2025-01-01")
    df["transaction_date"] = start + pd.to_timedelta(
        (df["transaction_id"] / df["transaction_id"].max() * 364).astype(int), unit="D"
    )
    df["day_of_week"] = df["transaction_date"].dt.day_name()
    df["week_number"] = df["transaction_date"].dt.isocalendar().week.astype(int)
    df["month"] = df["transaction_date"].dt.month_name()
    def bucket(h):
        if 6<=h<=11: return "Morning (6–11)"
        elif 12<=h<=16: return "Afternoon (12–16)"
        elif 17<=h<=21: return "Evening (17–21)"
        else: return "Late Hours"
    df["time_bucket"] = df["hour"].apply(bucket)
    return df

df = load_data()

# ── CHART BASE LAYOUT ─────────────────────────────────────────
def base_layout(h=320):
    return dict(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#cbd5e0", family="Inter, sans-serif", size=11),
        margin=dict(t=15, b=35, l=10, r=15),
        height=h,
        xaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(255,255,255,0.08)",
                   tickfont=dict(color="#718096", size=10)),
        yaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(255,255,255,0.08)",
                   tickfont=dict(color="#718096", size=10)),
    )

# ── SIDEBAR ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 0.5rem;'>
        <div style='font-size:2.5rem;'>☕</div>
        <div style='font-family:Inter; font-weight:800; font-size:1rem; color:#e0e0ff; letter-spacing:0.05em;'>AFFICIONADO</div>
        <div style='font-size:0.65rem; color:#718096; letter-spacing:0.12em;'>ANALYTICS DASHBOARD</div>
    </div>
    <hr style='border-color:rgba(255,255,255,0.08); margin: 0.8rem 0;'>
    """, unsafe_allow_html=True)

    all_stores = ["All Stores"] + sorted(df["store_location"].unique().tolist())
    selected_store = st.selectbox("Store Location", all_stores)

    day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    selected_days = st.multiselect("Day of Week", day_order, default=day_order)

    hour_range = st.slider("Hour Range", 6, 20, (6, 20))
    metric_toggle = st.radio("Metric", ["Revenue ($)", "Transaction Count"])

    st.markdown("<hr style='border-color:rgba(255,255,255,0.06);'>", unsafe_allow_html=True)
    st.markdown("""
    <div style='font-size:0.72rem; color:#4a5568; line-height:1.8;'>
    📊 149,116 transactions<br>
    📅 Jan – Dec 2025<br>
    🏪 3 NYC locations
    </div>
    """, unsafe_allow_html=True)

# ── FILTER ────────────────────────────────────────────────────
filtered = df.copy()
if selected_store != "All Stores":
    filtered = filtered[filtered["store_location"] == selected_store]
if selected_days:
    filtered = filtered[filtered["day_of_week"].isin(selected_days)]
filtered = filtered[(filtered["hour"] >= hour_range[0]) & (filtered["hour"] <= hour_range[1])]

# ── HEADER ────────────────────────────────────────────────────
st.markdown("""
<div style='margin-bottom: 1.5rem;'>
  <div style='font-family:"Playfair Display", Georgia, serif; font-size:2.4rem; font-weight:800;
              background: linear-gradient(90deg, #f6d365, #fda085);
              -webkit-background-clip: text; -webkit-text-fill-color: transparent;
              line-height:1.2; margin-bottom:4px;'>
    ☕ Afficionado Coffee Roasters
  </div>
  <div style='color:#718096; font-family:Inter,sans-serif; font-size:0.88rem; letter-spacing:0.04em;'>
    Sales Trend & Time-Based Performance Dashboard — 2025
  </div>
</div>
""", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────
total_rev = filtered["revenue"].sum()
total_txn = len(filtered)
avg_val   = filtered["revenue"].mean() if not filtered.empty else 0
peak_hour = int(filtered.groupby("hour")["transaction_id"].count().idxmax()) if not filtered.empty else 0
top_cat   = filtered.groupby("product_category")["revenue"].sum().idxmax() if not filtered.empty else "N/A"

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("💰 Total Revenue",   f"${total_rev:,.0f}")
k2.metric("🧾 Transactions",    f"{total_txn:,}")
k3.metric("💵 Avg Order Value", f"${avg_val:.2f}")
k4.metric("🕐 Peak Hour",       f"{peak_hour}:00 AM")
k5.metric("🏆 Top Category",    top_cat)

st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)

# ── ROW 1: TREND + DOW ───────────────────────────────────────
c1, c2 = st.columns([2,1], gap="medium")

with c1:
    st.markdown('<div class="sec-label">📈 Daily Revenue Trend</div>', unsafe_allow_html=True)
    daily = filtered.groupby("transaction_date").agg(
        revenue=("revenue","sum"), txn=("transaction_id","count")
    ).reset_index()
    y = "revenue" if metric_toggle=="Revenue ($)" else "txn"

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=daily["transaction_date"], y=daily[y],
        mode="lines",
        line=dict(color="#f6d365", width=1.8),
        fill="tozeroy",
        fillcolor="rgba(246,211,101,0.08)",
        name="Daily Revenue",
        hovertemplate="<b>%{x}</b><br>$%{y:,.0f}<extra></extra>"
    ))
    # Add 30-day rolling average
    daily["rolling"] = daily[y].rolling(30, min_periods=1).mean()
    fig.add_trace(go.Scatter(
        x=daily["transaction_date"], y=daily["rolling"],
        mode="lines", line=dict(color="#fda085", width=2, dash="dot"),
        name="30-day avg", hoverinfo="skip"
    ))
    layout = base_layout(320)
    layout["legend"] = dict(font=dict(color="#718096", size=10), bgcolor="rgba(0,0,0,0)")
    layout["showlegend"] = True
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.markdown('<div class="sec-label">📅 Day of Week</div>', unsafe_allow_html=True)
    dow = filtered.groupby("day_of_week").agg(
        revenue=("revenue","sum"), txn=("transaction_id","count")
    ).reindex(day_order).reset_index()
    y2 = "revenue" if metric_toggle=="Revenue ($)" else "txn"
    days_short = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

    fig2 = go.Figure(go.Bar(
        x=days_short, y=dow[y2],
        marker=dict(
            color=dow[y2],
            colorscale=[[0,"#667eea"],[0.5,"#764ba2"],[1,"#f64f59"]],
            line=dict(width=0)
        ),
        text=dow[y2].apply(lambda x: f"${x/1000:.0f}k" if metric_toggle=="Revenue ($)" else f"{x/1000:.0f}k"),
        textposition="outside",
        textfont=dict(color="#a0aec0", size=9),
        hovertemplate="<b>%{x}</b><br>$%{y:,.0f}<extra></extra>"
    ))
    layout2 = base_layout(320)
    layout2["yaxis"]["showgrid"] = False
    layout2["xaxis"]["showgrid"] = False
    fig2.update_layout(**layout2)
    st.plotly_chart(fig2, use_container_width=True)

# ── ROW 2: HOURLY + HEATMAP ──────────────────────────────────
c3, c4 = st.columns([1,2], gap="medium")

with c3:
    st.markdown('<div class="sec-label">⏰ Hourly Demand Curve</div>', unsafe_allow_html=True)
    hourly = filtered.groupby("hour").agg(
        revenue=("revenue","sum"), txn=("transaction_id","count")
    ).reset_index()
    y3 = "revenue" if metric_toggle=="Revenue ($)" else "txn"

    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=hourly["hour"], y=hourly[y3],
        mode="lines+markers",
        line=dict(color="#43e97b", width=2.5),
        marker=dict(
            color=hourly[y3],
            colorscale=[[0,"#38f9d7"],[1,"#43e97b"]],
            size=8, line=dict(color="#0f0c29", width=1.5)
        ),
        fill="tozeroy",
        fillcolor="rgba(67,233,123,0.07)",
        hovertemplate="<b>%{x}:00</b><br>$%{y:,.0f}<extra></extra>"
    ))
    fig3.update_layout(**base_layout(320))
    fig3.update_xaxes(tickvals=list(range(6,21,2)))
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    st.markdown('<div class="sec-label">🗺️ Revenue Heatmap — Store × Hour</div>', unsafe_allow_html=True)
    heat = filtered.groupby(["store_location","hour"])["revenue"].sum().unstack(fill_value=0)
    fig4 = go.Figure(go.Heatmap(
        z=heat.values,
        x=[f"{h}:00" for h in heat.columns],
        y=heat.index.tolist(),
        colorscale=[
            [0.0, "#0f0c29"],
            [0.2, "#1a1a4e"],
            [0.5, "#667eea"],
            [0.8, "#f6d365"],
            [1.0, "#fda085"]
        ],
        colorbar=dict(
            tickfont=dict(color="#718096", size=10),
            title=dict(text="Revenue", font=dict(color="#a0aec0", size=10)),
            thickness=12, len=0.8
        ),
        hovertemplate="<b>%{y}</b><br>Hour: %{x}<br>Revenue: $%{z:,.0f}<extra></extra>"
    ))
    layout4 = base_layout(320)
    layout4.pop("xaxis", None)
    layout4.pop("yaxis", None)
    fig4.update_layout(**layout4)
    fig4.update_xaxes(tickfont=dict(color="#718096", size=9))
    fig4.update_yaxes(tickfont=dict(color="#a0aec0", size=11))
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

# ── ROW 3: DONUT + HORIZONTAL BAR ────────────────────────────
c5, c6 = st.columns(2, gap="medium")

with c5:
    st.markdown('<div class="sec-label">🕐 Revenue by Time of Day</div>', unsafe_allow_html=True)
    bucket_order = ["Morning (6–11)","Afternoon (12–16)","Evening (17–21)","Late Hours"]
    bkt = filtered.groupby("time_bucket")["revenue"].sum().reindex(bucket_order).dropna().reset_index()
    DONUT_COLORS = ["#f6d365","#fda085","#667eea","#43e97b"]

    fig5 = go.Figure(go.Pie(
        labels=bkt["time_bucket"], values=bkt["revenue"],
        hole=0.55,
        marker=dict(colors=DONUT_COLORS, line=dict(color="#0f0c29", width=3)),
        textfont=dict(color="#ffffff", size=11, family="Inter"),
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>$%{value:,.0f}<br>%{percent}<extra></extra>"
    ))
    fig5.add_annotation(
        text=f"${bkt['revenue'].sum()/1000:.0f}k<br><span style='font-size:10px'>Total</span>",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=16, color="#f6d365", family="Inter"),
        align="center"
    )
    fig5.update_layout(
        paper_bgcolor="rgba(255,255,255,0.03)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#cbd5e0", family="Inter"),
        margin=dict(t=15, b=15, l=15, r=15),
        height=320,
        legend=dict(font=dict(color="#a0aec0", size=10), bgcolor="rgba(0,0,0,0)",
                    orientation="h", x=0.5, xanchor="center", y=-0.08)
    )
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    st.markdown('<div class="sec-label">🛒 Revenue by Product Category</div>', unsafe_allow_html=True)
    cat = filtered.groupby("product_category")["revenue"].sum().sort_values().reset_index()
    CAT_COLORS = ["#38f9d7","#43e97b","#667eea","#764ba2","#f64f59","#fda085","#f6d365","#fc466b","#3f5efb"]

    fig6 = go.Figure(go.Bar(
        x=cat["revenue"], y=cat["product_category"],
        orientation="h",
        marker=dict(
            color=CAT_COLORS[:len(cat)],
            line=dict(width=0),
            opacity=0.9
        ),
        text=cat["revenue"].apply(lambda x: f"  ${x/1000:.1f}k"),
        textposition="outside",
        textfont=dict(color="#a0aec0", size=10),
        hovertemplate="<b>%{y}</b><br>$%{x:,.0f}<extra></extra>"
    ))
    layout6 = base_layout(320)
    layout6["xaxis"]["showgrid"] = False
    layout6["yaxis"]["showgrid"] = False
    layout6["yaxis"]["tickfont"] = dict(color="#cbd5e0", size=11)
    fig6.update_layout(**layout6)
    st.plotly_chart(fig6, use_container_width=True)

# ── ROW 4: STORE COMPARISON ───────────────────────────────────
st.markdown('<div class="sec-label">🏪 Store-Level Revenue Comparison by Hour</div>', unsafe_allow_html=True)
store_hour = df.groupby(["store_location","hour"])["revenue"].sum().reset_index()
STORE_COLORS = {"Lower Manhattan":"#f6d365", "Hell's Kitchen":"#fc466b", "Astoria":"#38f9d7"}

fig7 = go.Figure()
for store in store_hour["store_location"].unique():
    s = store_hour[store_hour["store_location"]==store]
    fig7.add_trace(go.Scatter(
        x=s["hour"], y=s["revenue"], name=store,
        mode="lines+markers",
        line=dict(color=STORE_COLORS.get(store,"#667eea"), width=2.5),
        marker=dict(size=7, line=dict(color="#0f0c29", width=1.5)),
        fill="tozeroy",
        fillcolor=f"rgba({','.join(str(int(STORE_COLORS.get(store,'#667eea').lstrip('#')[i:i+2],16)) for i in (0,2,4))},0.05)",
        hovertemplate=f"<b>{store}</b><br>Hour: %{{x}}:00<br>Revenue: $%{{y:,.0f}}<extra></extra>"
    ))
layout7 = base_layout(360)
layout7["legend"] = dict(
    font=dict(color="#a0aec0", size=11), bgcolor="rgba(255,255,255,0.04)",
    bordercolor="rgba(255,255,255,0.08)", borderwidth=1,
    orientation="h", x=0.5, xanchor="center", y=1.08
)
layout7["showlegend"] = True
fig7.update_layout(**layout7)
fig7.update_xaxes(tickvals=list(range(6,21,1)), ticktext=[f"{h}:00" for h in range(6,21)])
st.plotly_chart(fig7, use_container_width=True)

# ── RAW DATA ──────────────────────────────────────────────────
with st.expander("🔍 View Raw Data"):
    st.dataframe(
        filtered[["transaction_id","transaction_date","day_of_week","hour",
                   "store_location","product_category","product_type",
                   "transaction_qty","unit_price","revenue","time_bucket"]].head(500),
        use_container_width=True
    )
    st.caption(f"Showing up to 500 of {len(filtered):,} filtered rows.")

st.markdown("""
<div style='text-align:center; padding: 1.5rem 0 0.5rem; color:#4a5568; font-size:0.75rem; font-family:Inter;'>
☕ Afficionado Coffee Roasters · Sales Analytics 2025 · Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
