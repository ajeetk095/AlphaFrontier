"""Design tokens and global CSS. One stylesheet; light/dark differ only by the token values."""
from __future__ import annotations

import streamlit as st

TOKENS = {
    "light": {
        "bg": "#f7f9ff", "bg_a": "rgba(14,165,233,.075)", "bg_b": "rgba(139,92,246,.07)",
        "sidebar": "linear-gradient(180deg,#f0f5ff 0%,#f8f7ff 55%,#f0fbfa 100%)",
        "header": "rgba(247,249,255,.88)",
        "text": "#172033", "muted": "#475569", "link": "#4338ca", "link_hover": "#0369a1",
        "surface": "rgba(255,255,255,.86)", "field": "#ffffff", "field_text": "#172033", "border": "#cbd5e1",
        "line": "#dbe4f0", "metric_value": "#312e81", "metric_delta": "#047857", "table": "#ffffff",
        "btn": "linear-gradient(135deg,#4f46e5,#2563eb)", "btn_border": "#4f46e5",
        "card": "linear-gradient(145deg,rgba(99,102,241,.10),rgba(14,165,233,.055))", "card_border": "rgba(99,102,241,.26)",
        "hero": "linear-gradient(120deg,rgba(14,165,233,.20),rgba(99,102,241,.18) 52%,rgba(16,185,129,.16))",
        "hero_border": "rgba(99,102,241,.30)", "shadow": "rgba(15,23,42,.08)", "tab_on": "#4338ca", "tab_off": "#475569",
        "focus": "#1d4ed8",
    },
    "dark": {
        "bg": "#0b1020", "bg_a": "rgba(14,165,233,.13)", "bg_b": "rgba(139,92,246,.13)",
        "sidebar": "linear-gradient(180deg,#101a31 0%,#17152f 58%,#102427 100%)",
        "header": "rgba(11,16,32,.82)",
        "text": "#e6edf7", "muted": "#b3c0d6", "link": "#7dd3fc", "link_hover": "#c4b5fd",
        "surface": "rgba(23,34,56,.88)", "field": "#172238", "field_text": "#f1f5f9", "border": "#34435e",
        "line": "#293750", "metric_value": "#c4b5fd", "metric_delta": "#6ee7b7", "table": "#111a2d",
        "btn": "linear-gradient(135deg,#6366f1,#0284c7)", "btn_border": "#818cf8",
        "card": "linear-gradient(145deg,rgba(99,102,241,.17),rgba(14,165,233,.08))", "card_border": "rgba(129,140,248,.28)",
        "hero": "linear-gradient(120deg,rgba(14,165,233,.20),rgba(99,102,241,.25) 52%,rgba(16,185,129,.16))",
        "hero_border": "rgba(129,140,248,.35)", "shadow": "rgba(0,0,0,.22)", "tab_on": "#c4b5fd", "tab_off": "#b3c0d6",
        "focus": "#93c5fd",
    },
}

# Spacing / radius / type scale shared by every page.
SCALE = "--af-r-sm:10px;--af-r-md:16px;--af-r-lg:22px;--af-s1:.4rem;--af-s2:.8rem;--af-s3:1.35rem;--af-s4:2rem;"

