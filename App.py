import streamlit as st

# ==========================================
# FINLYTICS - PERSONAL FINANCE INTELLIGENCE
# ==========================================

st.set_page_config(
    page_title="Finlytics | Personal Finance Intelligence",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp { background-color: #0F172A; color: #E2E8F0; }
.block-container { padding-top: 2.5rem; padding-bottom: 2rem; max-width: 1500px; }
h1 { color: #FFFFFF !important; font-size: 2.7rem !important; font-weight: 750 !important; letter-spacing: -1px; }
h2 { color: #FFFFFF !important; font-size: 1.9rem !important; font-weight: 700 !important; }
h3 { color: #F8FAFC !important; font-size: 1.35rem !important; font-weight: 650 !important; }
h4, h5, h6 { color: #E2E8F0 !important; font-weight: 600 !important; }
p, li { color: #E2E8F0 !important; line-height: 1.7; }
label { color: #CBD5E1 !important; font-weight: 500 !important; }
.stCaption, [data-testid="stCaptionContainer"] { color: #94A3B8 !important; }
[data-testid="stSidebar"] { background-color: #111C30; border-right: 1px solid #26364D; }
[data-testid="stSidebar"] * { color: #E2E8F0; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: #FFFFFF !important; }
[data-testid="stMetric"] { background-color: #1E293B; padding: 20px; border-radius: 12px; border: 1px solid #334155; }
[data-testid="stMetricValue"] { color: #2DD4BF !important; font-weight: 750 !important; }
[data-testid="stMetricLabel"] { color: #CBD5E1 !important; }
[data-testid="stMetricDelta"] { color: #2DD4BF !important; }
.stButton > button, .stFormSubmitButton > button { background-color: #2DD4BF; color: #0F172A !important; border: 1px solid #2DD4BF; border-radius: 8px; font-weight: 650; padding: 0.55rem 1rem; transition: all 0.2s ease; }
.stButton > button:hover, .stFormSubmitButton > button:hover { background-color: #14B8A6; color: #0F172A !important; border-color: #14B8A6; }
.stButton > button:focus, .stFormSubmitButton > button:focus { box-shadow: 0 0 0 2px #0F172A, 0 0 0 4px #2DD4BF; }
.stTextInput input, .stNumberInput input, .stDateInput input, .stTextArea textarea { background-color: #1E293B !important; color: #FFFFFF !important; border: 1px solid #475569 !important; border-radius: 8px !important; }
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: #94A3B8 !important; }
.stSelectbox div[data-baseweb="select"] > div, .stMultiSelect div[data-baseweb="select"] > div { background-color: #1E293B !important; color: #FFFFFF !important; border: 1px solid #475569 !important; border-radius: 8px !important; }
[data-baseweb="popover"], [data-baseweb="menu"] { background-color: #1E293B !important; }
[data-baseweb="menu"] * { color: #F1F5F9 !important; }
[data-testid="stForm"] { background-color: #172438; border: 1px solid #334155; padding: 22px; border-radius: 12px; }
[data-testid="stDataFrame"], [data-testid="stTable"] { border: 1px solid #334155; border-radius: 10px; }
.stCheckbox label, .stRadio label { color: #E2E8F0 !important; }
[data-testid="stAlert"] { border-radius: 10px; border: 1px solid #334155; }
.stTabs [data-baseweb="tab"] { color: #CBD5E1 !important; }
.stTabs [aria-selected="true"] { color: #2DD4BF !important; border-bottom-color: #2DD4BF !important; }
hr { border-color: #334155 !important; }
a { color: #2DD4BF !important; }
a.anchor-link { display: none !important; }
.feature-card { background-color: #1E293B; border: 1px solid #334155; border-radius: 12px; padding: 24px; min-height: 155px; transition: all 0.2s ease; }
.feature-card:hover { border-color: #2DD4BF; transform: translateY(-2px); }
.feature-card h3 { color: #FFFFFF !important; margin-bottom: 12px; }
.feature-card p { color: #94A3B8 !important; font-size: 14px; }
.footer { text-align: center; color: #94A3B8; font-size: 13px; padding: 20px 0; line-height: 1.8; }
#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

st.title("Finlytics")
st.markdown("""
<p style="color:#94A3B8;font-size:14px;margin-top:-12px;letter-spacing:2px;font-weight:600;">
PERSONAL FINANCE INTELLIGENCE PLATFORM
</p>
""", unsafe_allow_html=True)
st.divider()

st.subheader("Welcome to Finlytics")
st.write("Manage your finances, monitor spending behaviour, and transform transaction data into meaningful financial insights.")
st.write("Finlytics brings your financial information together to help you understand where your money goes.")

st.markdown("## Platform Features")
col1, col2, col3 = st.columns(3, gap="medium")
with col1:
    st.markdown("""<div class="feature-card"><h3>Financial Analytics</h3><p>Understand spending patterns, analyse expenses and explore your financial activities through interactive visualisations.</p></div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""<div class="feature-card"><h3>Transaction Management</h3><p>Add, view, search, edit and delete financial transactions using a centralised database.</p></div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""<div class="feature-card"><h3>Expense Prediction</h3><p>Explore historical spending trends and experimental machine learning predictions based on transaction data.</p></div>""", unsafe_allow_html=True)

st.divider()
st.subheader("About the Platform")
st.write("""
Finlytics is a Personal Finance Intelligence Platform developed using Python, PostgreSQL, Pandas,
Streamlit and Machine Learning.

The platform helps users organise financial transactions, analyse spending behaviour, identify
potentially unusual expenses and explore future spending trends.

By combining database management, data analytics, visualisation and machine learning, Finlytics
transforms raw transaction records into meaningful financial insights.
""")

st.markdown("## Technology Stack")
tech1, tech2, tech3, tech4, tech5 = st.columns(5)
with tech1: st.info("Python")
with tech2: st.info("PostgreSQL")
with tech3: st.info("Pandas")
with tech4: st.info("Streamlit")
with tech5: st.info("Machine Learning")

st.divider()
st.subheader("Platform Objectives")
objective1, objective2 = st.columns(2)
with objective1:
    st.markdown("#### Financial Organisation")
    st.write("Maintain structured financial transaction records with categories, dates, amounts and payment methods.")
    st.markdown("#### Spending Intelligence")
    st.write("Understand category-wise spending, monthly trends and payment method preferences.")
with objective2:
    st.markdown("#### Expense Monitoring")
    st.write("Identify potentially unusual transactions and repeated spending patterns.")
    st.markdown("#### Predictive Analytics")
    st.write("Use historical expense data to explore experimental future spending estimates.")

st.divider()
st.markdown("""
<div class="footer">
<strong style="color:#E2E8F0;">Finlytics</strong><br>
Personal Finance Intelligence Platform<br>
Developed using Python, PostgreSQL, Pandas and Streamlit
</div>
""", unsafe_allow_html=True)
