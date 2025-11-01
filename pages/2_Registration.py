
import streamlit as st
from common import set_theme, sidebar_login, require_login, header, load_reg, save_reg

set_theme()
sidebar_login()
require_login()
user = st.session_state["user"]

header("📝 Registration Form")

df = load_reg()

with st.form("reg_form"):
    name = st.text_input("Student Name", value=user["name"].title())
    clas = st.selectbox("Class", ["VI","VII","VIII","IX","X","XI","XII"])
    event = st.selectbox("Event", ["Dance","Song","Drama","Anchoring","Art","Quiz"])
    phone = st.text_input("Contact Number", value=user["mobile"])
    submit = st.form_submit_button("Submit Registration")

if submit:
    df.loc[len(df)] = [name, clas, event, phone]
    save_reg(df)
    st.success("✅ Registration Submitted!")
    st.rerun()

if user["role"]=="admin":
    st.markdown("### 📋 Registered Students")
    st.dataframe(df, use_container_width=True)
