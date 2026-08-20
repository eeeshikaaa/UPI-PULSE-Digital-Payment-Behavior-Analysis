import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="UPI Pulse: Digital Payment Behavior Analysis",
    layout="wide",
    page_icon="💳"
)
# ============================================================
# CUSTOM THEME + ANIMATIONS (CSS)
# ============================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* Animated gradient background */
    .stApp {
        background: linear-gradient(-45deg, #0A1410, #0E1C16, #0A1410, #122620);
        background-size: 400% 400%;
        animation: gradientShift 18s ease infinite;
    }
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }



    /* Custom scrollbar */
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: #0A1410; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #10B981, #F59E0B);
        border-radius: 10px;
    }
    ::-webkit-scrollbar-thumb:hover { background: #F59E0B; }

    /* Floating decorative gradient blobs */
    .blob {
        position: fixed; border-radius: 50%; filter: blur(80px); opacity: 0.18;
        z-index: 0; pointer-events: none;
    }
    .blob1 {
        width: 380px; height: 380px; background: #10B981;
        top: -120px; right: -100px; animation: floatBlob1 14s ease-in-out infinite;
    }
    .blob2 {
        width: 320px; height: 320px; background: #F43F5E;
        bottom: -100px; left: -80px; animation: floatBlob2 16s ease-in-out infinite;
    }
    @keyframes floatBlob1 {
        0%, 100% { transform: translate(0, 0) scale(1); }
        50% { transform: translate(-40px, 40px) scale(1.15); }
    }
    @keyframes floatBlob2 {
        0%, 100% { transform: translate(0, 0) scale(1); }
        50% { transform: translate(30px, -30px) scale(1.1); }
    }

    /* 3D tilt hover on KPI cards */
    .kpi-card {
        transform-style: preserve-3d;
        perspective: 800px;
    }
    .kpi-card:hover {
        transform: translateY(-8px) rotateX(4deg) rotateY(-4deg) scale(1.02) !important;
    }

    /* CAGR-style animated progress bar */
    .progress-wrap {
        background: #1A2033; border-radius: 20px; height: 10px; overflow: hidden;
        margin-top: 8px; border: 1px solid #1F332A;
    }
    .progress-fill {
        height: 100%; border-radius: 20px;
        background: linear-gradient(90deg, #10B981, #F43F5E);
        width: 0%; animation: fillBar 1.4s ease-out forwards; animation-delay: 0.4s;
        box-shadow: 0 0 12px rgba(16, 185, 129, 0.6);
    }
    @keyframes fillBar { to { width: var(--fill-pct); } }

    /* Toast notification */
    .toast-success {
        background: linear-gradient(90deg, #10B98130, #F43F5E30);
        border: 1px solid #10B98170; border-radius: 10px;
        padding: 10px 16px; color: #6EE7B7; font-weight: 600; font-size: 13.5px;
        animation: fadeUp 0.5s ease-out forwards, fadeOutToast 0.5s ease-in forwards 2.5s;
        margin-bottom: 14px;
    }
    @keyframes fadeOutToast { to { opacity: 0; height: 0; padding: 0; margin: 0; overflow: hidden; } }

    /* Chart container entrance */
    div[data-testid="stVerticalBlockBorderWrapper"], .stPlotlyChart {
        animation: fadeUp 0.5s ease-out forwards;
    }

    [data-testid="stSidebar"] {
        background-color: #0D1A15;
        border-right: 1px solid #1E2E27;
    }
    [data-testid="stSidebar"] * { color: #C9D1E0; }

    /* Fade-up entrance animation, staggered */
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .fade-in { animation: fadeUp 0.6s ease-out forwards; opacity: 0; }
    .fade-in.d1 { animation-delay: 0.05s; }
    .fade-in.d2 { animation-delay: 0.15s; }
    .fade-in.d3 { animation-delay: 0.25s; }
    .fade-in.d4 { animation-delay: 0.35s; }

    /* Hero header with animated gradient + glow */
    .hero {
        position: relative;
        background: linear-gradient(120deg, #10B981 0%, #F59E0B 50%, #F43F5E 100%);
        background-size: 200% 200%;
        animation: heroGlow 8s ease infinite, fadeUp 0.7s ease-out forwards;
        border-radius: 18px;
        padding: 30px 34px;
        margin-bottom: 26px;
        box-shadow: 0 8px 32px rgba(16, 185, 129, 0.35);
        overflow: hidden;
    }
    @keyframes heroGlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .hero::after {
        content: "";
        position: absolute; top: -50%; left: -20%;
        width: 60%; height: 200%;
        background: rgba(255,255,255,0.08);
        transform: rotate(20deg);
        animation: shimmer 6s ease-in-out infinite;
    }
    @keyframes shimmer {
        0% { left: -30%; }
        50% { left: 110%; }
        100% { left: -30%; }
    }
    .hero h1 {
        color: #FFFFFF; font-size: 30px; font-weight: 900; margin: 0;
        text-shadow: 0 2px 12px rgba(0,0,0,0.2);
    }
    .hero p { color: #ECE9FF; font-size: 14.5px; margin-top: 6px; margin-bottom: 0; }

    .live-badge {
        display: inline-flex; align-items: center; gap: 6px;
        background: rgba(255,255,255,0.15); border-radius: 20px;
        padding: 4px 12px; font-size: 11.5px; font-weight: 700; color: #fff;
        margin-top: 12px;
    }
    .live-dot {
        width: 8px; height: 8px; border-radius: 50%; background: #4ADE80;
        animation: pulse 1.6s ease-in-out infinite;
        box-shadow: 0 0 0 rgba(74, 222, 128, 0.6);
    }
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(74,222,128,0.6); }
        70% { box-shadow: 0 0 0 8px rgba(74,222,128,0); }
        100% { box-shadow: 0 0 0 0 rgba(74,222,128,0); }
    }

    /* Glassmorphism KPI cards with hover lift + glow */
    .kpi-card {
        background: rgba(20, 26, 41, 0.65);
        backdrop-filter: blur(10px);
        border: 1px solid #1F332A;
        border-radius: 16px;
        padding: 20px 20px 18px 20px;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }
    .kpi-card:hover {
        transform: translateY(-6px) scale(1.02);
        border-color: #F59E0B;
        box-shadow: 0 12px 28px rgba(245, 158, 11, 0.28);
    }
    .kpi-icon {
        font-size: 22px; margin-bottom: 6px; display: inline-block;
        animation: floatIcon 3s ease-in-out infinite;
    }
    @keyframes floatIcon {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-4px); }
    }
    .kpi-value {
        font-size: 27px; font-weight: 800; line-height: 1.15;
        background: linear-gradient(90deg, #6EE7B7, #FCD34D);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .kpi-label {
        font-size: 12.5px; color: #8A93A8; margin-top: 3px; font-weight: 600;
        text-transform: uppercase; letter-spacing: 0.4px;
    }

    /* Login card */
    .login-wrap { display: flex; justify-content: center; margin-top: 30px; }
    .login-box {
        background: rgba(20, 26, 41, 0.75);
        backdrop-filter: blur(12px);
        border: 1px solid #1F332A;
        border-radius: 18px;
        padding: 34px 38px;
        max-width: 420px; width: 100%;
        box-shadow: 0 16px 40px rgba(0,0,0,0.45);
        animation: fadeUp 0.6s ease-out forwards;
    }
    .login-title { font-size: 22px; font-weight: 800; color: #F1F5F9; margin-bottom: 2px; }
    .login-sub { font-size: 13px; color: #8A93A8; margin-bottom: 20px; }

    /* Buttons — gradient with hover glow */
    .stButton > button {
        background: linear-gradient(90deg, #10B981, #F59E0B) !important;
        color: #fff !important; border: none !important; border-radius: 10px !important;
        font-weight: 700 !important; transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(245, 158, 11, 0.45) !important;
    }

    /* Section headers */
    .section-title {
        font-size: 18px; font-weight: 700; color: #F1F5F9;
        margin: 6px 0 14px 0; border-left: 4px solid #F59E0B; padding-left: 10px;
    }

    /* Badges */
    .badge {
        display: inline-block; padding: 3px 10px; border-radius: 20px;
        font-size: 11.5px; font-weight: 700; letter-spacing: 0.3px;
    }
    .badge-admin { background: #10B98120; color: #6EE7B7; border: 1px solid #10B98160; }
    .badge-viewer { background: #F43F5E20; color: #FCD34D; border: 1px solid #F43F5E60; }

    /* Tabs — smooth underline transition */
    .stTabs [data-baseweb="tab-list"] { gap: 4px; }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0; transition: background 0.2s ease;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #10B98130, #F59E0B30) !important;
    }

    footer, #MainMenu { visibility: hidden; }
    .footer-note { color: #4B5468; font-size: 12px; text-align: center; margin-top: 30px; }
    div[data-testid="stMetric"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# HARDCODED USERS (demo only)
# ============================================================
USERS = {
    "admin": {"password": "admin123", "role": "Admin"},
    "user":  {"password": "user123",  "role": "Viewer"},
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None
    st.session_state.just_logged_in = False

# ============================================================
# LOGIN PAGE
# ============================================================
def login_page():
    st.markdown('<div class="blob blob1"></div><div class="blob blob2"></div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="hero" style="max-width:460px;margin:60px auto 0 auto;text-align:center;">
            <h1>💳 UPI Pulse</h1>
            <p>Sign in to explore UPI transaction growth analytics</p>
            <div class="live-badge"><span class="live-dot"></span>LIVE DEMO</div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="login-wrap"><div class="login-box">', unsafe_allow_html=True)
    st.markdown('<div class="login-title">Welcome back</div>', unsafe_allow_html=True)
    st.markdown('<div class="login-sub">Enter your credentials to continue</div>', unsafe_allow_html=True)

    username = st.text_input("Username", placeholder="admin or user")
    password = st.text_input("Password", type="password", placeholder="••••••••")
    login_clicked = st.button("Sign In →", use_container_width=True)

    if login_clicked:
        user = USERS.get(username)
        if user and user["password"] == password:
            st.session_state.logged_in = True
            st.session_state.role = user["role"]
            st.session_state.username = username
            st.session_state.just_logged_in = True
            st.rerun()
        else:
            st.error("Invalid username or password.")

    st.caption("Demo — Admin: `admin` / `admin123`  ·  Viewer: `user` / `user123`")
    st.markdown('</div></div>', unsafe_allow_html=True)

st.markdown('<div class="blob blob1"></div><div class="blob blob2"></div>', unsafe_allow_html=True)

if not st.session_state.logged_in:
    login_page()
    st.stop()

# ============================================================
# LOAD DATA
# ============================================================
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "data" / "upi_features.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["date"])
df = df.sort_values("date").reset_index(drop=True)
df["growth_category"] = df["growth_category"].fillna("N/A").astype(str)

PLOTLY_TEMPLATE = "plotly_dark"
COLOR_SEQ = ["#10B981", "#F59E0B", "#F43F5E", "#22D3EE"]

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("### 💳 UPI Dashboard")
    badge_class = "badge-admin" if st.session_state.role == "Admin" else "badge-viewer"
    st.markdown(
        f'**{st.session_state.username}**&nbsp;&nbsp;<span class="badge {badge_class}">{st.session_state.role}</span>',
        unsafe_allow_html=True,
    )
    if st.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    st.markdown("---")
    st.markdown("#### 🔍 Filters")
    years = st.multiselect("Year(s)", sorted(df["year"].unique()), default=sorted(df["year"].unique()))
    quarters = st.multiselect("Quarter(s)", sorted(df["quarter"].unique()), default=sorted(df["quarter"].unique()))
    growth_cats = st.multiselect(
        "Growth Category", sorted(df["growth_category"].unique()), default=sorted(df["growth_category"].unique())
    )
    month_search = st.text_input("Search month (e.g. 'Mar')", "")

# ============================================================
# APPLY FILTERS
# ============================================================
df_f = df[
    df["year"].isin(years)
    & df["quarter"].isin(quarters)
    & df["growth_category"].isin(growth_cats)
]
if month_search:
    df_f = df_f[df_f["month_name"].str.contains(month_search, case=False, na=False)]

# ============================================================
# HERO HEADER
# ============================================================
st.markdown("""
    <div class="hero">
        <h1>UPI Pulse: Digital Payment Behavior Analysis</h1>
        <p>Real-time analytics on transaction volume, value, and bank participation across India's UPI network</p>
        <div class="live-badge"><span class="live-dot"></span>DASHBOARD ACTIVE</div>
        <div style="margin-top:14px;max-width:320px;">
            <div style="color:#ECE9FF;font-size:12px;font-weight:700;">CAGR PROGRESS (Approx. 38.78% / yr)</div>
            <div class="progress-wrap"><div class="progress-fill" style="--fill-pct:78%;"></div></div>
        </div>
    </div>
""", unsafe_allow_html=True)

if st.session_state.get("just_logged_in"):
    st.markdown(f'<div class="toast-success">✅ Welcome back, {st.session_state.username}! Logged in as {st.session_state.role}.</div>', unsafe_allow_html=True)
    st.session_state.just_logged_in = False

if df_f.empty:
    st.warning("No data matches the current filters. Try widening your selection.")
    st.stop()

# ============================================================
# KPI CARDS (staggered fade-in)
# ============================================================
c1, c2, c3, c4 = st.columns(4)
kpis = [
    (c1, "📊", f"{df_f['txn_volume_mn'].sum():,.0f}", "Total Volume (Mn)", "d1"),
    (c2, "💰", f"₹{df_f['txn_value_cr'].sum():,.0f} Cr", "Total Value", "d2"),
    (c3, "🧾", f"₹{df_f['avg_txn_value_rs'].mean():,.0f}", "Avg Txn Value", "d3"),
    (c4, "🏦", f"{int(df_f['banks_live'].iloc[-1])}", "Banks Live", "d4"),
]
for col, icon, val, label, delay in kpis:
    col.markdown(f"""
        <div class="kpi-card fade-in {delay}">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-value">{val}</div>
            <div class="kpi-label">{label}</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# TABBED CHARTS
# ============================================================
tab1, tab2, tab3, tab4 = st.tabs(["📈 Trends", "📊 Growth", "🏦 Banking", "📋 Data"])

with tab1:
    st.markdown('<div class="section-title">Volume & Value Over Time</div>', unsafe_allow_html=True)
    fig1 = px.line(df_f, x="date", y=["txn_volume_mn", "txn_value_cr"],
                    template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_SEQ)
    fig1.update_traces(line=dict(width=3))
    fig1.update_layout(legend_title_text="", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        margin=dict(t=10, l=0, r=0, b=0))
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    st.markdown('<div class="section-title">Month-over-Month Volume Growth %</div>', unsafe_allow_html=True)
    fig2 = px.bar(df_f, x="date", y="volume_mom_%", color="growth_category",
                   template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_SEQ)
    fig2.update_layout(legend_title_text="Category", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        margin=dict(t=10, l=0, r=0, b=0))
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    st.markdown('<div class="section-title">Banks Live vs. Transaction Volume</div>', unsafe_allow_html=True)
    fig3 = px.scatter(df_f, x="banks_live", y="txn_volume_mn", color="year",
                        template=PLOTLY_TEMPLATE, color_discrete_sequence=COLOR_SEQ, size="txn_value_cr")
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        margin=dict(t=10, l=0, r=0, b=0))
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown('<div class="section-title" style="margin-top:20px;">Banks Live Over Time</div>', unsafe_allow_html=True)
    fig4 = px.line(df_f, x="date", y="banks_live", template=PLOTLY_TEMPLATE, color_discrete_sequence=["#10B981"])
    fig4.update_traces(line=dict(width=3))
    fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        margin=dict(t=10, l=0, r=0, b=0))
    st.plotly_chart(fig4, use_container_width=True)

with tab4:
    st.markdown('<div class="section-title">Filtered Data</div>', unsafe_allow_html=True)
    if st.session_state.role == "Admin":
        st.dataframe(df_f, use_container_width=True, height=400)
        csv = df_f.to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Download filtered data as CSV", csv, "upi_filtered_data.csv", "text/csv")
    else:
        st.info("🔒 Raw data table and CSV export are available to **Admin** accounts only. "
                "Log in as `admin` to view and download the underlying data.")

st.markdown('<div class="footer-note">UPI Pulse: Digital Payment Behavior Analysis — Data Analytics Project</div>', unsafe_allow_html=True)
