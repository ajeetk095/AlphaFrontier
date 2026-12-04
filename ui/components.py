"""Reusable presentational components (metrics, badges, cards, quiz, empty states)."""
from __future__ import annotations

from html import escape

import pandas as pd
import streamlit as st

from core.glossary import tip


def pct(x, d: int = 1) -> str:
    return f"{x:.{d}%}"


def money(x: float) -> str:
    return f"{st.session_state.get('ccy', '$')}{x:,.0f}"


def metric(container, label: str, value: str, term: str | None = None, delta: str | None = None):
    container.metric(label, value, delta, help=tip(term) if term else None)


def badge(source: str, as_of=None) -> None:
    """Data-provenance stamp shown on every analysis page."""
    stamp = f" · latest data point {pd.Timestamp(as_of):%d %b %Y}" if as_of is not None else ""
    if source == "live":
        st.caption(f"🟢 **Live** data from Yahoo Finance{stamp}")
    elif source == "snapshot":
        st.caption(f"🟡 **Snapshot** data (Yahoo was unreachable; using the last saved copy){stamp}")
    else:
        st.caption("🔴 **Demo** data: synthetic, not real markets")


def card(title: str, text: str) -> None:
    st.markdown(f'<article class="af-card"><b>{escape(title)}</b><br><span>{escape(text)}</span></article>',
                unsafe_allow_html=True)


def empty_state(message: str, icon: str = "🗂️") -> None:
    st.markdown(f'<div class="af-empty" role="status">{icon}<br>{escape(message)}</div>', unsafe_allow_html=True)


def stop_with_error(message: str, hint: str = "Switch on **Demo mode** in the header to explore offline.") -> None:
    st.error(f"{message}  {hint}")
    st.stop()


def quiz(key: str, items: list[tuple], title: str = "Check your understanding"):
    """items: [(question, [options], correct_index, explanation)]"""
    with st.expander(f"🧠 {title}"):
        right = 0
        for i, (q, opts, ans, why) in enumerate(items):
            choice = st.radio(q, opts, index=None, key=f"{key}_q{i}")
            if choice is not None:
                if opts.index(choice) == ans:
                    right += 1
                    st.success(f"Correct. {why}")
                else:
                    st.error(f"Not quite. {why}")
        if len(items) > 1:
            st.caption(f"Score so far: {right}/{len(items)}")
