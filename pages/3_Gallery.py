
import streamlit as st, base64
from common import set_theme, sidebar_login, require_login, header, load_gallery, save_gallery

set_theme()
sidebar_login()
require_login()
user = st.session_state["user"]
header("🖼️ Gallery")

df = load_gallery()

if user["role"]=="admin":
    up = st.file_uploader("Upload Photo", type=["jpg","jpeg","png"])
    if up:
        b = base64.b64encode(up.read()).decode("utf-8")
        df.loc[len(df)] = [b]
        save_gallery(df)
        st.success("✅ Photo Added!")
        st.rerun()

st.markdown("### 📸 Photos")
cols = st.columns(3)
for i, img in enumerate(df["image"]):
    with cols[i % 3]:
        st.image(f"data:image/png;base64,{img}", use_column_width=True)
