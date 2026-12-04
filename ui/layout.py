"""Global application shell: header, page header (title + breadcrumbs), footer."""
from __future__ import annotations

import streamlit as st

from core.insights import DISCLAIMER
from ui import nav
from ui.theme import apply_theme


def app_header(current_key: str | None = None) -> None:
    """Lightweight global header: brand, global data mode, appearance, menu. No page-specific controls."""
    c_brand, c_demo, c_dark, c_menu = st.columns([5, 3, 2, 2], vertical_alignment="center")
    c_brand.markdown(f'<div class="af-brand" role="banner">{nav.APP_ICON} {nav.APP_NAME} <small>v{nav.APP_VERSION}</small></div>',
                     unsafe_allow_html=True)
    c_demo.toggle("Demo data", key="demo_mode", help="Use synthetic data everywhere. Handy when Yahoo Finance is unreachable.")
    c_dark.toggle("Dark mode", key="dark_mode")
    with c_menu.popover("☰ Menu", use_container_width=True):
        st.page_link(nav_page("glossary"), label="Glossary", icon="📖")
        st.page_link(nav_page("report"), label="Report & methodology", icon="📘")
        st.page_link(nav_page("about"), label="About & Hire", icon="👤")
        st.link_button("Source on GitHub", nav.REPO_URL, use_container_width=True)
    apply_theme()
    st.markdown('<a class="af-skip" href="#af-main">Skip to content</a><span id="af-main"></span>', unsafe_allow_html=True)


_PAGE_OBJECTS: dict[str, st.Page] = {}


def register_pages(pages: dict[str, st.Page]) -> None:
    _PAGE_OBJECTS.update(pages)


def nav_page(key: str):
    """The st.Page for a registry key (falls back to its script path outside the router, e.g. tests)."""
    return _PAGE_OBJECTS.get(key) or nav.BY_KEY[key].path


def page_header(key: str, description: str = "", *, title: str | None = None) -> None:
    """Breadcrumb + H1 + one-line description. Keeps every page's top consistent."""
    p = nav.BY_KEY[key]
    crumbs = f"{nav.APP_NAME} › {p.group} › <b>{p.title}</b>" if key != "home" else f"{nav.APP_NAME} › <b>{p.title}</b>"
    st.markdown(f'<nav class="af-crumbs" aria-label="Breadcrumb">{crumbs}</nav>', unsafe_allow_html=True)
    st.title(f"{p.icon} {title or p.title}")
    if description:
        st.write(description)


def footer() -> None:
    st.markdown('<div class="af-footer" role="contentinfo"></div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([3, 2, 2])
    c1.caption(f"**{nav.APP_NAME}** v{nav.APP_VERSION} · © 2025–2026 Ajeet Kumar · MIT licence")
    with c2:
        st.caption("Help & support")
        st.page_link(nav_page("learn"), label="Learn & Quiz", icon="🎓")
        st.page_link(nav_page("glossary"), label="Glossary", icon="📖")
    with c3:
        st.caption("Project")
        st.link_button("GitHub", nav.REPO_URL)
        st.page_link(nav_page("about"), label="Contact", icon="✉️")
    st.caption(DISCLAIMER + " · Terms: provided as-is under the MIT licence. Privacy: no accounts, no tracking; "
               "tickers you enter are sent only to the public data providers.")
