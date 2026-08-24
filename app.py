"""
CYBERWATCH PRO — Fixed & Clean Version
All color bugs resolved. No dynamic color conversion.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="CyberWatch Pro",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ─────────────────────────────────────────────────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --bg:#fdf6f2; --p50:#fff4ef; --p100:#ffe8de; --p200:#ffd0bc;
  --p300:#ffb49a; --p400:#ff8c6a; --p500:#f96a3a; --p600:#e0501f;
  --ink:#1c0f09; --ink2:#5c3d2e; --ink3:#9c7060; --ink4:#c9a898;
  --card:rgba(255,255,255,0.92); --cb:rgba(255,195,170,0.45);
  --s1:0 3px 14px rgba(180,80,40,0.09);
  --s2:0 8px 32px rgba(180,80,40,0.13);
  --s3:0 16px 56px rgba(180,80,40,0.18);
  --r:22px; --rsm:14px; --rxs:8px;
  --fd:'Cormorant Garamond',serif;
  --fb:'Plus Jakarta Sans',sans-serif;
  --fm:'JetBrains Mono',monospace;
  --ease:cubic-bezier(0.4,0,0.2,1);
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
.stApp{
  background-color:var(--bg);
  background-image:
    radial-gradient(ellipse 65% 40% at 8% 0%, rgba(255,168,120,0.20) 0%,transparent 65%),
    radial-gradient(ellipse 50% 35% at 92% 95%,rgba(255,185,148,0.16) 0%,transparent 65%),
    radial-gradient(ellipse 35% 25% at 52% 48%,rgba(255,228,210,0.22) 0%,transparent 65%);
  font-family:var(--fb);color:var(--ink);
}
#MainMenu,footer,header,[data-testid="stToolbar"],[data-testid="stDecoration"]{
  visibility:hidden!important;display:none!important;}
.block-container{max-width:1560px!important;padding:1.25rem 2rem 3rem!important;}

/* SIDEBAR */
[data-testid="stSidebar"]{
  background:linear-gradient(170deg,#fff8f4 0%,#ffe9dc 55%,#ffddd0 100%)!important;
  border-right:1.5px solid var(--p200)!important;
}
[data-testid="stSidebarContent"]{padding:1.25rem 1.1rem;}
div[data-baseweb="select"]>div{
  background:rgba(255,255,255,0.88)!important;
  border:1.5px solid var(--p200)!important;
  border-radius:var(--rsm)!important;
  font-family:var(--fb)!important;font-size:0.82rem!important;
}
div[data-baseweb="select"]>div:hover{
  border-color:var(--p400)!important;
  box-shadow:0 0 0 3px rgba(249,106,58,0.10)!important;
}
label,p{font-family:var(--fb)!important;color:var(--ink2)!important;font-size:0.82rem!important;}

/* HERO */
.hero{
  background:linear-gradient(135deg,#fff4ee 0%,#ffe6d5 40%,#ffd5be 100%);
  border:1.5px solid var(--p200);border-radius:var(--r);
  padding:1.75rem 2.25rem;margin-bottom:1.5rem;
  box-shadow:var(--s2);position:relative;overflow:hidden;
}
.hero::after{
  content:'';position:absolute;top:-80px;right:-80px;
  width:260px;height:260px;border-radius:50%;
  background:radial-gradient(circle,rgba(249,106,58,0.12),transparent 65%);
  pointer-events:none;
}
.hero-eye{
  font-family:var(--fm);font-size:0.62rem;font-weight:500;
  text-transform:uppercase;letter-spacing:0.18em;
  color:var(--p500);margin-bottom:0.4rem;
  display:flex;align-items:center;gap:0.5rem;
}
.hero-title{font-family:var(--fd);font-size:2.3rem;font-weight:700;color:var(--ink);line-height:1.15;}
.hero-title em{
  font-style:italic;
  background:linear-gradient(135deg,#e84e1a,#f96a3a,#ff9a6e);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;
}
.hero-desc{font-size:0.875rem;color:var(--ink2);margin-top:0.35rem;line-height:1.6;}
.spills{display:flex;gap:0.65rem;flex-wrap:wrap;margin-top:0.9rem;}
.spill{
  display:inline-flex;align-items:center;gap:0.35rem;
  background:rgba(255,255,255,0.72);border:1px solid var(--p300);
  border-radius:100px;padding:0.22rem 0.75rem;
  font-size:0.7rem;font-weight:600;color:var(--ink2);font-family:var(--fm);
}
.pulse{width:6px;height:6px;border-radius:50%;background:var(--p500);animation:pulse 2s infinite;}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:0.35;transform:scale(0.65);}}

/* KPI */
.kgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:1rem;margin-bottom:1.5rem;}
.kpi{
  background:var(--card);border:1.5px solid var(--cb);border-radius:var(--r);
  padding:1.25rem 1.3rem;box-shadow:var(--s1);position:relative;overflow:hidden;
  transition:transform 0.28s var(--ease),box-shadow 0.28s var(--ease);cursor:default;
}
.kpi:hover{transform:translateY(-4px);box-shadow:var(--s3);}
.kstripe{position:absolute;top:0;left:0;right:0;height:3px;border-radius:var(--r) var(--r) 0 0;}
.kicon{font-size:1.4rem;margin-bottom:0.45rem;}
.kval{font-family:var(--fm);font-size:1.75rem;font-weight:500;line-height:1;color:var(--ink);}
.klbl{font-size:0.7rem;color:var(--ink3);text-transform:uppercase;letter-spacing:0.1em;margin-top:0.28rem;font-weight:600;}
.ksub{font-size:0.67rem;color:var(--ink4);margin-top:0.12rem;font-family:var(--fm);}
.kbadge{
  position:absolute;top:0.9rem;right:1rem;
  font-size:0.65rem;font-family:var(--fm);
  padding:0.15rem 0.45rem;border-radius:100px;font-weight:500;
}
.kbadge.r{background:rgba(251,113,133,0.12);color:#e11d48;}
.kbadge.g{background:rgba(34,197,94,0.12);color:#16a34a;}

/* PIN CARD */
.pcard{
  background:var(--card);border:1.5px solid var(--cb);border-radius:var(--r);
  padding:1.25rem 1.35rem 1.1rem;box-shadow:var(--s1);
  transition:transform 0.28s var(--ease),box-shadow 0.28s var(--ease),border-color 0.28s;
  margin-bottom:1.15rem;position:relative;overflow:hidden;
}
.pcard:hover{transform:translateY(-3px) scale(1.003);box-shadow:var(--s3);border-color:var(--p300);}
.pcard::before{
  content:'';position:absolute;top:-55px;right:-55px;
  width:130px;height:130px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,155,100,0.08),transparent);pointer-events:none;
}
.chead{
  display:flex;align-items:center;justify-content:space-between;
  margin-bottom:0.75rem;padding-bottom:0.65rem;
  border-bottom:1px dashed rgba(255,175,140,0.3);
}
.ctitle{font-family:var(--fd);font-size:1rem;font-weight:600;color:var(--ink);display:flex;align-items:center;gap:0.4rem;}
.ctag{font-size:0.6rem;font-family:var(--fm);font-weight:500;text-transform:uppercase;letter-spacing:0.09em;padding:0.16rem 0.52rem;border-radius:100px;}
.ctag.p0{background:#fff4ef;color:#e0501f;border:1px solid #ffd0bc;}
.ctag.p1{background:#fff0f2;color:#be123c;border:1px solid #fecdd3;}
.ctag.p2{background:#f5f0ff;color:#6d28d9;border:1px solid #ddd6fe;}
.ctag.p3{background:#f0fdfa;color:#0f766e;border:1px solid #99f6e4;}
.ctag.p4{background:#fffbeb;color:#b45309;border:1px solid #fde68a;}
.ctag.p5{background:#f0f9ff;color:#0369a1;border:1px solid #bae6fd;}
.ctag.p6{background:#f0fdf4;color:#15803d;border:1px solid #bbf7d0;}

/* SECTION LABEL */
.slbl{
  display:flex;align-items:center;gap:0.7rem;
  font-size:0.65rem;font-weight:700;text-transform:uppercase;letter-spacing:0.18em;
  color:var(--ink3);margin:1.4rem 0 0.9rem;font-family:var(--fm);
}
.slbl::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,var(--p200),transparent);}

/* TABS */
.stTabs [data-baseweb="tab-list"]{
  background:var(--p50)!important;border-radius:var(--rsm)!important;
  border:1.5px solid var(--p100)!important;padding:0.3rem!important;gap:0.25rem!important;
}
.stTabs [data-baseweb="tab"]{
  background:transparent!important;border-radius:var(--rxs)!important;
  color:var(--ink3)!important;font-family:var(--fb)!important;
  font-size:0.8rem!important;font-weight:500!important;
  padding:0.4rem 1rem!important;border:none!important;
}
.stTabs [aria-selected="true"]{
  background:white!important;color:var(--p600)!important;
  box-shadow:0 1px 4px rgba(180,80,40,0.06)!important;font-weight:600!important;
}

/* INSIGHT */
.insight{
  background:linear-gradient(135deg,var(--p50),rgba(255,255,255,0.8));
  border:1.5px solid var(--p200);border-left:4px solid var(--p500);
  border-radius:var(--rsm);padding:0.85rem 1rem;margin-top:0.75rem;
  font-size:0.78rem;color:var(--ink2);line-height:1.6;
}
.insight strong{color:var(--p600);font-weight:600;}

/* SIDEBAR BLOCK */
.sb{background:rgba(255,255,255,0.5);border:1.5px solid var(--p100);border-radius:var(--rsm);padding:0.85rem 0.95rem;margin-bottom:0.8rem;}
.sbt{font-size:0.62rem;font-weight:700;text-transform:uppercase;letter-spacing:0.14em;color:var(--p500);margin-bottom:0.5rem;font-family:var(--fm);}

::-webkit-scrollbar{width:5px;}
::-webkit-scrollbar-track{background:var(--p50);}
::-webkit-scrollbar-thumb{background:var(--p300);border-radius:3px;}
</style>
"""

