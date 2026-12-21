"""Presentation for the Night Owl dashboard. All amounts are in INR."""

import base64
import random
import re
from functools import lru_cache
from html import escape

import plotly.graph_objects as go
import streamlit as st

STYLE = """
<style>
.stMainBlockContainer {max-width:1550px;padding:4.15rem clamp(1.4rem,4vw,4rem) 4rem}
[data-testid=stSidebarUserContent]{padding:0 1.3rem 2rem!important}
[data-testid=stSidebar] [data-testid=stRadio]{width:100%}
[data-testid=stSidebar] [data-testid=stVerticalBlock]{gap:.78rem}
[data-testid=stSidebar] [role=radiogroup]{gap:2px;width:100%!important}
[data-testid=stSidebar] [role=radiogroup] label{display:flex!important;flex-direction:row!important;align-items:center;gap:7px;min-width:100%;padding:8px 11px;border-radius:8px;margin:0;color:#c2cee0;transition:background .15s}
[data-testid=stSidebar] [role=radiogroup] label:hover{background:#1b2d46}
[data-testid=stSidebar] [role=radiogroup] label:has(input:checked){color:#93efd8;background:#213d4d;box-shadow:inset 3px 0 #81dfc7}
[data-testid=stSidebar] [role=radiogroup] label:focus-within{outline:1px solid #7ccbbd}
[data-testid=stSidebar] [role=radiogroup] label>div>div:first-child{display:none}
[data-testid=stSidebar] [role=radiogroup] label:before{content:counter(section,decimal-leading-zero);font:11px ui-monospace,monospace;opacity:.7;min-width:24px;counter-increment:section}
[data-testid=stSidebar] [role=radiogroup]{counter-reset:section}
[data-testid=stSidebar] [role=radiogroup] label p{font-weight:500;font-size:14px}
[data-testid=stSidebar] [data-testid=stWidgetLabel] p{font-size:13px;color:#d3dbea}
.owl-brand img{width:44px;height:44px}.owl-date img{width:17px;height:17px}.owl-brand{display:flex;align-items:center;gap:12px;font:600 23px/1.15 system-ui;letter-spacing:-1px;color:white;padding-bottom:16px}
.owl-brand small,.owl-cap{display:block;font:650 10px/1.4 system-ui;text-transform:uppercase;letter-spacing:1.8px;color:#9aaec6}
.owl-brand small{font-size:9px;color:#8adcc9;margin-top:4px}
.owl-filters{border-top:1px solid #31405a;padding-top:19px;margin-top:8px}
.owl-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:0 0 5px}
.owl-head h1{font:normal clamp(32px,3.4vw,52px)/1.14 Georgia,serif!important;letter-spacing:-.045em!important;color:#14253c;padding:0!important;margin:0!important}
.owl-head .owl-cap{color:#267368;margin-bottom:7px}
.owl-date{font:500 13px system-ui;color:#516379;display:flex;align-items:center;gap:9px}
.owl-banner{isolation:isolate;position:relative;overflow:hidden;background:linear-gradient(110deg,#112038 25%,#203c56 75%,#32616e);border-radius:18px;color:white;padding:25px 30px;min-height:154px}
.owl-banner img{position:absolute;bottom:0;right:0;height:100%;width:56%;object-fit:contain;object-position:right bottom;z-index:-1}
.owl-banner .owl-cap{color:#9de5d4;display:flex;align-items:center;gap:9px}
.owl-banner strong{display:block;font:500 clamp(34px,3.2vw,49px)/1.2 Georgia,serif;letter-spacing:-.035em;margin:7px 0 6px;color:white}
.owl-banner strong span{font:400 17px system-ui;letter-spacing:0;color:#f1f2f5}
.owl-banner .detail{font:400 14px/1.5 system-ui;color:#d2ddea}
.owl-banner b{color:#fff;font-weight:600}
.st-key-summary [data-testid=stColumn]{background:white;border:1px solid #e2e7ed;border-radius:14px;padding:16px 18px;box-shadow:0 3px 8px #162d4504}
.st-key-summary [data-testid=stVerticalBlock]{gap:5px}
.st-key-summary [data-testid=stMetricLabel] p{font:500 13px system-ui;color:#56697d}
.st-key-summary [data-testid=stMetricValue]{font:600 clamp(20px,1.95vw,32px)/1.4 system-ui;letter-spacing:-.045em;color:#12243d}
.owl-sub{font:400 12px/1.5 system-ui;color:#627489}
.owl-sub b{color:#0b756a;font-weight:600}
[data-testid=stPlotlyChart]{background:white;border:1px solid #e2e7ed;border-radius:15px;overflow:hidden}
[data-testid=stPlotlyChart] .modebar{top:4px!important}
[data-testid=stDataFrame] {border-radius:12px;overflow:hidden}
[data-testid=stExpander]{background:white;border-radius:12px}
.stMain h3{font-size:19px;letter-spacing:-.03em}
.stMain [data-testid=stCaptionContainer] p{color:#596c80}
@media(max-width:1050px){
.st-key-summary [data-testid=stColumn]{padding:12px}
.owl-banner img{max-width:48%}
}
@media(max-width:760px){
.stMainBlockContainer{padding:3.8rem 1rem 3rem}
.st-key-summary [data-testid=stHorizontalBlock]{flex-wrap:wrap;gap:10px}
.st-key-summary [data-testid=stColumn]{min-width:calc(50% - 6px)!important;flex:1 1 calc(50% - 6px)!important}
.st-key-summary [data-testid=stMetricValue]{font-size:clamp(16px,4.5vw,22px)}
.owl-banner{padding:20px 18px 62px}
.owl-banner img{width:100%;max-width:100%;height:83px;opacity:.8;right:-23px}
.owl-banner strong span{font-size:14px}
.owl-banner .detail{font-size:13px;max-width:80%}
.owl-head h1{font-size:35px!important}
.owl-sub{font-size:11px}
.owl-date{font-size:12px}
}

[data-testid=stSidebar] .stElementContainer:has(.stRadio){width:100%!important}
[data-testid=stSidebar] .stRadio{max-width:none!important}
.stMainBlockContainer{container-type:inline-size}
@container(max-width:770px){
.stMain [data-testid=stHorizontalBlock]{flex-wrap:wrap;gap:12px}
.stMain [data-testid=stColumn]{flex:1 1 100%!important;min-width:100%!important}
.stMain .st-key-summary [data-testid=stColumn]{flex:1 1 calc(50% - 6px)!important;min-width:calc(50% - 6px)!important}
.owl-banner{padding:20px 18px 64px}
.owl-banner img{width:100%;height:87px;max-width:100%;opacity:.8}
.owl-head{align-items:start;flex-direction:column}
}
@container(max-width:330px){
.stMain .st-key-summary [data-testid=stColumn]{flex-basis:100%!important;min-width:100%!important}
}
</style>
"""


