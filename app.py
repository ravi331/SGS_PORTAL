
import streamlit as st
from common import set_theme, sidebar_login, header, hero_logo, countdown

set_theme()
sidebar_login()

header("Welcome to St. Gregorios School Portal")
if "user" in st.session_state:
    u = st.session_state["user"]
    st.success(f"Logged in as: {u['name']} ({u['role']})")

hero_logo()
countdown()

st.markdown("### 📌 Quick Navigation")
c1, c2, c3, c4 = st.columns(4)
c1.page_link("pages/1_Announcements.py", label="Announcements", icon="📰")
c2.page_link("pages/2_Registration.py", label="Registration", icon="📝")
c3.page_link("pages/3_Gallery.py", label="Gallery", icon="🖼️")
c4.page_link("pages/4_Admin_Dashboard.py", label="Admin Dashboard", icon="🛠️")