# ── FIXED COLOR PALETTES ──────────────────────────────────────────────────
# All colors pre-defined as proper rgba strings — NO dynamic conversion
COLORS = [
    "#f96a3a", "#fb7185", "#8b5cf6", "#0ea5e9",
    "#14b8a6", "#f59e0b", "#e879f9", "#22c55e",
    "#f97316", "#64748b"
]
FILL_COLORS = [
    "rgba(249,106,58,0.12)",  "rgba(251,113,133,0.12)",
    "rgba(139,92,246,0.12)",  "rgba(14,165,233,0.12)",
    "rgba(20,184,166,0.12)",  "rgba(245,158,11,0.12)",
    "rgba(232,121,249,0.12)", "rgba(34,197,94,0.12)",
    "rgba(249,115,22,0.12)",  "rgba(100,116,139,0.12)",
]
RADAR_FILL = [
    "rgba(249,106,58,0.18)",  "rgba(251,113,133,0.18)",
    "rgba(139,92,246,0.18)",  "rgba(14,165,233,0.18)",
]
SEV_COLOR = {
    "Critical": "#fb7185",
    "High":     "#f59e0b",
    "Medium":   "#0ea5e9",
    "Low":      "#22c55e",
}
SEV_FILL = {
    "Critical": "rgba(251,113,133,0.18)",
    "High":     "rgba(245,158,11,0.18)",
    "Medium":   "rgba(14,165,233,0.18)",
    "Low":      "rgba(34,197,94,0.18)",
}

