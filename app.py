"""AlphaFrontier entry point: global shell (header, navigation, footer) around the page views.

Run: streamlit run app.py
"""
import streamlit as st

from ui import layout as L
from ui import nav

st.set_page_config(page_title=nav.APP_NAME, page_icon=nav.APP_ICON, layout="wide", initial_sidebar_state="expanded")

pages = {p.key: st.Page(p.path, title=p.title, icon=p.icon, url_path=None if p.default else p.key, default=p.default)
         for p in nav.PAGES}
L.register_pages(pages)

grouped: dict[str, list] = {}
for p in nav.PAGES:
    grouped.setdefault(p.group, []).append(pages[p.key])

# The sidebar contains navigation only; page-specific filters live on each page.
current = st.navigation(grouped)
L.app_header()
current.run()
L.footer()
