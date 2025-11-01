
import streamlit as st
from common import set_theme, sidebar_login, require_login, header

set_theme()
sidebar_login()
require_login()

header("📰 Announcements")
st.write("Add announcements here.")