# ── PLOTLY BASE ───────────────────────────────────────────────────────────
BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Plus Jakarta Sans,sans-serif", color="#5c3d2e", size=11),
    margin=dict(l=6, r=6, t=6, b=6),
    xaxis=dict(gridcolor="rgba(255,175,140,0.15)", zeroline=False,
               linecolor="rgba(255,175,140,0.2)", tickfont=dict(size=10, color="#9c7060")),
    yaxis=dict(gridcolor="rgba(255,175,140,0.15)", zeroline=False,
               linecolor="rgba(255,175,140,0.2)", tickfont=dict(size=10, color="#9c7060")),
    hoverlabel=dict(bgcolor="rgba(255,250,247,0.97)", bordercolor="rgba(249,106,58,0.4)",
                    font=dict(family="JetBrains Mono,monospace", size=11, color="#1c0f09")),
    legend=dict(bgcolor="rgba(255,255,255,0.7)", bordercolor="rgba(255,180,140,0.3)",
                borderwidth=1, font=dict(size=10, color="#5c3d2e")),
)

def BL(**kw):
    d = {**BASE}
    if "legend" in kw:
        d.pop("legend", None)
    d.update(kw)
    return d

# ── DATA ─────────────────────────────────────────────────────────────────
@st.cache_data
def load(path):
    df = pd.read_csv(path, parse_dates=["timestamp"])
    df["date"]     = df["timestamp"].dt.date
    df["hour"]     = df["timestamp"].dt.hour
    df["day"]      = df["timestamp"].dt.day_name()
    df["bytes_mb"] = (df["bytes_transferred"] / 1_048_576).round(3)
    return df

def filt(df, types, sevs, d0, d1):
    m = pd.Series(True, index=df.index)
    if types: m &= df["attack_type"].isin(types)
    if sevs:  m &= df["severity"].isin(sevs)
    m &= (df["date"] >= d0) & (df["date"] <= d1)
    return df[m].copy()

def get_anom(df, zt):
    df = df.copy()
    mu  = df["anomaly_score"].mean()
    sig = df["anomaly_score"].std()
    df["z"] = (df["anomaly_score"] - mu) / (sig if sig > 0 else 1)
    return df[df["z"] > zt].sort_values("z", ascending=False)

# ── CHARTS ────────────────────────────────────────────────────────────────

def chart_timeline(df):
    """Fixed: pre-defined fillcolors, no dynamic conversion"""
    daily = df.groupby(["date", "attack_type"]).size().reset_index(name="count")
    fig = go.Figure()
    types = sorted(daily["attack_type"].unique())
    for i, t in enumerate(types):
        d = daily[daily["attack_type"] == t]
        fig.add_trace(go.Scatter(
            x=d["date"], y=d["count"],
            name=t, mode="lines",
            line=dict(width=2.5, color=COLORS[i % len(COLORS)]),
            fill="tozeroy",
            fillcolor=FILL_COLORS[i % len(FILL_COLORS)],
            hovertemplate=f"<b>{t}</b><br>Date: %{{x}}<br>Attacks: %{{y}}<extra></extra>",
        ))
    fig.update_layout(**BL(height=255, showlegend=True,
                            legend=dict(orientation="h", y=-0.28, x=0,
                                        bgcolor="rgba(0,0,0,0)", font=dict(size=10))))
    return fig


def chart_donut(df):
    c = df["attack_type"].value_counts().reset_index()
    c.columns = ["t", "n"]
    fig = go.Figure(go.Pie(
        labels=c["t"], values=c["n"], hole=0.62,
        marker=dict(colors=COLORS[:len(c)],
                    line=dict(color="rgba(255,255,255,0.9)", width=2.5)),
        pull=[0.04 if i == 0 else 0 for i in range(len(c))],
        textposition="outside", textfont_size=10,
        hovertemplate="<b>%{label}</b><br>Count: %{value}<br>%{percent}<extra></extra>",
    ))
    fig.update_layout(**BL(height=290, showlegend=True,
                            legend=dict(orientation="v", y=0.5, x=1.0, font=dict(size=10))))
    return fig


