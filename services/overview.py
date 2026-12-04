"""Cached, UI-free computations behind the homepage overview."""
from __future__ import annotations

from datetime import date, timedelta

import streamlit as st

from core import data as D
from core.optimize import annualised_inputs, max_sharpe, portfolio_stats
from core.performance import portfolio_returns, scenario_paths
from services import market

HEADLINE_CAP = 0.15


@st.cache_data(ttl=3600, show_spinner=False)
def market_snapshot(demo: bool) -> dict:
    """S&P 500 3-month change, VIX level, data source and as-of date (None when unavailable)."""
    out = {"sp3m": None, "vix": None, "source": "demo", "as_of": None, "error": None}
    if demo:
        return out
    try:
        end, start = date.today(), date.today() - timedelta(days=200)
        sp, source, as_of = market.series_cached("^GSPC", start, end)
        sp = sp.dropna()
        out.update(sp3m=float(sp.iloc[-1] / sp.iloc[max(0, len(sp) - 64)] - 1), source=source, as_of=as_of)
        out["vix"] = float(market.series_cached("^VIX", start, end)[0].dropna().iloc[-1])
    except D.DataError as exc:
        out["error"] = str(exc)
    return out


@st.cache_data(ttl=3600, show_spinner="Building the headline portfolio…")
def headline_portfolio(demo: bool) -> dict:
    """10 large US stocks, max-Sharpe with a 15% cap, plus one-year scenarios."""
    mk = market.load_market(D.DEFAULT_TICKERS, market.LIVE_MODE, demo)
    mu, cov = annualised_inputs(mk["rets_train"])
    w = max_sharpe(mu, cov, mk["rf"], HEADLINE_CAP)
    stats = portfolio_stats(w, mu, cov, mk["rf"])
    sc = scenario_paths(portfolio_returns(mk["rets_train"], w, "daily"), n_paths=2000)
    return {"weights": w, "stats": stats, "scenarios": sc, "rf": mk["rf"], "windows": mk["windows"], "notes": mk["notes"],
            "source": mk["source"], "as_of": mk["as_of"], "cap": HEADLINE_CAP}
