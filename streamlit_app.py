"""Schedule Narrative Generator, served by Streamlit.

The generator is a self-contained web page (index.html). Visitors' P6 XER files
are read and analysed by JavaScript in their own browser and are never sent to
this server. The page carries a Content Security Policy that stops it connecting
to any server, and .streamlit/config.toml turns off Streamlit's usage statistics.
This app only serves the page and sizes it to fill the window, behind a password
kept in the app's Streamlit secrets (APP_PASSWORD), never in this repository.
"""
import hmac
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

HERE = Path(__file__).parent

st.set_page_config(
    page_title="Schedule Narrative Generator",
    page_icon=str(HERE / "favicon.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)



def signed_in() -> bool:
    """Ask for the password until it is given; False while the page must stay hidden."""
    if st.session_state.get("signed_in"):
        return True
    try:
        expected = str(st.secrets["APP_PASSWORD"])
    except Exception:
        expected = ""
    st.title("Schedule Narrative Generator")
    if not expected:
        st.error("This app's password has not been set up yet. Add APP_PASSWORD to the app's secrets in Streamlit.")
        return False
    with st.form("sign-in"):
        given = st.text_input("Password", type="password")
        ok = st.form_submit_button("Open")
    if ok:
        if hmac.compare_digest(given.encode("utf-8"), expected.encode("utf-8")):
            st.session_state["signed_in"] = True
            st.rerun()
        time.sleep(1)  # slow down guessing
        st.error("That password is not right.")
    return False


if not signed_in():
    st.stop()

# Hide Streamlit's own header and padding so the generator fills the window.
st.html(
    """
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"], footer { display: none !important; }
      [data-testid="stMainBlockContainer"], .block-container { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stMain"], [data-testid="stAppViewContainer"] { overflow: hidden !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      iframe { display: block; width: 100% !important; height: 100vh !important; border: 0; }
    </style>
    """
)

components.html((HERE / "index.html").read_text(encoding="utf-8"), height=900, scrolling=True)
