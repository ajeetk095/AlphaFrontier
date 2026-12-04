"""Cached market-data access and analysis windows.

Everything that talks to ``core.data`` from the UI goes through here so that
caching, fallbacks and window logic live in exactly one place.
"""
from __future__ import annotations

from datetime import date, timedelta

import pandas as pd
import streamlit as st

from core import data as D

REPORT_WINDOWS = {
    "train": (date(2023, 7, 1), date(2025, 6, 30)),
    "test": (date(2025, 7, 1), date(2025, 9, 30)),
}
LIVE_MODE = "Live (latest 2 years)"
REPLICATE_MODE = "Replicate report (Jul 2023 – Sep 2025)"


# ---------------- cached data access ----------------
@st.cache_data(ttl=3600, show_spinner="Fetching prices…")
def prices_cached(tickers: tuple, start, end):
    return D.get_prices(list(tickers), start, end)


@st.cache_data(ttl=3600, show_spinner=False)
def series_cached(symbol: str, start, end):
    return D.get_series(symbol, start, end)


@st.cache_data(ttl=3600, show_spinner=False)
def rf_cached(start, end):
    return D.fetch_rf_annual(start, end)


@st.cache_data(ttl=6 * 3600, show_spinner="Fetching Fama-French factors…")
def ff_cached():
    return D.get_ff5()


@st.cache_data(ttl=6 * 3600, show_spinner=False)
def caps_cached(tickers: tuple):
    from core.blacklitterman import fetch_market_caps

    return fetch_market_caps(list(tickers))


@st.cache_data(show_spinner=False)
def demo_cached(tickers: tuple, start, end):
    return D.make_demo_data(list(tickers), start, end)


# ---------------- windows & loading ----------------
def get_windows(mode: str, today: date | None = None):
    """Return (train_start, train_end, test_start, test_end)."""
    if mode.startswith("Replicate"):
        (a, b), (c, d) = REPORT_WINDOWS["train"], REPORT_WINDOWS["test"]
        return a, b, c, d
    today = today or date.today()
    test_start = today - timedelta(days=91)
    train_end = test_start - timedelta(days=1)
    train_start = train_end - timedelta(days=730)
    return train_start, train_end, test_start, today


def load_market(tickers, mode: str, use_demo: bool):
    """dict(rets_train, rets_test, bench, ff, rf, source, as_of, windows, notes, live)."""
    a, b, c, d = get_windows(mode)
    notes: list[str] = []
    if use_demo:
        prices, bench, ff = demo_cached(tuple(tickers), a, d)
        rf, source, as_of = 0.045, "demo", prices.index.max()
        notes.append("DEMO MODE: synthetic data, not real markets.")
    else:
        prices, source, as_of = prices_cached(tuple(tickers), a, d)
        try:
            bench = series_cached("^GSPC", a, d)[0]
        except D.DataError:
            bench = None
            notes.append("S&P 500 benchmark unavailable.")
        try:
            ff = ff_cached()[0]
        except D.DataError as exc:
            ff = None
            notes.append(str(exc))
        rf, rf_ok = rf_cached(a, b)
        if not rf_ok:
            notes.append("Risk-free rate unavailable; using a 4.0% assumption.")
    rets = prices.pct_change().dropna()
    return {"rets_train": rets.loc[: pd.Timestamp(b)], "rets_test": rets.loc[pd.Timestamp(c):], "bench": bench,
            "ff": ff, "rf": rf, "source": source, "as_of": as_of, "windows": (a, b, c, d), "notes": notes,
            "live": source != "demo"}


def load_history(tickers, start, end, use_demo: bool):
    """Long history for back-tests and stress tests: dict(prices, bench, rf, source, as_of, notes)."""
    notes: list[str] = []
    if use_demo:
        prices, bench, _ = demo_cached(tuple(tickers), start, end)
        return {"prices": prices, "bench": bench, "rf": 0.04, "source": "demo", "as_of": prices.index.max(),
                "notes": ["DEMO MODE: synthetic data, not real markets."]}
    prices, source, as_of = prices_cached(tuple(tickers), start, end)
    try:
        bench = series_cached("^GSPC", start, end)[0]
    except D.DataError:
        bench = None
        notes.append("S&P 500 benchmark unavailable.")
    rf, ok = rf_cached(start, end)
    if not ok:
        notes.append("Risk-free rate unavailable; using a 4.0% assumption.")
    return {"prices": prices, "bench": bench, "rf": rf, "source": source, "as_of": as_of, "notes": notes}