def artwork(html):
    def embed(match):
        svg = match.group().replace(
            "<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1
        )
        encoded = base64.b64encode(svg.encode()).decode()
        return f'<img alt="" src="data:image/svg+xml;base64,{encoded}">'

    st.html(re.sub(r"<svg .*?</svg>", embed, html, flags=re.DOTALL))


def brand():
    artwork("""<div class="owl-brand">
    <svg width="44" height="44" viewBox="0 0 48 48" aria-hidden="true">
    <rect width="48" height="48" rx="14" fill="#91e2ca"/>
    <path d="M8 10 L23 16 L40 10 V23 Q40 34 24 40 Q8 34 8 23Z" fill="#11223a"/>
    <g fill="#91e2ca"><circle cx="17" cy="22" r="6"/><circle cx="31" cy="22" r="6"/></g>
    <g fill="#11223a"><circle cx="18" cy="22" r="3"/><circle cx="30" cy="22" r="3"/></g>
    <path d="M21 29H27L24 33Z" fill="#ffce86"/></svg>
    <div>Zippto<small>Night Owl</small></div></div>
    <div class="owl-cap">Workspace</div>""")


def heading(page, dates):
    section = {
        "Experiment": "Growth",
        "Customer behavior": "Growth",
        "Data quality": "Reliability",
        "Ask the data": "Explore",
        "Demand outlook": "Planning",
        "Unit economics": "Finance",
    }.get(page, "Operations")
    period = f"{dates[0]:%d %b} – {dates[1]:%d %b %Y}"
    artwork(f"""<div class="owl-head"><div><div class="owl-cap">Night Owl &nbsp; / &nbsp; {section}</div>
    <h1>{escape(page)}</h1></div><div class="owl-date">
    <svg width="17" height="17" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5">
    <rect x="2" y="4" width="16" height="14" rx="3"/><path d="M6 2v5m8-5v5M2 9h16"/></svg>
    {period} &nbsp;·&nbsp; IST</div></div>""")


