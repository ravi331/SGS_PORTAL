
import streamlit as st
from common import set_theme, sidebar_login, require_login, header, load_reg, load_gallery

set_theme()
sidebar_login()
require_login()
user = st.session_state["user"]

if user["role"]!="admin":
    st.error("🚫 Admin Only")
    st.stop()

header("🛠️ Admin Dashboard")

st.markdown("### 📋 Registrations")
df = load_reg()
st.dataframe(df, use_column_width=True)

st.markdown("### 🖼️ Gallery Images")
gdf = load_gallery()
st.dataframe(gdf, use_column_width=True)
