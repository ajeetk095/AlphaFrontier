"""Overview dashboard: monitoring and navigation only. No execution controls or parameters live here."""
import plotly.express as px
import streamlit as st

from core.insights import audience_guidance, portfolio_story, vol_regime
from services import overview
from ui import activity, nav
from ui import components as C
from ui import layout as L
from ui.controls import demo_enabled

demo = demo_enabled()
snap = overview.market_snapshot(demo)
try:
    hp = overview.headline_portfolio(demo)
except Exception as exc:  # data outage: the rest of the dashboard still renders
    hp = None
    hp_error = str(exc)

# ---------------- hero ----------------
L.page_header("home")
stat_line = ""
if hp:
    stat_line = (f"<br><span class='af-pill'>Sharpe {hp['stats'].sharpe:.2f}</span>"
                 f"<span class='af-pill'>{hp['stats'].eff_n:.1f} effective positions</span>"
                 f"<span class='af-pill'>{C.pct(hp['scenarios']['prob_loss'], 0)} chance of a losing year</span>")
st.markdown(
    f"""<section class="af-hero" aria-label="Introduction"><h2 style="margin:0 0 .4rem;font-size:clamp(1.6rem,3.4vw,2.4rem)">{nav.TAGLINE}</h2>
<p>Live data · walk-forward back-tests · Black-Litterman · risk &amp; stress tests · factor analysis, explained without a finance degree.{stat_line}</p></section>""",
    unsafe_allow_html=True,
)
cta1, cta2, _ = st.columns([2, 3, 3])
cta1.page_link(L.nav_page("optimizer"), label="Build a portfolio", icon="🎯")
cta2.page_link(L.nav_page("learn"), label="New to this? Start learning", icon="🎓")

# ---------------- quick overview ----------------
st.subheader("Overview")
C.badge(snap["source"] if not demo else "demo", snap["as_of"])
if snap["error"]:
    st.warning(f"Live market snapshot unavailable ({snap['error']}). Switch on **Demo data** in the header to explore the app.")
regime, regime_text = vol_regime(snap["vix"])
m1, m2, m3 = st.columns(3)
C.metric(m1, "S&P 500, last ~3 months", C.pct(snap["sp3m"]) if snap["sp3m"] is not None else "n/a")
C.metric(m2, "VIX (market fear gauge)", f"{snap['vix']:.1f}" if snap["vix"] else "n/a")
C.metric(m3, "Market mood", regime.title())

if hp:
    st.caption(f"Headline portfolio: 10 large US stocks, max {hp['cap']:.0%} each · estimated on "
               f"{hp['windows'][0]:%d %b %Y} – {hp['windows'][1]:%d %b %Y} · risk-free rate {hp['rf']:.2%}")
    k1, k2, k3, k4 = st.columns(4)
    C.metric(k1, "Sharpe ratio (historical)", f"{hp['stats'].sharpe:.2f}", "Sharpe ratio")
    C.metric(k2, "Effective positions", f"{hp['stats'].eff_n:.1f}", "Effective N")
    C.metric(k3, "Bad year (5th pct scenario)", C.pct(hp["scenarios"]["p05"]), "VaR")
    C.metric(k4, "Chance of a losing year", C.pct(hp["scenarios"]["prob_loss"], 0))
    left, right = st.columns([3, 2], gap="large")
    with left:
        wd = hp["weights"][hp["weights"] > 1e-4].sort_values()
        fig = px.bar(wd, orientation="h", labels={"value": "Weight", "index": ""}, text=wd.map(lambda v: f"{v:.1%}"))
        fig.update_layout(showlegend=False, height=340, xaxis_tickformat=".0%", margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**Portfolio summary**")
        for line in portfolio_story(hp["weights"], hp["stats"], hp["cap"], hp["rf"]):
            st.markdown(f"- {line}")
    for n in hp["notes"]:
        st.caption(f"ℹ️ {n}")
else:
    C.empty_state(f"The headline portfolio could not be built ({hp_error}). Switch on Demo data in the header.", "📉")

# ---------------- feature access ----------------
st.subheader("Explore")
cols = st.columns(3)
for i, key in enumerate(nav.FEATURE_KEYS):
    p = nav.BY_KEY[key]
    with cols[i % 3]:
        C.card(f"{p.icon} {p.title}", p.blurb)
        st.page_link(L.nav_page(key), label="Open →")
st.caption("More: " + " · ".join(f"{nav.BY_KEY[k].icon} {nav.BY_KEY[k].title}" for k in ("black_litterman", "factors", "report")) +
           " are in the sidebar.")

# ---------------- recent activity ----------------
st.subheader("Recent activity")
recent = activity.recent(5)
if recent:
    for e in recent:
        a, b = st.columns([6, 2], vertical_alignment="center")
        a.markdown(f"**{e['kind']}** · {e['detail']} · {e['at']:%H:%M}")
        b.page_link(L.nav_page(e["page"]), label="Open", icon="↗️")
else:
    C.empty_state("Nothing yet this session. Run an optimization, back-test or simulation and it will show up here.")

# ---------------- insights ----------------
st.subheader("Insights")
(st.warning if regime == "stressed" else st.info)(regime_text)
guide = audience_guidance(hp["stats"] if hp else None, overview.HEADLINE_CAP, regime, None)
for tab, (_who, tips) in zip(st.tabs(list(guide)), guide.items()):
    with tab:
        for t in tips:
            st.markdown(f"- {t}")
with st.container(border=True):
    st.markdown(
        """**Four principles that hold up in any market**
1. **Diversify on purpose.** Caps and many holdings protect you from the stock you didn't see coming.
2. **Don't trust past returns.** Optimisers reward what *already* did well; markets rarely repeat that.
3. **Judge by the bad year, not the average year.** Check the scenario range before you invest.
4. **Review on a schedule, and count costs.** Rebalance quarterly or when a holding drifts far from target."""
    )