@lru_cache(maxsize=1)
def skyline():
    rng = random.Random(73)
    art = [
        '<svg viewBox="0 0 520 164" preserveAspectRatio="xMaxYMax meet" aria-hidden="true">'
    ]
    for _ in range(41):
        art.append(
            f'<circle cx="{rng.randrange(28, 518)}" cy="{rng.randrange(5, 106)}" r="{rng.choice([0.6, 1, 1.3])}" fill="#daf5ee" opacity=".65"/>'
        )
    art.append("""<circle cx="392" cy="51" r="90" fill="#ffdf9e" opacity=".035"/>
    <circle cx="392" cy="51" r="64" fill="#ffdf9e" opacity=".07"/>
    <circle cx="392" cy="51" r="39" fill="#ffe3ac"/>
    <path d="M196 32l1.7 6 6 1.7-6 1.7-1.7 6-1.7-6-6-1.7 6-1.7zM478 17l1 4 4 1-4 1-1 4-1-4-4-1 4-1z" fill="#fff5de"/>""")
    for layer, fill in enumerate(["#426577", "#233e56", "#142c43", "#0c2035"]):
        x = 60 - layer * 18
        while x < 520:
            width = rng.randint(14, 36)
            h = int(
                rng.randint(26, 101)
                * (0.32 + min(x / 260, 1) * 0.68)
                * (1 - 0.15 * layer)
            )
            y = 164 - h
            art.append(f'<path d="M{x} 164V{y}h{width}V164" fill="{fill}"/>')
            if rng.random() < 0.35:
                art.append(
                    f'<path d="M{x + 4} {y}v-5h8v5" fill="{fill}"/><path d="M{x + 7} {y}v-14" stroke="{fill}"/>'
                )
            for i in range(x + 4, x + width - 2, 6):
                for j in range(y + 5, 161, 8):
                    if rng.random() < 0.23:
                        art.append(
                            f'<rect x="{i}" y="{j}" width="2.6" height="3.6" fill="{rng.choice(["#94dacf", "#ffdc93"])}" opacity=".76"/>'
                        )
            x += width - 1
    return "".join(art) + "</svg>"


def amount(n, places=0):
    return ("−" if n < 0 else "") + f"₹{abs(n):,.{places}f}"


def spotlight(summary):
    band = "Night" if "Night" in summary.index else "Day"
    row = summary.loc[band]
    period = "00:00 – 04:00" if band == "Night" else "04:00 – 00:00"
    artwork(f"""<div class="owl-banner">{skyline() if band == "Night" else ""}
    <div class="owl-cap">{band} service &nbsp; / &nbsp; {period} IST</div>
    <strong>{amount(row.per_order, 2)} <span>contribution per order</span></strong>
    <div class="detail"><b>{row.n:,.0f}</b> deliveries &nbsp; · &nbsp; <b>{amount(row.cm)}</b> total contribution</div></div>""")


