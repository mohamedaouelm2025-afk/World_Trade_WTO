import streamlit as st

st.set_page_config(
    page_title="World Trade Currents",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        [data-testid="stSidebar"],
        [data-testid="stSidebarCollapsedControl"],
        header[data-testid="stHeader"],
        footer,
        [data-testid="stToolbar"] {
            display: none !important;
        }
        .stApp, .main {
            background-color: #f1f1ef !important;
        }
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "lang" not in st.session_state:
  st.session_state["lang"] = "en"

pg = st.Page("views/trade.py", title="World Trade Currents", icon="🚢", default=True)
st.navigation([pg], position="hidden").run()
