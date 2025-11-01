
import streamlit as st
import pandas as pd
import os
from datetime import datetime

APP_TITLE = "St. Gregorios School Portal"
EVENT_DATETIME = datetime(2025, 12, 20, 17, 0)

USERS = {
    "7751092375": ("sita", "student"),
    "9999999999": ("alex", "teacher"),
    "8888888888": ("admin", "admin"),
}

DATA_DIR = "data"
REG_FILE = f"{DATA_DIR}/registrations.csv"
GAL_FILE = f"{DATA_DIR}/gallery.csv"

def set_theme():
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    st.markdown("""
    <style>
    [data-testid="stToolbar"] { display: none !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
    .block-container { padding-top: 1rem; padding-bottom: 2rem; }
    </style>
    """, unsafe_allow_html=True)

def sidebar_login():
    with st.sidebar:
        st.markdown("### 🔒 Login")
        mobile = st.text_input("Mobile Number", max_chars=10)
        if st.button("Login"):
            if mobile in USERS:
                name, role = USERS[mobile]
                st.session_state["user"] = {"mobile": mobile, "name": name, "role": role}
                st.success(f"Logged in as {name} ({role})")
            else:
                st.error("Invalid Mobile Number")
        if "user" in st.session_state:
            u = st.session_state["user"]
            st.markdown(f"✅ Logged in as **{u['name']}** ({u['role']})")
            if st.button("Logout"):
                for k in ("user","reg_submissions"):
                    if k in st.session_state:
                        del st.session_state[k]
                st.rerun()

def require_login():
    if "user" not in st.session_state:
        st.info("Please login from sidebar to continue.")
        st.stop()

def header(text):
    st.markdown(f"<h1>{text}</h1>", unsafe_allow_html=True)

def hero_logo():
    try:
        st.image("assets/logo.png", width=150)
    except:
        st.write("Add your logo to assets/logo.png")

def countdown():
    now = datetime.now()
    d = EVENT_DATETIME - now
    if d.total_seconds()>0:
        st.write(f"⏳ Event in {d.days} days")
    else:
        st.write("🎉 Event Day!")

def load_reg():
    return pd.read_csv(REG_FILE)

def save_reg(df):
    df.to_csv(REG_FILE, index=False)

def load_gallery():
    return pd.read_csv(GAL_FILE)

def save_gallery(df):
    df.to_csv(GAL_FILE, index=False)
