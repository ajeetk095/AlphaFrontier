# Changelog

## Unreleased: UI/UX refactor
- Navigation: `st.navigation` router with grouped, navigation-only sidebar; `pages/` replaced by `views/`; page registry in `ui/nav.py`.
- All page-specific filters/parameters moved from the sidebar onto their pages (`ui.controls.settings_panel`).
- Overview redesigned as a monitoring dashboard (hero, key metrics, headline portfolio, feature cards, recent activity, insights); no controls on it.
- New global header (brand, Demo data, Dark mode, menu) and footer (version, copyright, help, project, terms & privacy).
- One token-based stylesheet replaces duplicated light/dark CSS; focus rings, skip link, reduced-motion support, breadcrumbs.
- `helpers.py` split into `services/` (data) and `ui/` (layout/components); homepage computations cached.
- New Glossary page; empty states and validation on run sections; consistent AlphaFrontier branding.
- Tests updated for the new structure (sidebar-is-navigation-only and no-controls-on-Overview checks added).

## 2.0.0
- Walk-forward back-test (rolling estimation, scheduled rebalancing, transaction costs, 1/N / min-variance / risk-parity / HRP / min-CVaR benchmarks, paired block-bootstrap Sharpe test).
- Black-Litterman page (market-implied prior, absolute views with confidence).
- Risk & stress page (VaR/CVaR, drawdowns, risk contributions, historical replays, beta shock).
- Model comparison and estimation-noise lab.
- Learn & Quiz track, risk-profile quiz, glossary tooltips, quizzes on every page.
- Data robustness: retry with backoff, daily-refreshed snapshot fallback, data-provenance badge.
- India mode: Nifty 50 market model for NSE-listed portfolios.
- PDF summary export, shareable URL parameters, currency/amount personalisation.
- FastAPI service, Dockerfiles, pre-commit, ruff, coverage in CI.
- Fix: max-Sharpe now falls back to min-variance when a position cap makes beating cash impossible (previously infeasible).

## 1.0.0
- Optimizer, factor analysis, simulation vs optimisation, report explanation, developer page.
