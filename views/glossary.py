import streamlit as st

from core.glossary import GLOSSARY
from ui import components as C
from ui import layout as L

L.page_header("glossary", "Every term used in AlphaFrontier, in plain language. Hover any metric elsewhere for the same definition.")
query = st.text_input("Search terms", placeholder="e.g. Sharpe, drawdown, beta", key="glossary_q")
hits = {t: d for t, d in sorted(GLOSSARY.items()) if query.lower() in f"{t} {d}".lower()}
if not hits:
    C.empty_state("No matching term. Try a shorter search.", "🔎")
for term, text in hits.items():
    st.markdown(f"**{term}**: {text}")
