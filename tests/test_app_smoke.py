"""Headless smoke tests: every view renders in demo mode without exceptions."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
VIEWS = [
    "home", "learn", "glossary", "optimizer", "black_litterman", "model_comparison",
    "risk_stress", "factor_analysis", "report", "about",
]


def _app(view: str, timeout: int = 120) -> AppTest:
    """Load a view with the global Demo-data switch on (normally set by the header toggle)."""
    at = AppTest.from_file(str(ROOT / "views" / f"{view}.py"), default_timeout=timeout)
    at.session_state["demo_mode"] = True
    return at.run()


def _click(at, label):
    for b in at.button:
        if label in b.label:
            return b.click()
    raise AssertionError(f"button {label!r} not found")


def test_router_shell_renders():
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=120)
    at.session_state["demo_mode"] = True
    at.run()
    assert not at.exception, at.exception
    assert not at.sidebar.slider and not at.sidebar.multiselect, "sidebar must hold navigation only"


def test_nav_registry_matches_files():
    from ui import nav

    for p in nav.PAGES:
        assert (ROOT / p.path).exists(), p.path


@pytest.mark.parametrize("view", VIEWS)
def test_views_demo(view):
    at = _app(view)
    assert not at.exception, at.exception


def test_home_has_no_execution_controls():
    at = _app("home")
    assert not at.slider and not at.multiselect and not at.text_input
    assert not [b for b in at.button if "Run" in b.label]


def test_backtest_runs():
    at = _app("backtest", 300)
    _click(at, "Run walk-forward").run()
    assert not at.exception, at.exception
    assert any("Results after trading costs" in m.value for m in at.markdown)


def test_simulation_runs():
    at = _app("simulation", 300)
    _click(at, "Run experiment").run()
    assert not at.exception, at.exception


def test_noise_lab_runs():
    at = _app("model_comparison", 300)
    _click(at, "Run noise lab").run()
    assert not at.exception, at.exception


def test_black_litterman_with_view():
    at = _app("black_litterman")
    ms = [m for m in at.multiselect if "opinion" in m.label][0]
    ms.set_value(["AAPL"]).run()
    assert not at.exception, at.exception