def chart_countries(df):
    top = df["source_country"].value_counts().nlargest(10).reset_index()
    top.columns = ["c", "n"]
    top["pct"] = (top["n"] / top["n"].sum() * 100).round(1)
    fig = go.Figure(go.Bar(
        x=top["n"], y=top["c"], orientation="h",
        marker=dict(
            color=top["n"],
            colorscale=[[0,"#ffd0bc"],[0.4,"#ff8c6a"],[0.75,"#f96a3a"],[1,"#c43a0f"]],
            line=dict(width=0),
        ),
        text=[f"{p}%" for p in top["pct"]],
        textposition="outside",
        textfont=dict(size=10, color="#5c3d2e"),
        hovertemplate="<b>%{y}</b><br>Attacks: %{x}<extra></extra>",
    ))
    fig.update_layout(**BL(height=330, showlegend=False,
                            coloraxis_showscale=False,
                            yaxis=dict(categoryorder="total ascending")))
    return fig


def chart_severity_gauge(df):
    sevs   = ["Critical", "High", "Medium", "Low"]
    colors = [SEV_COLOR[s] for s in sevs]
    total  = max(len(df), 1)
    fig = make_subplots(
        rows=1, cols=4,
        specs=[[{"type":"indicator"}]*4],
        horizontal_spacing=0.02
    )
    for i, s in enumerate(sevs):
        cnt = len(df[df["severity"] == s])
        pct = cnt / total * 100
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=pct,
            number=dict(suffix="%", font=dict(size=20, color=colors[i],
                                               family="JetBrains Mono")),
            title=dict(text=s, font=dict(size=11, color="#5c3d2e",
                                          family="Plus Jakarta Sans")),
            gauge=dict(
                axis=dict(range=[0, 100], tickfont=dict(size=8)),
                bar=dict(color=colors[i], thickness=0.55),
                bgcolor="rgba(255,244,238,0.6)",
                bordercolor="rgba(255,175,140,0.3)",
                steps=[dict(range=[0, 100], color="rgba(255,200,170,0.12)")],
            ),
        ), row=1, col=i+1)
    fig.update_layout(**BL(height=210))
    return fig


def chart_heatmap(df):
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    piv  = df.groupby(["day","hour"]).size().reset_index(name="n")
    piv["day"] = pd.Categorical(piv["day"], categories=days, ordered=True)
    piv  = piv.sort_values(["day","hour"])
    fig  = go.Figure(go.Heatmap(
        x=piv["hour"], y=piv["day"], z=piv["n"],
        colorscale=[[0,"#fff8f5"],[0.25,"#ffd0bc"],[0.55,"#ff8c6a"],[0.8,"#f96a3a"],[1,"#c43a0f"]],
        xgap=2, ygap=2,
        colorbar=dict(thickness=10, len=0.8, tickfont=dict(size=9)),
        hovertemplate="<b>%{y} — %{x}:00</b><br>Attacks: %{z}<extra></extra>",
    ))
    fig.update_layout(**BL(height=255,
                            xaxis=dict(title="Hour of Day", dtick=3,
                                       tickfont=dict(size=10)),
                            yaxis=dict(title="")))
    return fig


def chart_geomap(df):
    coords = {
        "China":       (35.86, 104.19),
        "Russia":      (61.52, 105.31),
        "North Korea": (40.33, 127.51),
        "Iran":        (32.42,  53.68),
        "Nigeria":     ( 9.08,   8.67),
        "Brazil":      (-14.23, -51.92),
        "Romania":     (45.94,  24.96),
        "India":       (20.59,  78.96),
        "Anonymous":   ( 0.0,    0.0),
    }
    c = df["source_country"].value_counts().reset_index()
    c.columns = ["country","n"]
    c[["lat","lon"]] = c["country"].map(coords).apply(
        lambda x: pd.Series(x) if isinstance(x, tuple) else pd.Series([None, None])
    )
    c = c.dropna(subset=["lat","lon"])
    fig = go.Figure(go.Scattergeo(
        lat=c["lat"], lon=c["lon"],
        text=c["country"], customdata=c["n"],
        mode="markers",
        marker=dict(
            size=c["n"] / c["n"].max() * 50 + 10,
            color=c["n"],
            colorscale=[[0,"#ffd0bc"],[0.5,"#f96a3a"],[1,"#c43a0f"]],
            line=dict(width=2, color="rgba(255,255,255,0.9)"),
            opacity=0.88,
            colorbar=dict(thickness=10, title=dict(text="Attacks",
                                                    font=dict(size=10))),
        ),
        hovertemplate="<b>%{text}</b><br>Attacks: %{customdata}<extra></extra>",
    ))
    fig.update_geos(
        showcoastlines=True,  coastlinecolor="rgba(160,110,80,0.3)",
        showland=True,        landcolor="rgba(255,242,234,0.95)",
        showocean=True,       oceancolor="rgba(219,239,254,0.85)",
        showlakes=True,       lakecolor="rgba(186,230,253,0.7)",
        showcountries=True,   countrycolor="rgba(160,110,80,0.15)",
        showframe=False,      bgcolor="rgba(0,0,0,0)",
        projection_type="natural earth",
    )
    fig.update_layout(**BL(height=350, geo=dict(bgcolor="rgba(0,0,0,0)")))
    return fig


def chart_scatter(df):
    fig = px.scatter(
        df, x="duration_seconds", y="bytes_mb",
        color="severity", size="anomaly_score", size_max=22,
        color_discrete_map=SEV_COLOR,
        hover_data=["attack_type","source_country"],
        opacity=0.72,
    )
    fig.update_traces(marker=dict(line=dict(width=1, color="rgba(255,255,255,0.85)")))
    fig.update_layout(**BL(height=275,
                            xaxis=dict(title="Duration (seconds)"),
                            yaxis=dict(title="Data Transferred (MB)"),
                            showlegend=True,
                            legend=dict(orientation="h", y=-0.28, x=0)))
    return fig


