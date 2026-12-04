"""Page-level settings panel (replaces the old global sidebar controls).

Usage inside a view::

    cfg, extra = settings_panel("opt")          # shared controls + a slot for page-specific ones
    objective = extra.radio("Objective", [...])  # page-specific control rendered inside the same panel
"""
from __future__ import annotations

import streamlit as st

from core import data as D
from core.glossary import tip
from services.market import LIVE_MODE, REPLICATE_MODE


def demo_enabled() -> bool:
    return bool(st.session_state.get("demo_mode", False))


def settings_panel(key: str = "main", default_cap: float = 0.15, window: bool = True):
    """Render the filter section at the top of a page. Returns (cfg dict, container for page-specific controls).

    Syncs tickers/cap to the URL so results are shareable.
    """
    prof = st.session_state.get("profile")
    if prof:
        default_cap = prof["cap"]
    qp = st.query_params
    qp_tk = [t for t in str(qp.get("tk", "")).split(",") if t]
    try:
        default_cap = min(1.0, max(0.05, float(qp.get("cap", default_cap))))
    except ValueError:
        pass

    with st.expander("⚙️ Settings & filters", expanded=True):
        if prof:
            st.caption(f"Your risk profile: **{prof['label']}** (suggested cap {prof['cap']:.0%})")
        options = list(dict.fromkeys(D.DEFAULT_TICKERS + D.EXTRA_TICKERS + qp_tk))
        c1, c2 = st.columns([3, 2])
        tickers = c1.multiselect("Stocks", options, default=qp_tk or D.DEFAULT_TICKERS, key=f"{key}_tk",
                                 help="Any Yahoo Finance ticker works (type below). Add .NS for NSE-listed Indian stocks.")
        extra_tk = c2.text_input("Add other tickers (comma-separated)", key=f"{key}_extra")
        tickers = list(dict.fromkeys(tickers + [t.strip().upper() for t in extra_tk.split(",") if t.strip()]))

        c3, c4, c5 = st.columns(3)
        cap = c3.slider("Max weight per stock", 0.05, 1.0, float(default_cap), 0.01, key=f"{key}_cap", help=tip("Position cap"))
        shrink = c4.slider("Tame noisy return estimates", 0.0, 1.0, 0.0, 0.05, key=f"{key}_shr",
                           help="Pulls each stock's historical return toward the group average, reducing reliance on past winners.")
        lw = c5.checkbox("Shrink covariance (Ledoit-Wolf)", key=f"{key}_lw", help="A more stable risk estimate for short histories.")

        mode = LIVE_MODE
        if window:
            mode = st.radio("Data window", [LIVE_MODE, REPLICATE_MODE], key=f"{key}_mode", horizontal=True,
                            help="Live trains on the 2 years ending 3 months ago and tests on the last 3 months. "
                            "Replicate uses the exact windows from the group report.")
        c6, c7 = st.columns(2)
        ccy = c6.selectbox("Currency symbol for examples", ["$", "₹", "€", "£"], key=f"{key}_ccy",
                           help="Label only: no FX conversion is applied.")
        amount = c7.number_input("Example investment amount", 1000, 100_000_000, 100_000, 10_000, key=f"{key}_amt")
        st.session_state["ccy"], st.session_state["amount"] = ccy, float(amount)
        extra = st.container()

    try:
        st.query_params["tk"] = ",".join(tickers)
        st.query_params["cap"] = f"{cap:.2f}"
    except Exception:
        pass
    cfg = {"mode": mode, "tickers": tickers, "cap": cap, "shrink": shrink, "lw": lw, "demo": demo_enabled(),
           "ccy": ccy, "amount": float(amount)}
    return cfg, extra
