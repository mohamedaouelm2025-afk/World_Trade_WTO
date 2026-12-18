import streamlit as st

st.set_page_config(
    page_title="World Trade Currents",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide the sidebar completely and tighten page padding
st.markdown(
    """
    <style>
        [data-testid="stSidebar"],
        [data-testid="stSidebarCollapsedControl"] {
            display: none !important;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1.5rem;
            max-width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Keep "lang" initialized in case views/trade.py references it
if "lang" not in st.session_state:
  st.session_state["lang"] = "en"

# Load only the World Trade Currents view
pg = st.Page("views/trade.py", title="World Trade Currents", icon="🚢", default=True)
st.navigation([pg], position="hidden").run()