def summary_cards(b, night_count):
    rows = [
        ("Deliveries", f"{b.n:,.0f}", f"{night_count / b.n:.2%}", "at night"),
        (
            "Net GMV",
            amount(b.gmv - b.refunded),
            f"{b.refunded / b.gmv:.2%}",
            "refunded",
        ),
        (
            "Avg. order value",
            amount(b.gmv / b.n, 2),
            f"{b.timely / b.n:.2%}",
            "on time",
        ),
        ("Contribution", amount(b.cm), amount(b.cm / b.n, 2), "per order"),
    ]
    definitions = {
        "Deliveries": "Distinct delivered orders after cleaning. Night share uses orders placed from midnight to before 04:00 IST.",
        "Net GMV": "Gross basket value less linked refunds. Refund percentage divides refunded value by gross GMV.",
        "Avg. order value": "Gross GMV per delivery before discounts and refunds. On time means delivered within promised minutes.",
        "Contribution": "22% of discounted GMV plus fees, less rider, packaging and allocated store costs. Per order divides by delivered volume.",
    }
    with st.container(key="summary"):
        for col, (label, value, aux, note) in zip(st.columns(4), rows):
            with col:
                st.metric(label, value, help=definitions[label])
                artwork(f'<div class="owl-sub"><b>{aux}</b> {note}</div>')


def plot(fig, **kwargs):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", size=12, color="#50647a"),
        title_font=dict(size=15, color="#142539"),
        title_x=0.045,
        hoverlabel=dict(bgcolor="#142539", font_color="white"),
        colorway=["#137b71", "#6274ae", "#d39055", "#b46066"],
    )
    fig.update_yaxes(gridcolor="#edf0f4", zerolinecolor="#cfd7df")
    fig.update_xaxes(showgrid=False, automargin=True)
    st.plotly_chart(
        fig,
        theme=None,
        width="stretch",
        config={"displayModeBar": "hover", "displaylogo": False},
        **kwargs,
    )


def overview_charts(roll):
    city = roll(["city", "band"])
    band = "Night" if "Night" in city.band.values else "Day"
    city = city[city.band == band].sort_values("per_order")
    t = roll(["wk", "band"])
    t = t[t.band == band].sort_values("wk")
    left, right = st.columns(2)
    with left:
        fig = go.Figure(
            go.Bar(
                x=["W" + str(i) for i in t.wk],
                y=t.n,
                marker_color="#227f79",
                marker_cornerradius=5,
                text=t.n,
                texttemplate="%{text:,.0f}",
                textposition="outside",
                cliponaxis=False,
                hovertemplate="Week %{x}<br>%{y:,.0f} deliveries<extra></extra>",
            )
        )
        fig.update_layout(
            title=f"<b>{band} deliveries</b><br><sup>Orders by launch week</sup>",
            height=305,
            margin=dict(t=85, b=35, l=24, r=24),
            bargap=0.35,
            uniformtext=dict(minsize=10, mode="hide"),
        )
        fig.update_yaxes(range=[0, max(t.n) * 1.16], showticklabels=False, nticks=4)
        plot(fig)
    with right:
        fig = go.Figure(
            go.Bar(
                x=city.per_order,
                y=city.city,
                orientation="h",
                marker_color=[
                    "#bb6552" if v < 0 else "#227f79" for v in city.per_order
                ],
                marker_cornerradius=4,
                text=[amount(v, 2) for v in city.per_order],
                textposition="outside",
                cliponaxis=False,
                hovertemplate="%{y}<br>%{text} per order<extra></extra>",
            )
        )
        fig.update_layout(
            title=f"<b>{band} contribution</b><br><sup>Per delivery by city · INR</sup>",
            height=305,
            margin=dict(t=81, b=25, l=18, r=24),
            bargap=0.5,
        )
        bound = max(city.per_order.abs().max(), 0.01) * 0.47
        fig.update_xaxes(
            range=[
                min(city.per_order.min() - bound, 0),
                max(city.per_order.max() + bound, 0),
            ],
            showticklabels=False,
            zerolinecolor="#d8e0e8",
        )
        fig.update_yaxes(showgrid=False, ticksuffix="  ", automargin=True)
        plot(fig)