def chart_radar(df):
    """Fixed: pre-defined fill colors"""
    pt    = df.groupby(["attack_type","severity"]).size().reset_index(name="count")
    types = sorted(df["attack_type"].unique())
    sevs  = ["Critical","High","Medium","Low"]
    fig   = go.Figure()
    for i, s in enumerate(sevs):
        sub  = pt[pt["severity"] == s]
        vals = [sub[sub["attack_type"]==t]["count"].sum() for t in types]
        vals_closed = vals + [vals[0]]
        types_closed = list(types) + [types[0]]
        fig.add_trace(go.Scatterpolar(
            r=vals_closed, theta=types_closed,
            fill="toself", name=s,
            line=dict(color=SEV_COLOR[s], width=2),
            fillcolor=SEV_FILL[s],
            hovertemplate=f"<b>{s}</b><br>%{{theta}}: %{{r}}<extra></extra>",
        ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans,sans-serif", color="#5c3d2e", size=11),
        margin=dict(l=6, r=6, t=6, b=6),
        hoverlabel=dict(bgcolor="rgba(255,250,247,0.97)", bordercolor="rgba(249,106,58,0.4)",
                        font=dict(family="JetBrains Mono,monospace", size=11, color="#1c0f09")),
        height=310,
        polar=dict(
            bgcolor="rgba(255,244,238,0.5)",
            radialaxis=dict(gridcolor="rgba(255,175,140,0.25)",
                            tickfont=dict(size=8, color="#9c7060"),
                            linecolor="rgba(255,175,140,0.3)"),
            angularaxis=dict(gridcolor="rgba(255,175,140,0.2)",
                             tickfont=dict(size=9, color="#5c3d2e"),
                             linecolor="rgba(255,175,140,0.3)"),
        ),
        showlegend=True,
        legend=dict(orientation="h", y=-0.08, x=0,
                    bgcolor="rgba(0,0,0,0)", font=dict(size=10)),
    )
    return fig


def chart_protocol_bar(df):
    pt = df.groupby(["protocol","severity"]).size().reset_index(name="n")
    fig = px.bar(pt, x="protocol", y="n", color="severity",
                 color_discrete_map=SEV_COLOR, barmode="stack")
    fig.update_traces(marker_line_width=0,
                      hovertemplate="<b>%{x}</b><br>%{fullData.name}: %{y}<extra></extra>")
    fig.update_layout(**BL(height=255, showlegend=True,
                            legend=dict(orientation="h", y=-0.32, x=0),
                            xaxis=dict(title="Protocol"),
                            yaxis=dict(title="Count")))
    return fig


def chart_sunburst(df):
    fig = px.sunburst(df, path=["protocol","attack_type","severity"],
                      color_discrete_sequence=COLORS)
    fig.update_traces(
        insidetextorientation="radial",
        marker=dict(line=dict(width=2, color="rgba(255,255,255,0.75)")),
        hovertemplate="<b>%{label}</b><br>Count: %{value}<extra></extra>",
    )
    fig.update_layout(**BL(height=320))
    return fig


def chart_treemap(df):
    c = df.groupby(["source_country","attack_type"]).size().reset_index(name="n")
    fig = px.treemap(c, path=["source_country","attack_type"], values="n",
                     color="n",
                     color_continuous_scale=[[0,"#ffe8de"],[0.5,"#f96a3a"],[1,"#c43a0f"]])
    fig.update_traces(
        textfont=dict(family="Plus Jakarta Sans", size=11),
        marker=dict(line=dict(width=2, color="rgba(255,255,255,0.8)")),
        hovertemplate="<b>%{label}</b><br>Attacks: %{value}<extra></extra>",
    )
    fig.update_layout(**BL(height=300, coloraxis_showscale=False))
    return fig


def chart_waterfall(df):
    daily = df.groupby("date").size().reset_index(name="n").sort_values("date").head(14)
    fig = go.Figure(go.Waterfall(
        x=[str(d) for d in daily["date"]],
        y=daily["n"],
        measure=["absolute"] + ["relative"] * (len(daily) - 1),
        connector=dict(line=dict(color="rgba(255,175,140,0.3)", width=1, dash="dot")),
        text=daily["n"], textposition="outside",
        textfont=dict(size=9, color="#5c3d2e"),
        increasing=dict(marker=dict(color="#f96a3a")),
        decreasing=dict(marker=dict(color="#22c55e")),
        totals=dict(marker=dict(color="#8b5cf6")),
        hovertemplate="<b>%{x}</b><br>Attacks: %{y}<extra></extra>",
    ))
    fig.update_layout(**BL(height=250, showlegend=False,
                            xaxis=dict(tickangle=-30, tickfont=dict(size=9))))
    return fig


def chart_violin(df):
    fig = go.Figure()
    for s in ["Critical","High","Medium","Low"]:
        sub = df[df["severity"] == s]
        fig.add_trace(go.Violin(
            y=sub["anomaly_score"], name=s,
            line_color=SEV_COLOR[s],
            fillcolor=SEV_FILL[s],
            meanline_visible=True, box_visible=True,
            points="outliers",
            hovertemplate=f"<b>{s}</b><br>Score: %{{y:.2f}}<extra></extra>",
        ))
    fig.update_layout(**BL(height=275, showlegend=False,
                            yaxis=dict(title="Anomaly Score")))
    return fig


def chart_anom_scatter(adf):
    fig = px.scatter(
        adf.head(40), x="anomaly_score", y="z",
        color="severity", size="anomaly_score", size_max=20,
        color_discrete_map=SEV_COLOR,
        hover_data=["attack_type","source_country"],
        opacity=0.78,
    )
    fig.update_traces(marker=dict(line=dict(width=1, color="rgba(255,255,255,0.85)")))
    fig.update_layout(**BL(height=265,
                            xaxis=dict(title="Anomaly Score"),
                            yaxis=dict(title="Z-Score"),
                            showlegend=True,
                            legend=dict(orientation="h", y=-0.28, x=0)))
    return fig

# ── CARD WRAPPER ──────────────────────────────────────────────────────────
def pc(title, icon, tag, fig, cls="p0", key=None):
    st.markdown(f"""
    <div class="pcard">
      <div class="chead">
        <div class="ctitle">{icon}&nbsp;{title}</div>
        <span class="ctag {cls}">{tag}</span>
      </div>
    </div>""", unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True,
                    config={"displayModeBar": False},
                    key=key or f"chart_{title[:8]}")

# ── MAIN ──────────────────────────────────────────────────────────────────
def main():
    st.markdown(CSS, unsafe_allow_html=True)

    try:
        df_raw = load("cyber_attacks.csv")
    except FileNotFoundError:
        st.error("⚠️ cyber_attacks.csv not found. Make sure it is in the same folder as app.py")
        st.stop()

    # ── SIDEBAR ──────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center;padding:0.75rem 0 1.25rem;">
          <div style="font-size:2rem;margin-bottom:0.2rem;">🛡️</div>
          <div style="font-family:'Cormorant Garamond',serif;font-size:1.15rem;
               font-weight:700;color:#1c0f09;">CyberWatch Pro</div>
          <div style="font-size:0.58rem;color:#c9a898;letter-spacing:0.18em;
               font-family:'JetBrains Mono',monospace;text-transform:uppercase;margin-top:0.1rem;">
               Threat Intelligence v3</div>
        </div>""", unsafe_allow_html=True)

        st.markdown('<div class="sb"><div class="sbt">🎯 Attack Type</div>', unsafe_allow_html=True)
        all_t = sorted(df_raw["attack_type"].unique())
        sel_t = st.multiselect("", all_t, default=all_t, label_visibility="collapsed")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="sb"><div class="sbt">⚡ Severity</div>', unsafe_allow_html=True)
        sel_s = st.multiselect("", ["Critical","High","Medium","Low"],
                                default=["Critical","High","Medium","Low"],
                                label_visibility="collapsed")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="sb"><div class="sbt">📅 Date Range</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: d0 = st.date_input("From", df_raw["date"].min())
        with c2: d1 = st.date_input("To",   df_raw["date"].max())
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="sb"><div class="sbt">🔬 Anomaly Z-Threshold</div>', unsafe_allow_html=True)
        z_thr = st.slider("", 1.0, 5.0, 2.5, 0.1,
                           label_visibility="collapsed", format="%.1f")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
        <div style="padding:0.85rem;background:rgba(255,255,255,0.45);
             border-radius:12px;border:1.5px solid rgba(255,195,170,0.4);">
          <div style="font-size:0.58rem;color:#c9a898;text-transform:uppercase;
               letter-spacing:0.14em;font-family:'JetBrains Mono',monospace;margin-bottom:0.55rem;">
               Severity Legend</div>
          <div style="display:flex;flex-direction:column;gap:0.38rem;">
            <div style="display:flex;align-items:center;gap:0.5rem;font-size:0.74rem;color:#5c3d2e;">
              <span style="width:8px;height:8px;border-radius:50%;background:#fb7185;flex-shrink:0;"></span>Critical</div>
            <div style="display:flex;align-items:center;gap:0.5rem;font-size:0.74rem;color:#5c3d2e;">
              <span style="width:8px;height:8px;border-radius:50%;background:#f59e0b;flex-shrink:0;"></span>High</div>
            <div style="display:flex;align-items:center;gap:0.5rem;font-size:0.74rem;color:#5c3d2e;">
              <span style="width:8px;height:8px;border-radius:50%;background:#0ea5e9;flex-shrink:0;"></span>Medium</div>
            <div style="display:flex;align-items:center;gap:0.5rem;font-size:0.74rem;color:#5c3d2e;">
              <span style="width:8px;height:8px;border-radius:50%;background:#22c55e;flex-shrink:0;"></span>Low</div>
          </div>
        </div>""", unsafe_allow_html=True)

    # ── FILTER ───────────────────────────────────────────────────────────
    df   = filt(df_raw, sel_t, sel_s, d0, d1)
    anom = get_anom(df, z_thr)

    if len(df) == 0:
        st.warning("No data matches current filters. Adjust the sidebar.")
        st.stop()

    total    = len(df)
    critical = len(df[df["severity"] == "Critical"])
    top_c    = df["source_country"].value_counts().idxmax()
    top_a    = df["attack_type"].value_counts().idxmax()
    anom_n   = len(anom)

    # ── HERO ─────────────────────────────────────────────────────────────
    st.markdown(f"""
    <div class="hero">
      <div class="hero-eye"><span class="pulse"></span>Live Threat Intelligence Feed</div>
      <div class="hero-title">Cyber Attack <em>Intelligence</em> Platform</div>
      <div class="hero-desc">Advanced threat analytics · Anomaly detection · Geo intelligence · Behavioral profiling</div>
      <div class="spills">
        <span class="spill"><span class="pulse"></span>{total:,} Events</span>
        <span class="spill">📅 {d0} → {d1}</span>
        <span class="spill">🌍 {df['source_country'].nunique()} Countries</span>
        <span class="spill">⚠️ {anom_n} Anomalies</span>
      </div>
    </div>""", unsafe_allow_html=True)

    # ── KPIs ─────────────────────────────────────────────────────────────
    st.markdown(f"""
    <div class="kgrid">
      <div class="kpi">
        <div class="kstripe" style="background:linear-gradient(90deg,#f96a3a,#ffb08a);"></div>
        <div class="kicon">🛡️</div>
        <div class="kval">{total:,}</div>
        <div class="klbl">Total Attacks</div>
        <div class="ksub">events logged</div>
      </div>
      <div class="kpi">
        <div class="kstripe" style="background:linear-gradient(90deg,#fb7185,#fda4af);"></div>
        <span class="kbadge r">🔴 High</span>
        <div class="kicon">🚨</div>
        <div class="kval">{critical:,}</div>
        <div class="klbl">Critical Events</div>
        <div class="ksub">{critical/total*100:.1f}% of total</div>
      </div>
      <div class="kpi">
        <div class="kstripe" style="background:linear-gradient(90deg,#8b5cf6,#c4b5fd);"></div>
        <div class="kicon">🌍</div>
        <div class="kval" style="font-size:1.15rem;padding-top:0.2rem;">{top_c}</div>
        <div class="klbl">Top Threat Origin</div>
        <div class="ksub">most attacks from</div>
      </div>
      <div class="kpi">
        <div class="kstripe" style="background:linear-gradient(90deg,#0ea5e9,#7dd3fc);"></div>
        <div class="kicon">💥</div>
        <div class="kval" style="font-size:1.05rem;padding-top:0.2rem;">{top_a}</div>
        <div class="klbl">Top Attack Type</div>
        <div class="ksub">most frequent</div>
      </div>
      <div class="kpi">
        <div class="kstripe" style="background:linear-gradient(90deg,#f59e0b,#fcd34d);"></div>
        <span class="kbadge {'r' if anom_n>5 else 'g'}">{'⚠️ Alert' if anom_n>5 else '✅ Clear'}</span>
        <div class="kicon">🔬</div>
        <div class="kval">{anom_n}</div>
        <div class="klbl">Anomalies Flagged</div>
        <div class="ksub">z &gt; {z_thr:.1f} threshold</div>
      </div>
    </div>""", unsafe_allow_html=True)

    # ── TABS ─────────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Overview",
        "🌍 Geo Intelligence",
        "🔬 Anomaly Lab",
        "📈 Deep Analytics",
    ])

    # ════ TAB 1: OVERVIEW ════════════════════════════════════════════════
    with tab1:
        st.markdown('<div class="slbl">📈 Attack Timeline</div>', unsafe_allow_html=True)
        pc("Attacks Over Time by Type", "📈", "Time Series",
           chart_timeline(df), "p5", "t1")

        st.markdown('<div class="slbl">⚡ Severity Gauges</div>', unsafe_allow_html=True)
        pc("Severity Level Distribution", "⚡", "Gauge Chart",
           chart_severity_gauge(df), "p1", "t2")

        st.markdown('<div class="slbl">🔍 Distribution</div>', unsafe_allow_html=True)
        ca, cb = st.columns(2)
        with ca:
            pc("Attack Type Share", "🧩", "Donut", chart_donut(df), "p0", "t3")
        with cb:
            pc("Top Origin Countries", "🌍", "Bar Chart", chart_countries(df), "p4", "t4")

        cc, cd = st.columns(2)
        with cc:
            pc("Attack × Severity Radar", "🕸️", "Radar", chart_radar(df), "p2", "t5")
        with cd:
            pc("Protocol × Severity", "🔌", "Stacked Bar", chart_protocol_bar(df), "p3", "t6")

        st.markdown('<div class="slbl">🕐 Temporal Patterns</div>', unsafe_allow_html=True)
        pc("Attack Heatmap — Day × Hour", "🕐", "Heatmap", chart_heatmap(df), "p2", "t7")
        pc("Daily Attack Waterfall", "💧", "Waterfall", chart_waterfall(df), "p3", "t8")

    # ════ TAB 2: GEO ═════════════════════════════════════════════════════
    with tab2:
        st.markdown('<div class="slbl">🌐 Global Threat Map</div>', unsafe_allow_html=True)
        pc("Attack Origin World Map", "🌐", "Geo Intelligence",
           chart_geomap(df), "p6", "g1")

        ce, cf = st.columns([1, 1])
        with ce:
            pc("Country × Attack Treemap", "🗺️", "Treemap",
               chart_treemap(df), "p4", "g2")
        with cf:
            pc("Top 10 Countries", "📊", "Bar Chart",
               chart_countries(df), "p0", "g3")

        st.markdown('<div class="slbl">📋 Country Breakdown</div>', unsafe_allow_html=True)
        st.markdown("""<div class="pcard"><div class="chead">
          <div class="ctitle">🌏&nbsp;Attack Stats by Country</div>
          <span class="ctag p3">Data Table</span></div></div>""", unsafe_allow_html=True)
        cstats = df.groupby("source_country").agg(
            Total       =("attack_type","count"),
            Critical    =("severity", lambda x: (x=="Critical").sum()),
            Avg_Score   =("anomaly_score","mean"),
            Top_Attack  =("attack_type", lambda x: x.value_counts().idxmax()),
        ).reset_index().sort_values("Total", ascending=False)
        cstats["Avg_Score"] = cstats["Avg_Score"].round(2)
        cstats.columns = ["Country","Total Attacks","Critical","Avg Anomaly","Top Attack"]
        st.dataframe(cstats, use_container_width=True, hide_index=True)

    # ════ TAB 3: ANOMALY ═════════════════════════════════════════════════
    with tab3:
        st.markdown('<div class="slbl">⚠️ Anomaly Detection Engine</div>', unsafe_allow_html=True)

        if anom_n > 0:
            top_row = anom.iloc[0]
            st.markdown(f"""
            <div class="insight">
              <strong>🚨 Top Anomaly:</strong> A <strong>{top_row['attack_type']}</strong>
              attack from <strong>{top_row['source_country']}</strong>
              scored <strong>{top_row['anomaly_score']:.2f}</strong>
              (z = {top_row['z']:.2f}) — severity: <strong>{top_row['severity']}</strong>.
              This event is significantly above normal and warrants immediate review.
            </div>""", unsafe_allow_html=True)

        cg, ch = st.columns([1.2, 1])
        with cg:
            pc("Anomaly Score by Severity (Violin)", "🎻", "Violin",
               chart_violin(df), "p2", "a1")
        with ch:
            if anom_n > 0:
                pc("Flagged Events — Score vs Z", "🔴", "Scatter",
                   chart_anom_scatter(anom), "p1", "a2")

        st.markdown('<div class="slbl">📋 Flagged Events</div>', unsafe_allow_html=True)
        st.markdown("""<div class="pcard"><div class="chead">
          <div class="ctitle">⚠️&nbsp;Anomalous Events — Top 20</div>
          <span class="ctag p1">Z-Score Analysis</span></div></div>""", unsafe_allow_html=True)
        if anom_n == 0:
            st.markdown('<div style="text-align:center;padding:2rem;color:#c9a898;">✅ No anomalies at this threshold.</div>', unsafe_allow_html=True)
        else:
            disp = anom[["timestamp","attack_type","source_country","severity",
                          "anomaly_score","z","bytes_mb","duration_seconds"]].head(20).copy()
            disp.columns = ["Timestamp","Attack","Origin","Severity",
                             "Anomaly Score","Z-Score","Data (MB)","Duration (s)"]
            disp["Z-Score"]      = disp["Z-Score"].round(2)
            disp["Anomaly Score"] = disp["Anomaly Score"].round(2)
            st.dataframe(disp, use_container_width=True, hide_index=True)

    # ════ TAB 4: DEEP ANALYTICS ══════════════════════════════════════════
    with tab4:
        st.markdown('<div class="slbl">🔭 Deep Pattern Analysis</div>', unsafe_allow_html=True)

        ci, cj = st.columns([1, 1])
        with ci:
            pc("Protocol → Attack → Severity", "☀️", "Sunburst",
               chart_sunburst(df), "p4", "d1")
        with cj:
            pc("Duration vs Data Transferred", "💾", "Scatter",
               chart_scatter(df), "p5", "d2")

        pc("Country × Attack Treemap", "🗺️", "Treemap",
           chart_treemap(df), "p6", "d3")

        st.markdown('<div class="slbl">📊 Summary Statistics</div>', unsafe_allow_html=True)
        st.markdown("""<div class="pcard"><div class="chead">
          <div class="ctitle">📊&nbsp;Attack Type Deep Stats</div>
          <span class="ctag p2">Analytics</span></div></div>""", unsafe_allow_html=True)
        summ = df.groupby("attack_type").agg(
            Count       =("severity","count"),
            Critical    =("severity", lambda x: (x=="Critical").sum()),
            Avg_Duration=("duration_seconds","mean"),
            Avg_Data_MB =("bytes_mb","mean"),
            Avg_Anomaly =("anomaly_score","mean"),
            Top_Country =("source_country", lambda x: x.value_counts().idxmax()),
        ).reset_index().sort_values("Count", ascending=False)
        summ["Avg_Duration"] = summ["Avg_Duration"].round(0).astype(int)
        summ["Avg_Data_MB"]  = summ["Avg_Data_MB"].round(2)
        summ["Avg_Anomaly"]  = summ["Avg_Anomaly"].round(2)
        summ.columns = ["Attack Type","Count","Critical","Avg Duration (s)",
                         "Avg Data (MB)","Avg Anomaly","Top Origin"]
        st.dataframe(summ, use_container_width=True, hide_index=True)

    # ── FOOTER ───────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center;padding:2rem 0 0.5rem;
         border-top:1px dashed rgba(255,175,140,0.3);margin-top:2rem;">
      <div style="font-size:0.65rem;color:#c9a898;
           font-family:'JetBrains Mono',monospace;letter-spacing:0.12em;">
        🛡️ CYBERWATCH PRO · THREAT INTELLIGENCE PLATFORM · STREAMLIT + PLOTLY
      </div>
    </div>""", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
