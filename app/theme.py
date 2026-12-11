"""Visual theme for the KubeMind dashboard.

Dusk-gradient backdrop, frosted-glass surfaces, pill controls.
All styling lives here so dashboard.py stays about behaviour.
"""
from html import escape

import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap');

:root {
  --ink: #f4f3ff;
  --ink-dim: rgba(236, 234, 255, .68);
  --ink-faint: rgba(236, 234, 255, .46);
  --glass: rgba(255, 255, 255, .09);
  --glass-strong: rgba(255, 255, 255, .14);
  --glass-line: rgba(255, 255, 255, .2);
  --frost: rgba(226, 235, 249, .86);
  --frost-ink: #1a2038;
  --high: #ff8fa8;
  --medium: #ffc27a;
  --low: #8be9c4;
  --radius: 28px;
}

/* ---------- page backdrop: navy -> blue -> pink horizon -> dark hills ---------- */
.stApp {
  font-family: 'Geist', 'Inter', system-ui, sans-serif;
  color: var(--ink);
  background:
    radial-gradient(ellipse 85% 22% at 50% 58%, rgba(247, 168, 206, .55), transparent 72%),
    radial-gradient(ellipse 70% 40% at 12% 92%, rgba(104, 70, 205, .75), transparent 70%),
    radial-gradient(ellipse 80% 38% at 92% 100%, rgba(10, 6, 28, .95), transparent 70%),
    linear-gradient(180deg, #0a1033 0%, #123192 26%, #4d5fc4 46%, #8f7bd0 58%, #2a1d63 76%, #08060f 100%);
  background-attachment: fixed;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
footer, #MainMenu { display: none !important; }

.block-container {
  max-width: 1120px;
  padding: 1.4rem 1.5rem 5rem;
}
.stApp, .stApp p, .stApp label, .stApp span, .stApp li { color: var(--ink); }
html { scroll-behavior: smooth; }

/* ---------- nav ---------- */
.km-nav {
  display: flex; align-items: center; justify-content: space-between;
  padding: .7rem 1.1rem .7rem 1rem; border-radius: 999px;
  background: rgba(8, 10, 30, .38); border: 1px solid var(--glass-line);
  backdrop-filter: blur(22px) saturate(150%); -webkit-backdrop-filter: blur(22px) saturate(150%);
}
.km-logo { display: flex; align-items: center; gap: .65rem; font-weight: 500; letter-spacing: -.01em; }
.km-ring {
  width: 22px; height: 22px; border-radius: 50%;
  border: 1.5px solid #fff; box-shadow: 0 0 14px rgba(255, 255, 255, .45), inset 0 0 8px rgba(255, 255, 255, .25);
}
.km-links { display: flex; gap: 2rem; font-size: .84rem; }
.km-links a { color: var(--ink-dim) !important; text-decoration: none; transition: color .2s; }
.km-links a:hover { color: #fff !important; }
.km-badge {
  font-size: .76rem; color: var(--ink-dim); padding: .32rem .8rem; border-radius: 999px;
  border: 1px solid var(--glass-line); background: var(--glass);
}
@media (max-width: 720px) { .km-links { display: none; } }

/* ---------- hero ---------- */
.km-hero { text-align: center; padding: 5.5rem 0 2.6rem; }
.km-hero h1 {
  font-weight: 300; font-size: clamp(2.6rem, 6.4vw, 4.6rem); line-height: 1.04;
  letter-spacing: -.035em; margin: 0 0 1.1rem; padding: 0; color: #fff;
  text-shadow: 0 6px 60px rgba(120, 130, 255, .35);
}
.km-hero p { color: var(--ink-dim); font-size: 1.05rem; line-height: 1.6; max-width: 520px; margin: 0 auto; }

/* ---------- frosted prompt panel (the light card) ---------- */
.st-key-prompt {
  max-width: 780px; margin: 0 auto; padding: 1.5rem 1.6rem 1.4rem;
  border-radius: var(--radius);
  background: linear-gradient(160deg, rgba(232, 238, 252, .9), rgba(206, 220, 244, .8));
  border: 1px solid rgba(255, 255, 255, .7);
  box-shadow: 0 30px 80px rgba(8, 10, 50, .5), 0 0 90px rgba(130, 150, 255, .28), inset 0 1px 0 rgba(255, 255, 255, .9);
  backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px);
}
.st-key-prompt, .st-key-prompt p, .st-key-prompt label, .st-key-prompt span { color: var(--frost-ink); }
.km-field-label { font-size: .8rem; color: #5a6385 !important; margin: 0 0 .5rem .2rem; }
.km-chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1rem; }
.km-chip {
  font-size: .78rem; padding: .36rem .85rem; border-radius: 999px;
  background: rgba(255, 255, 255, .55); border: 1px solid rgba(255, 255, 255, .8);
  color: #47507a !important;
}

/* select (newer Streamlit: react-aria ComboBox) */
.st-key-prompt .react-aria-ComboBox [role="group"],
.st-key-prompt [data-testid="stSelectbox"] [role="group"] {
  background: #ffffff !important; background-color: #ffffff !important;
  border: 2px solid #ffffff !important; border-radius: 18px !important; min-height: 3rem;
  box-shadow: 0 8px 24px rgba(40, 60, 160, .2);
}
.st-key-prompt .react-aria-ComboBox [role="group"]:hover,
.st-key-prompt .react-aria-ComboBox [role="group"]:focus-within,
.st-key-prompt [data-testid="stSelectbox"] [role="group"]:focus-within {
  border-color: #4f6bff !important;
}
.st-key-prompt .react-aria-ComboBox input,
.st-key-prompt [data-testid="stSelectbox"] input {
  background: transparent !important; color: #12172e !important;
  -webkit-text-fill-color: #12172e !important; caret-color: #3b4cff !important;
  font-weight: 700 !important; font-size: 1rem !important;
}
.st-key-prompt .react-aria-ComboBox button,
.st-key-prompt [data-testid="stSelectbox"] button {
  background: transparent !important; color: #3b4cff !important;
}
.st-key-prompt .react-aria-ComboBox button svg,
.st-key-prompt [data-testid="stSelectbox"] button svg { fill: #3b4cff !important; color: #3b4cff !important; }

/* select inside the panel: solid white, bold dark text */
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"],
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div,
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div > div,
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div > div > div,
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] input {
  background: #ffffff !important; background-color: #ffffff !important;
  color: #12172e !important; -webkit-text-fill-color: #12172e !important;
  font-weight: 700 !important; font-size: 1rem !important;
}
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div {
  border: 2px solid #ffffff !important; border-radius: 18px !important; min-height: 3rem;
  box-shadow: 0 8px 24px rgba(40, 60, 160, .2);
}
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
.st-key-prompt [data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within {
  border-color: #4f6bff !important;
}
.st-key-prompt [data-testid="stSelectbox"] svg { fill: #3b4cff !important; color: #3b4cff !important; }

[data-baseweb="popover"] > div, [data-baseweb="menu"] {
  background: rgba(20, 20, 52, .96) !important; border-radius: 16px !important;
  border: 1px solid var(--glass-line);
}
[data-baseweb="popover"] li, [data-baseweb="popover"] li * { color: var(--ink) !important; }
[data-baseweb="popover"] li:hover { background: rgba(255, 255, 255, .1) !important; }

/* dark pill button */
.stButton > button {
  width: 100%; height: 3rem; border-radius: 999px; border: 1px solid rgba(255, 255, 255, .18);
  background: linear-gradient(135deg, #2f6bff 0%, #7a3dff 55%, #e04bd0 100%);
  color: #fff !important; font-weight: 700; font-size: .95rem; letter-spacing: .01em;
  box-shadow: 0 10px 28px rgba(80, 60, 255, .5);
  transition: transform .15s ease, box-shadow .2s ease;
}
.stButton > button p { color: #fff !important; font-weight: 700; }
.stButton > button:hover { transform: translateY(-1px); box-shadow: 0 14px 36px rgba(90, 70, 255, .65); border-color: rgba(255, 255, 255, .7); filter: brightness(1.08); }
.stButton > button:active { transform: translateY(0); }

/* ---------- section headings ---------- */
.km-section { margin: 4.2rem 0 1.2rem; scroll-margin-top: 1.5rem; }
.km-section h2 { font-weight: 400; font-size: 1.7rem; letter-spacing: -.025em; margin: 0 0 .25rem; padding: 0; color: #fff; }
.km-section p { color: var(--ink-dim); margin: 0; font-size: .92rem; }

/* ---------- glass surfaces ---------- */
.km-glass, .st-key-result {
  border-radius: var(--radius); background: var(--glass); border: 1px solid var(--glass-line);
  backdrop-filter: blur(26px) saturate(150%); -webkit-backdrop-filter: blur(26px) saturate(150%);
  box-shadow: 0 24px 60px rgba(6, 6, 30, .35), inset 0 1px 0 rgba(255, 255, 255, .22);
}
.km-metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }
@media (max-width: 800px) { .km-metrics { grid-template-columns: repeat(2, 1fr); } }
.km-metric { padding: 1.35rem 1.5rem 1.5rem; }
.km-metric small { color: var(--ink-dim); font-size: .82rem; display: block; }
.km-metric b { display: block; font-weight: 300; font-size: 3.4rem; letter-spacing: -.04em; line-height: 1.1; margin-top: .5rem; color: #fff; }
.km-metric.warn b { color: var(--high); text-shadow: 0 0 30px rgba(255, 143, 168, .45); }
.km-metric.good b { color: var(--low); text-shadow: 0 0 30px rgba(139, 233, 196, .4); }

/* pod table */
.km-table-wrap { padding: .6rem 1rem 1rem; overflow-x: auto; }
.km-table { width: 100%; border-collapse: collapse; font-size: .9rem; min-width: 640px; }
.km-table th {
  text-align: left; font-weight: 700; font-size: .84rem; letter-spacing: .08em; text-transform: uppercase;
  color: #ffffff; padding: 1.1rem 1rem 1rem; border: none; border-bottom: 2px solid rgba(255, 255, 255, .55);
  text-shadow: 0 1px 12px rgba(20, 10, 70, .55);
}
.km-table td { padding: 1rem; border: none; border-bottom: 1px solid rgba(255, 255, 255, .1); color: var(--ink); }
.km-table tr:last-child td { border-bottom: none; }
.km-table tbody tr { transition: background .2s; }
.km-table tbody tr:hover { background: rgba(255, 255, 255, .06); }
.km-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.km-name { font-family: 'Geist Mono', ui-monospace, monospace; font-size: .86rem; }
.km-dot { display: inline-block; width: 7px; height: 7px; border-radius: 50%; margin-right: .55rem; background: currentColor; box-shadow: 0 0 10px currentColor; }
.km-pill { display: inline-block; padding: .22rem .75rem; border-radius: 999px; font-size: .76rem; font-weight: 500; border: 1px solid currentColor; background: rgba(255, 255, 255, .06); }
.stApp .sev-High, .stApp .sev-Critical { color: var(--high); }
.stApp .sev-Medium { color: var(--medium); }
.stApp .sev-Low { color: var(--low); }

/* ---------- AI result ---------- */
.st-key-result { max-width: 780px; margin: 1.6rem auto 0; padding: 1.6rem 1.9rem; }
.km-source { display: flex; align-items: center; gap: .6rem; font-size: .78rem; color: var(--ink-dim); margin-bottom: 1rem; }
.st-key-result h1, .st-key-result h2, .st-key-result h3 {
  font-weight: 500; font-size: 1.12rem; letter-spacing: -.01em; margin: 1.5rem 0 .5rem; padding: 0; color: #fff;
}
.st-key-result h1:first-of-type, .st-key-result h2:first-of-type, .st-key-result h3:first-of-type { margin-top: .3rem; }
.st-key-result p, .st-key-result li { color: var(--ink-dim); line-height: 1.7; font-size: .95rem; }
.st-key-result strong { color: #fff; font-weight: 500; }
.st-key-result code {
  font-family: 'Geist Mono', ui-monospace, monospace; font-size: .82rem; color: #e6e1ff;
  background: rgba(255, 255, 255, .1); border-radius: 8px; padding: .12rem .45rem;
}
.st-key-result pre { background: rgba(6, 6, 24, .55) !important; border: 1px solid var(--glass-line); border-radius: 18px; }
.st-key-result pre code { background: transparent; padding: 0; }
.km-rows { display: grid; gap: 1.1rem; }
.km-row small { color: var(--ink-faint); font-size: .74rem; letter-spacing: .06em; text-transform: uppercase; display: block; margin-bottom: .25rem; }
.km-row div { color: var(--ink); line-height: 1.6; }

/* alerts / spinner */
[data-testid="stAlert"] {
  max-width: 780px; margin: 1.2rem auto 0; border-radius: 20px; border: 1px solid rgba(255, 194, 122, .4);
  background: rgba(255, 194, 122, .12); backdrop-filter: blur(18px);
}
[data-testid="stAlert"] * { color: #ffe2b8 !important; }
[data-testid="stSpinner"] { max-width: 780px; margin: 1.2rem auto 0; justify-content: center; }

.km-foot { text-align: center; color: var(--ink-faint); font-size: .8rem; margin-top: 4rem; }
"""


def inject_theme():
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def nav():
    st.markdown(
        '<div class="km-nav"><div class="km-logo"><span class="km-ring"></span>KubeMind</div>'
        '<div class="km-links"><a href="#analyze">AI Analysis</a><a href="#overview">Overview</a>'
        '<a href="#pods">Pods</a></div></div>',
        unsafe_allow_html=True,
    )


def hero():
    st.markdown(
        '<div class="km-hero"><h1>Fix Kubernetes issues<br>before they spread</h1>'
        "<p>Pick a pod and KubeMind AI finds the likely root cause, rates the severity and "
        "suggests safe commands to confirm it.</p></div>"
        '<div id="analyze"></div>',
        unsafe_allow_html=True,
    )


def section(anchor, title, subtitle):
    st.markdown(
        f'<div class="km-section" id="{anchor}"><h2>{escape(title)}</h2><p>{escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def chips(items):
    inner = "".join(f'<span class="km-chip">{escape(str(i))}</span>' for i in items)
    st.markdown(f'<div class="km-chips">{inner}</div>', unsafe_allow_html=True)


def metrics(total, healthy, problems, restarts):
    cards = [
        ("Total Pods", total, ""),
        ("Healthy Pods", healthy, "good"),
        ("Pods with Issues", problems, "warn" if problems else ""),
        ("Total Restarts", restarts, ""),
    ]
    html = "".join(
        f'<div class="km-glass km-metric {cls}"><small>{label}</small><b>{value}</b></div>'
        for label, value, cls in cards
    )
    st.markdown(f'<div class="km-metrics">{html}</div>', unsafe_allow_html=True)


def pod_table(rows):
    body = ""
    for r in rows:
        sev = escape(r["Severity"])
        body += (
            f'<tr><td class="km-name">{escape(r["Pod Name"])}</td>'
            f'<td>{escape(r["Namespace"])}</td>'
            f'<td>{escape(r["Status"])}</td>'
            f'<td>{escape(r["Issue"])}</td>'
            f'<td><span class="km-pill sev-{sev}">{sev}</span></td>'
            f'<td class="num">{r["Restarts"]}</td></tr>'
        )
    head = "".join(
        f'<th{" class=num" if h == "Restarts" else ""}>{h}</th>'
        for h in ["Pod Name", "Namespace", "Status", "Issue", "Severity", "Restarts"]
    )
    st.markdown(
        f'<div class="km-glass km-table-wrap"><table class="km-table"><thead><tr>{head}</tr></thead>'
        f"<tbody>{body}</tbody></table></div>",
        unsafe_allow_html=True,
    )


def source_line(source):
    st.markdown(
        f'<div class="km-source"><span class="km-pill sev-Low"><span class="km-dot"></span>'
        f"{escape(source)}</span></div>",
        unsafe_allow_html=True,
    )


def diagnosis_rows(analysis):
    sev = escape(analysis["severity"])
    rows = [
        ("Problem", escape(analysis["issue"])),
        ("Severity", f'<span class="km-pill sev-{sev}">{sev}</span>'),
        ("Likely cause", escape(analysis["cause"])),
        ("Suggested solution", escape(analysis["solution"])),
    ]
    html = "".join(f'<div class="km-row"><small>{k}</small><div>{v}</div></div>' for k, v in rows)
    st.markdown(f'<div class="km-rows">{html}</div>', unsafe_allow_html=True)