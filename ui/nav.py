"""Single source of truth for navigation: sidebar, homepage cards and breadcrumbs all read this."""
from __future__ import annotations

from dataclasses import dataclass

APP_NAME = "AlphaFrontier"
APP_ICON = "📈"
APP_VERSION = "2.0.0"
TAGLINE = "Turn market data into a clear, risk-aware portfolio, and learn why it works (or doesn't)."
REPO_URL = "https://github.com/ajeetk095/AlphaFrontier"


@dataclass(frozen=True)
class PageDef:
    key: str
    title: str
    icon: str
    path: str
    group: str
    blurb: str
    default: bool = False


PAGES: tuple[PageDef, ...] = (
    PageDef("home", "Overview", "🏠", "views/home.py", "Overview", "Market snapshot, headline portfolio and shortcuts.", True),
    PageDef("learn", "Learn & Quiz", "🎓", "views/learn.py", "Learn",
            "Interactive lessons, a risk-profile quiz and a self-test. Start here if finance is new."),
    PageDef("glossary", "Glossary", "📖", "views/glossary.py", "Learn", "Plain-language definitions of every term used."),
    PageDef("optimizer", "Portfolio Optimizer", "🎯", "views/optimizer.py", "Build",
            "Best-mix weights, risk/reward curves, a quick back-test and one-year scenarios."),
    PageDef("black_litterman", "Black-Litterman", "🧭", "views/black_litterman.py", "Build",
            "Blend your own views with the market's and see how confidence moves the weights."),
    PageDef("models", "Model Comparison", "⚖️", "views/model_comparison.py", "Build",
            "Six construction methods side by side, plus the estimation-noise lab."),
    PageDef("backtest", "Walk-forward Back-test", "⏱️", "views/backtest.py", "Test & Risk",
            "Does the optimizer beat 1/N after costs, with a statistical test?"),
    PageDef("risk", "Risk & Stress", "🛡️", "views/risk_stress.py", "Test & Risk",
            "VaR/CVaR, drawdowns, risk contributions, COVID and 2022 replays."),
    PageDef("factors", "Factor Analysis", "🔬", "views/factor_analysis.py", "Test & Risk",
            "What drives returns: market, size, value, profitability, investment."),
    PageDef("simulation", "Simulation vs Optimization", "🎲", "views/simulation.py", "Test & Risk",
            "How many random portfolios does it take to match the exact answer?"),
    PageDef("report", "Report & Methodology", "📘", "views/report.py", "Reference",
            "The research report explained simply, with its limitations."),
    PageDef("about", "About & Hire", "👤", "views/about.py", "Reference", "Who built this and how to get in touch."),
)

BY_KEY = {p.key: p for p in PAGES}
GROUPS = tuple(dict.fromkeys(p.group for p in PAGES))

FEATURE_KEYS = ("optimizer", "simulation", "backtest", "risk", "models", "learn")