BASE_CSS = """
:root{__VARS__}
.stApp{background:radial-gradient(ellipse at 5% 0%,var(--af-bg-a),transparent 34%),
  radial-gradient(ellipse at 95% 8%,var(--af-bg-b),transparent 30%),var(--af-bg);color:var(--af-text)}
[data-testid="stAppViewContainer"]{background:transparent}
[data-testid="stHeader"]{background:var(--af-header);backdrop-filter:blur(12px)}
[data-testid="stSidebar"]{background:var(--af-sidebar);border-right:1px solid var(--af-line)}
.block-container{padding-top:4.2rem;padding-bottom:3rem;max-width:1240px}

/* typography hierarchy */
.stApp :is(h1,h2,h3,h4,h5,h6,p,li,label,small,[data-testid="stMarkdownContainer"]){color:var(--af-text)}
.stApp h1{font-size:clamp(1.7rem,3vw,2.25rem);letter-spacing:-.03em;margin-bottom:.2rem}
.stApp h2{font-size:1.45rem}.stApp h3{font-size:1.2rem}
.stApp [data-testid="stCaptionContainer"],.stApp .stCaption{color:var(--af-muted)}
.stApp a{color:var(--af-link)}.stApp a:hover{color:var(--af-link_hover)}

/* form controls */
.stApp input,.stApp textarea,[data-baseweb="select"]>div,[data-baseweb="input"]>div{
  background:var(--af-field)!important;color:var(--af-field_text)!important;border-color:var(--af-border)!important;border-radius:var(--af-r-sm)!important}
.stApp input::placeholder,.stApp textarea::placeholder{color:var(--af-muted)!important}
.stApp [role="listbox"],.stApp [role="option"]{background:var(--af-field);color:var(--af-field_text)}

/* surfaces */
.stApp [data-testid="stExpander"],.stApp [data-testid="stAlert"],.stApp [data-testid="stVerticalBlockBorderWrapper"]{
  background:var(--af-surface);border-color:var(--af-line);color:var(--af-text);border-radius:var(--af-r-md)}
.stApp [data-testid="stAlert"] :is(p,span){color:inherit}
[data-testid="stMetric"]{padding:.8rem 1rem;border-radius:var(--af-r-md);border:1px solid var(--af-card_border);background:var(--af-card)}
[data-testid="stMetricValue"]{font-size:1.55rem;font-weight:700;color:var(--af-metric_value)}
[data-testid="stMetricLabel"]{font-weight:600;color:var(--af-muted)}
[data-testid="stMetricDelta"]{color:var(--af-metric_delta)}
[data-testid="stDataFrame"],[data-testid="stTable"]{border-radius:12px;overflow:hidden;background:var(--af-table)}
[data-testid="stPlotlyChart"]{background:transparent}
.stApp hr{border-color:var(--af-line)}

/* buttons */
.stButton button,.stDownloadButton button,.stLinkButton a,[data-testid="stPageLink"] a{
  border-radius:11px!important;font-weight:650!important;transition:transform .18s ease,box-shadow .18s ease!important;
  background:var(--af-btn)!important;color:#fff!important;border:1px solid var(--af-btn_border)!important}
.stButton button *,.stDownloadButton button *,.stLinkButton a *,[data-testid="stPageLink"] a *{color:#fff!important}
[data-testid="stPageLink"] a{display:inline-flex}
[data-testid="stPageLink"]{margin-top:.55rem}
.stButton button:hover,.stDownloadButton button:hover,.stLinkButton a:hover,[data-testid="stPageLink"] a:hover{
  transform:translateY(-1px);box-shadow:0 5px 16px rgba(14,165,233,.2)!important}
.stApp [data-testid="stTabs"] button{font-weight:600;color:var(--af-tab_off)}
.stApp [data-testid="stTabs"] button[aria-selected="true"]{color:var(--af-tab_on)}

/* accessibility: visible focus, skip link, reduced motion */
:is(a,button,input,textarea,select,[role="tab"],[role="option"]):focus-visible{outline:3px solid var(--af-focus)!important;outline-offset:2px}
.af-skip{position:absolute;left:-999px;top:0;background:var(--af-focus);color:#fff!important;padding:.5rem .9rem;border-radius:0 0 8px 0;z-index:99999}
.af-skip:focus{left:0}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}

/* components */
.af-brand{display:flex;align-items:center;gap:.6rem;font-weight:800;font-size:1.25rem;letter-spacing:-.02em;color:var(--af-text)}
.af-brand small{font-weight:600;font-size:.72rem;color:var(--af-muted);border:1px solid var(--af-line);border-radius:999px;padding:.05rem .5rem}
.af-crumbs{font-size:.85rem;color:var(--af-muted);margin:0 0 .3rem}
.af-crumbs b{color:var(--af-text);font-weight:600}
.af-hero{position:relative;overflow:hidden;padding:1.8rem 1.9rem;border-radius:var(--af-r-lg);background:var(--af-hero);
  border:1px solid var(--af-hero_border);margin:0 0 var(--af-s3);box-shadow:0 14px 40px var(--af-shadow)}
.af-hero:after{content:"";position:absolute;width:220px;height:220px;right:-70px;top:-110px;border-radius:50%;
  background:radial-gradient(circle,rgba(56,189,248,.26),transparent 70%);pointer-events:none}
.af-hero h1{margin:0 0 .45rem;font-size:clamp(2rem,4vw,3rem)}
.af-hero p{margin:0;font-size:1.05rem;max-width:62ch}
.af-card{padding:1.05rem 1.15rem;border-radius:var(--af-r-md);border:1px solid var(--af-card_border);background:var(--af-card);
  height:100%;line-height:1.5;box-shadow:0 8px 24px var(--af-shadow)}
.af-card b{font-size:1.02rem;color:var(--af-text)}.af-card span{font-size:.9rem;color:var(--af-muted)}
.af-pill{display:inline-block;padding:.15rem .65rem;border-radius:999px;font-size:.8rem;border:1px solid var(--af-card_border);margin-right:.3rem}
.af-footer{margin-top:var(--af-s4);padding-top:var(--af-s2);border-top:1px solid var(--af-line);font-size:.85rem;color:var(--af-muted)}
.af-empty{text-align:center;padding:2rem 1rem;border:1px dashed var(--af-border);border-radius:var(--af-r-md);color:var(--af-muted)}
@media (max-width:700px){.af-hero{padding:1.2rem}.block-container{padding-left:1rem;padding-right:1rem}}
"""


def build_css(mode: str) -> str:
    tokens = TOKENS["dark" if mode == "dark" else "light"]
    variables = SCALE + "".join(f"--af-{k}:{v};" for k, v in tokens.items())
    return "<style>" + BASE_CSS.replace("__VARS__", variables) + "</style>"


def apply_theme() -> None:
    mode = "dark" if st.session_state.get("dark_mode") else "light"
    st.markdown(build_css(mode), unsafe_allow_html=True)
