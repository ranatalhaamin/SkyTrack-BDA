"""SkyTrack: US flight delay analytics dashboard (Streamlit).
Design: SkyTrack design system (navy #0B2545, sky blue #2F80ED, Inter, 12px cards)."""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "aggregates"

# ---------------------------------------------------------------- design tokens
NAVY, SKY, ORANGE, RED, GREEN = "#0B2545", "#2F80ED", "#F2994A", "#EB5757", "#27AE60"
INK, MUTED, BORDER, CANVAS = "#0B1C30", "#505F76", "#E2E8F0", "#F6F8FB"
STATUS_COLORS = {"On-time": GREEN, "Delayed": ORANGE, "Cancelled": RED,
                 "Diverted": SKY, "Unknown": "#9CACC5"}
AIRLINES = {"AA": "American", "AS": "Alaska", "B6": "JetBlue", "DL": "Delta",
            "F9": "Frontier", "G4": "Allegiant", "MQ": "Envoy Air", "NK": "Spirit",
            "OH": "PSA Airlines", "OO": "SkyWest", "UA": "United", "WN": "Southwest",
            "YX": "Republic", "9E": "Endeavor Air", "HA": "Hawaiian", "QX": "Horizon",
            "C5": "CommuteAir", "G7": "GoJet", "ZW": "Air Wisconsin", "EV": "ExpressJet",
            "YV": "Mesa", "9K": "Cape Air"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

st.set_page_config(page_title="SkyTrack", page_icon="âœˆï¸", layout="wide")

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Red+Hat+Mono:wght@400;500&display=swap');
html, body, [class*="css"], .stApp, button, input, select, textarea {{
  font-family: 'Inter', sans-serif !important; }}
.stApp {{ background: {CANVAS}; color: {INK}; }}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {{ visibility: hidden; }}
header[data-testid="stHeader"] {{ background: transparent; height: 2.2rem; }}
.block-container {{ padding: 0 1.5rem 3rem 1.5rem; max-width: 1440px; }}

/* sidebar */
section[data-testid="stSidebar"] {{ background: #FFFFFF; border-right: 1px solid {BORDER};
  width: 240px !important; min-width: 240px !important; }}
section[data-testid="stSidebar"] > div {{ padding-top: 0.5rem; }}
section[data-testid="stSidebar"] div[role="radiogroup"] {{ gap: 2px; }}
section[data-testid="stSidebar"] div[role="radiogroup"] > label {{
  padding: 8px 12px; border-radius: 8px; width: 100%; cursor: pointer;
  color: {MUTED}; font-size: 13px; font-weight: 500; transition: background 150ms ease-out; }}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {{ background: {CANVAS}; }}
section[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child {{ display: none; }}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {{
  background: #ECF0FF; color: #002F65; box-shadow: inset 3px 0 0 {SKY}; }}
section[data-testid="stSidebar"] div[role="radiogroup"] p {{ font-size: 13px; font-weight: 500; margin: 0; }}

/* cards: bordered containers */
div[data-testid="stVerticalBlockBorderWrapper"] {{
  background: #FFFFFF; border: 1px solid {BORDER} !important; border-radius: 12px;
  box-shadow: 0 1px 2px rgba(11, 37, 69, 0.04); }}

/* custom html pieces */
.st-brand {{ display:flex; align-items:center; gap:10px; padding: 6px 8px 14px 8px; }}
.st-brand b {{ font-size:16px; color:{NAVY}; letter-spacing:-0.2px; }}
.st-foot {{ font-size:12px; color:{MUTED}; border-top:1px solid {BORDER}; padding-top:12px; margin-top:12px; }}
.st-top {{ background:#FFFFFF; border-bottom:1px solid {BORDER}; margin: 0 -1.5rem 1.25rem -1.5rem;
  padding: 14px 1.5rem; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }}
.st-top h1 {{ font-size:22px; font-weight:600; letter-spacing:-0.25px; margin:0; padding:0; color:{INK}; }}
.st-top p {{ margin:2px 0 0 0; font-size:13px; color:{MUTED}; }}
.st-pill {{ font-size:12px; font-weight:500; color:{NAVY}; background:#EBF1FF; border-radius:9999px; padding:5px 12px; }}
.st-card-title {{ font-size:14px; font-weight:600; color:{INK}; margin:0; }}
.st-card-sub {{ font-size:12px; color:{MUTED}; margin:2px 0 10px 0; }}
.st-kpi {{ background:#FFFFFF; border:1px solid {BORDER}; border-radius:12px; padding:16px;
  box-shadow:0 1px 2px rgba(11,37,69,0.04); height:100%; }}
.st-kpi .top {{ display:flex; justify-content:space-between; align-items:center; }}
.st-kpi .lab {{ font-size:12px; font-weight:500; color:{MUTED}; }}
.st-kpi .dot {{ width:26px; height:26px; border-radius:8px; display:flex; align-items:center; justify-content:center; }}
.st-kpi .dot i {{ width:9px; height:9px; border-radius:50%; display:block; }}
.st-kpi .val {{ font-size:28px; font-weight:700; letter-spacing:-0.5px; color:{INK};
  font-variant-numeric: tabular-nums; margin-top:10px; line-height:1.15; }}
.st-kpi .note {{ font-size:12px; color:{MUTED}; margin-top:4px; }}
.st-insight {{ display:flex; gap:10px; align-items:flex-start; font-size:13px; color:{INK}; padding:8px 0; }}
.st-insight i {{ width:8px; height:8px; border-radius:50%; background:{SKY}; margin-top:6px; flex-shrink:0; }}
.st-callout {{ border-radius:12px; padding:14px 16px; font-size:13px; line-height:1.5; }}
.st-callout.warn {{ background:#FFEDE3; color:#4D2600; border:1px solid #F8D3B3; }}
.st-callout.info {{ background:#ECF0FF; color:#002F65; border:1px solid #CFDDFB; }}
.st-badge {{ display:inline-block; font-size:12px; font-weight:600; padding:3px 10px; border-radius:9999px; }}
.st-flow {{ display:flex; flex-wrap:wrap; gap:8px; align-items:stretch; }}
.st-step {{ flex:1 1 150px; border:1px solid {BORDER}; border-radius:10px; padding:12px; background:{CANVAS}; }}
.st-step b {{ display:block; font-size:12px; color:{SKY}; margin-bottom:4px; }}
.st-step span {{ font-size:12px; color:{INK}; }}
.st-arrow {{ align-self:center; color:{MUTED}; font-size:18px; }}
.st-tag {{ display:inline-block; font-size:12px; font-weight:500; color:{NAVY}; background:#EBF1FF;
  border-radius:6px; padding:4px 10px; margin:3px 6px 3px 0; font-family:'Red Hat Mono', monospace; }}
div[data-testid="stButton"] button[kind="primary"] {{ background:{NAVY}; border:none; border-radius:8px; font-weight:600; }}
div[data-testid="stButton"] button[kind="primary"]:hover {{ background:#123562; }}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------- helpers
@st.cache_data
def load(name):
    return pd.read_csv(DATA / f"{name}.csv")


@st.cache_resource
def load_model():
    return joblib.load(ROOT / "models" / "delay_model.joblib")


def show(fig):
    try:
        st.plotly_chart(fig, width="stretch")
    except TypeError:
        st.plotly_chart(fig, width='stretch')


def table(df, **kw):
    try:
        st.dataframe(df, width="stretch", hide_index=True, **kw)
    except TypeError:
        st.dataframe(df, width='stretch', hide_index=True, **kw)


def style(fig, h=320):
    fig.update_layout(
        height=h, margin=dict(l=8, r=8, t=8, b=8), paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", font=dict(family="Inter, sans-serif", size=12, color=MUTED),
        hoverlabel=dict(bgcolor="#FFFFFF", font_size=12, bordercolor=BORDER),
        legend=dict(orientation="h", y=-0.2, x=0))
    fig.update_xaxes(showgrid=False, linecolor=BORDER, zeroline=False)
    fig.update_yaxes(gridcolor="#EEF2F7", zeroline=False)
    return fig


def top(title, subtitle):
    st.markdown(f'<div class="st-top"><div><h1>{title}</h1><p>{subtitle}</p></div>'
                f'<span class="st-pill">Jan to Sep 2026</span></div>', unsafe_allow_html=True)


def card_head(title, sub=""):
    st.markdown(f'<p class="st-card-title">{title}</p><p class="st-card-sub">{sub}</p>',
                unsafe_allow_html=True)


def kpi(col, label, value, note, color):
    col.markdown(f'<div class="st-kpi"><div class="top"><span class="lab">{label}</span>'
                 f'<span class="dot" style="background:{color}22"><i style="background:{color}"></i></span></div>'
                 f'<div class="val">{value}</div><div class="note">{note}</div></div>',
                 unsafe_allow_html=True)


def airline_label(code):
    return f"{code} {AIRLINES.get(code, '')}".strip()


# ---------------------------------------------------------------- sidebar
PAGES = {
    "Overview": ":material/dashboard: Overview",
    "Airlines": ":material/airlines: Airlines",
    "Airports": ":material/connecting_airports: Airports",
    "Routes": ":material/route: Routes",
    "Delay Causes": ":material/schedule: Delay Causes",
    "Time Patterns": ":material/calendar_clock: Time Patterns",
    "Prediction": ":material/analytics: Prediction",
    "Performance": ":material/speed: Performance",
    "Pipeline": ":material/account_tree: Pipeline",
}
with st.sidebar:
    st.markdown(
        '<div class="st-brand"><svg width="26" height="26" viewBox="0 0 28 28" fill="none">'
        f'<rect width="28" height="28" rx="7" fill="{NAVY}"/>'
        '<path d="M6 19.5H22" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" '
        'stroke-dasharray="2 2.5" opacity="0.65"/>'
        '<path d="M7.5 14.5L20.5 8.5L16.5 17L13.5 14.5L7.5 14.5Z" fill="#FFFFFF"/></svg>'
        '<b>SkyTrack</b></div>', unsafe_allow_html=True)
    page = st.radio("Navigation", list(PAGES), format_func=PAGES.get, label_visibility="collapsed")
    st.markdown('<div class="st-foot">Data: US BTS On-Time Performance, Jan to Sep 2026</div>',
                unsafe_allow_html=True)

# ---------------------------------------------------------------- pages
if page == "Overview":
    top("Overview", "National on-time performance across 5.3 million US domestic flights")
    a, b = load("kpi_all").iloc[0], load("kpi_completed").iloc[0]
    c = st.columns(5)
    kpi(c[0], "Total flights", f"{int(a.total_flights):,}", "Scheduled US domestic flights", SKY)
    kpi(c[1], "Delay rate", f"{b.delay_rate:.2f}%", "Arrived 15+ min late (completed flights)", ORANGE)
    kpi(c[2], "On-time rate", f"{b.on_time_rate:.2f}%", "Completed flights", GREEN)
    kpi(c[3], "Cancellation rate", f"{a.cancel_rate:.2f}%", "Share of all flights", RED)
    kpi(c[4], "Avg arrival delay", f"{b.avg_arrival_delay:.2f} min", "Completed flights", NAVY)
    st.write("")

    m = load("monthly_trend").copy()
    m["month_name"] = [MONTHS[int(i) - 1] for i in m["Month"]]
    peak = m.loc[m["delay_rate"].idxmax()]
    low = m.loc[m["delay_rate"].idxmin()]
    left, right = st.columns([3, 2])
    with left:
        with st.container(border=True):
            card_head("Monthly delay rate (%)", "Share of completed flights arriving 15+ minutes late")
            fig = go.Figure(go.Scatter(x=m["month_name"], y=m["delay_rate"], mode="lines+markers",
                                       name="Delay rate", showlegend=False,
                                       line=dict(color=SKY, width=3, shape="spline"),
                                       marker=dict(size=7, color=SKY), fill="tozeroy",
                                       fillcolor="rgba(47,128,237,0.08)",
                                       hovertemplate="%{x}: %{y:.1f}%<extra></extra>"))
            fig.add_trace(go.Scatter(x=[peak["month_name"]], y=[peak["delay_rate"]], mode="markers+text",
                                     marker=dict(size=12, color=ORANGE), text=[f"Peak {peak['delay_rate']:.1f}%"],
                                     textposition="top center", showlegend=False, hoverinfo="skip"))
            fig.update_yaxes(range=[0, float(m["delay_rate"].max()) * 1.25], ticksuffix="%")
            show(style(fig, 330))
    with right:
        with st.container(border=True):
            card_head("Flight status", "All scheduled flights")
            s = load("flight_status")
            fig = go.Figure(go.Pie(labels=s["FlightStatus"], values=s["flights"], hole=0.65,
                                   marker=dict(colors=[STATUS_COLORS.get(x, "#9CACC5") for x in s["FlightStatus"]]),
                                   textinfo="percent", sort=False,
                                   hovertemplate="%{label}: %{value:,}<extra></extra>"))
            fig.add_annotation(text=f"<b>{s['flights'].sum() / 1e6:.2f}M</b><br>flights", showarrow=False,
                               font=dict(size=14, color=INK))
            show(style(fig, 330))
    with st.container(border=True):
        card_head("Key findings")
        causes = load("delay_causes").sort_values("share_percent", ascending=False).iloc[0]
        al = load("airline_delays").sort_values("delay_rate", ascending=False).iloc[0]
        st.markdown(
            f'<div class="st-insight"><i></i><span>{peak["month_name"]} is the worst month, with a '
            f'{peak["delay_rate"]:.1f}% delay rate; {low["month_name"]} is the best at {low["delay_rate"]:.1f}%.</span></div>'
            f'<div class="st-insight"><i></i><span>{causes["cause"]} causes {causes["share_percent"]:.0f}% of delay minutes, '
            f'the largest single cause.</span></div>'
            f'<div class="st-insight"><i></i><span>{airline_label(al["airline"])} has the highest delay rate '
            f'({al["delay_rate"]:.1f}%).</span></div>', unsafe_allow_html=True)

elif page == "Airlines":
    top("Airlines", "Delay rates and average arrival delay by carrier (carriers with 1,000+ flights)")
    df = load("airline_delays").copy()
    df["name"] = df["airline"].map(airline_label)
    chosen = st.multiselect("Filter airlines", df["airline"].tolist(), default=df["airline"].tolist(),
                            format_func=airline_label)
    df = df[df["airline"].isin(chosen)].sort_values("delay_rate")
    if df.empty:
        st.info("Select at least one airline.")
    else:
        left, right = st.columns([3, 2])
        with left:
            with st.container(border=True):
                card_head("Delay rate by airline (%)", "Worst carrier highlighted")
                colors = [ORANGE if v == df["delay_rate"].max() else SKY for v in df["delay_rate"]]
                fig = go.Figure(go.Bar(x=df["delay_rate"], y=df["name"], orientation="h",
                                       marker=dict(color=colors), text=df["delay_rate"].map("{:.1f}%".format),
                                       textposition="outside", cliponaxis=False,
                                       hovertemplate="%{y}: %{x:.1f}%<extra></extra>"))
                fig.update_xaxes(visible=False)
                show(style(fig, max(300, 28 * len(df) + 40)))
        with right:
            with st.container(border=True):
                card_head("Average arrival delay (min)", "Mean minutes late, completed flights")
                d2 = df.sort_values("avg_arrival_delay")
                fig = go.Figure(go.Bar(x=d2["avg_arrival_delay"], y=d2["airline"], orientation="h",
                                       marker=dict(color=NAVY), hovertemplate="%{y}: %{x:.1f} min<extra></extra>"))
                show(style(fig, max(300, 28 * len(df) + 40)))
        with st.container(border=True):
            card_head("Carrier performance table", "Sorted by delay rate")
            t = df.sort_values("delay_rate", ascending=False)[["name", "flights", "delay_rate", "avg_arrival_delay"]]
            t.columns = ["Airline", "Flights", "Delay rate (%)", "Avg arrival delay (min)"]
            table(t, column_config={"Flights": st.column_config.NumberColumn(format="%d")})

elif page == "Airports":
    top("Airports", "Departure delays, taxi-out times and volume across origin airports")
    df = load("airport_stats")
    n = len(df)
    top_n = st.slider("Show top N airports by flights", min(5, n), n, min(30, n)) if n > 5 else n
    df = df.head(top_n)
    with st.container(border=True):
        card_head("Flight volume vs departure delay rate",
                  "Bubble size shows average taxi-out time; orange = above-average delay rate")
        avg = df["dep_delay_rate"].mean()
        fig = px.scatter(df, x="flights", y="dep_delay_rate", size="avg_taxi_out", hover_name="airport",
                         color=np.where(df["dep_delay_rate"] > avg, "Above average", "At or below average"),
                         color_discrete_map={"Above average": ORANGE, "At or below average": SKY}, size_max=28)
        fig.update_layout(legend_title_text="")
        fig.update_yaxes(title="Departure delay rate (%)")
        fig.update_xaxes(title="Flights")
        show(style(fig, 380))
    with st.container(border=True):
        card_head("Origin airport metrics", "Click a column header to sort")
        t = df.rename(columns={"airport": "Airport", "flights": "Departures", "dep_delay_rate": "Delay rate (%)",
                               "avg_dep_delay": "Avg dep delay (min)", "avg_taxi_out": "Avg taxi-out (min)"})
        table(t)

elif page == "Routes":
    top("Routes", "The most delayed routes with at least 500 flights")
    df = load("route_delays")
    text = st.text_input("Search routes", placeholder="Search by airport code, for example JFK or LAX-SFO").upper().strip()
    if text:
        df = df[df["Route"].str.contains(text, regex=False)]
    if df.empty:
        st.info("No routes match that search.")
    else:
        with st.container(border=True):
            card_head("20 most delayed routes (%)", "Share of flights arriving 15+ minutes late")
            d = df.head(20).iloc[::-1]
            fig = go.Figure(go.Bar(x=d["delay_rate"], y=d["Route"], orientation="h",
                                   marker=dict(color=[ORANGE if i >= len(d) - 3 else SKY for i in range(len(d))]),
                                   hovertemplate="%{y}: %{x:.1f}%<extra></extra>"))
            show(style(fig, max(320, 24 * len(d) + 40)))
        with st.container(border=True):
            card_head("Route detail table")
            t = df.rename(columns={"flights": "Flights", "delay_rate": "Delay rate (%)"})
            table(t)

elif page == "Delay Causes":
    top("Delay Causes", "Reasons for delays and cancellations by BTS cause category")
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            card_head("Share of delay minutes by cause", "Late flights only (15+ minutes)")
            d = load("delay_causes").sort_values("share_percent")
            fig = go.Figure(go.Bar(x=d["share_percent"], y=d["cause"], orientation="h",
                                   marker=dict(color=[ORANGE if v == d["share_percent"].max() else NAVY
                                                      for v in d["share_percent"]]),
                                   text=d["share_percent"].map("{:.1f}%".format), textposition="outside",
                                   cliponaxis=False))
            fig.update_xaxes(visible=False)
            show(style(fig, 300))
    with right:
        with st.container(border=True):
            card_head("Cancellation reasons", "Number of cancelled flights by reported reason")
            c = load("cancellation_reasons").copy()
            c["reason"] = c["code"].map({"A": "Carrier", "B": "Weather", "C": "NAS", "D": "Security"}).fillna(c["code"])
            c = c.sort_values("flights")
            fig = go.Figure(go.Bar(x=c["flights"], y=c["reason"], orientation="h",
                                   marker=dict(color=[RED if v == c["flights"].max() else "#F4A6A6" for v in c["flights"]]),
                                   text=c["flights"].map("{:,}".format), textposition="outside", cliponaxis=False))
            fig.update_xaxes(visible=False)
            show(style(fig, 300))
    w_share = load("delay_causes").set_index("cause")["share_percent"].get("Weather", float("nan"))
    st.markdown(f'<div class="st-callout warn"><b>Weather causes few delay minutes but the most cancellations.</b> '
                f'Weather accounts for {w_share:.1f}% of delay minutes, yet it is the top reported reason for '
                f'cancellations. NAS means National Aviation System (air traffic control, airport operations).</div>',
                unsafe_allow_html=True)

elif page == "Time Patterns":
    top("Time Patterns", "How delay rates change by weekday, hour of day and delay length")
    with st.container(border=True):
        card_head("Delay rate by weekday and scheduled departure hour", "Darker red means a higher share of late arrivals")
        h = load("weekday_hour").pivot(index="DayOfWeek", columns="DepartureHour", values="delay_rate")
        h.index = [DAYS[int(i) - 1] for i in h.index]
        fig = go.Figure(go.Heatmap(z=h.values, x=h.columns, y=h.index,
                                   colorscale=[[0, "#FFF7D6"], [0.5, "#F2994A"], [1, "#9B1C1C"]],
                                   colorbar=dict(title="%", thickness=12),
                                   hovertemplate="%{y} %{x}:00 → %{z:.1f}%<extra></extra>"))
        fig.update_yaxes(autorange="reversed", showgrid=False)
        fig.update_xaxes(title="Scheduled departure hour", dtick=1)
        show(style(fig, 340))
    with st.container(border=True):
        card_head("Arrival delay distribution (minutes)", "Most flights land early or on time; the tail is long")
        d = load("delay_histogram")
        fig = go.Figure(go.Bar(x=d["bin_start"] + 5, y=d["flights"],
                               marker=dict(color=[SKY if v < 15 else ORANGE for v in d["bin_start"]]),
                               hovertemplate="%{x} min: %{y:,}<extra></extra>"))
        fig.update_xaxes(title="Arrival delay (min); orange = 15+ minutes late")
        fig.update_yaxes(title="Flights")
        show(style(fig, 320))

elif page == "Prediction":
    top("Prediction", "Delay risk estimated by a Random Forest using only information known before departure")
    bundle = load_model()
    model, feats, base = bundle["model"], bundle["features"], bundle["global_rate"]
    air = load("rates_airline").set_index("Reporting_Airline")["airline_rate"]
    org = load("rates_origin").set_index("Origin")["origin_rate"]
    dst = load("rates_dest").set_index("Dest")["dest_rate"]
    hr = load("rates_hour").set_index("DepartureHour")["hour_rate"]

    left, right = st.columns([2, 3])
    with left:
        with st.container(border=True):
            card_head("Flight parameters", "Enter the scheduled flight details")
            airlines_sorted = sorted(air.index)
            airline = st.selectbox("Airline", airlines_sorted, format_func=airline_label,
                                   index=airlines_sorted.index("UA") if "UA" in airlines_sorted else 0)
            o1, o2 = st.columns(2)
            origins_sorted, dests_sorted = sorted(org.index), sorted(dst.index)
            origin = o1.selectbox("Origin", origins_sorted,
                                  index=origins_sorted.index("JFK") if "JFK" in origins_sorted else 0)
            dest = o2.selectbox("Destination", dests_sorted,
                                index=dests_sorted.index("LAX") if "LAX" in dests_sorted else 0)
            d1, d2 = st.columns(2)
            day = d1.selectbox("Day of week", DAYS)
            hour = d2.number_input("Departure hour (0-23)", 0, 23, 18)
            e1, e2 = st.columns(2)
            distance = e1.number_input("Distance (miles)", 30, 5000, 2475)
            duration = e2.number_input("Duration (min)", 20, 700, 360)
            try:
                go_btn = st.button("Predict delay risk", type="primary", width="stretch")
            except TypeError:
                go_btn = st.button("Predict delay risk", type="primary", width='stretch')
    with right:
        with st.container(border=True):
            card_head("Estimated delay risk", "Chance of arriving 15 or more minutes late")
            if go_btn:
                dow = DAYS.index(day) + 1
                row = pd.DataFrame([{"DepartureHour": hour, "DayOfWeek": dow, "IsWeekend": int(dow >= 6),
                                     "Distance": distance, "CRSElapsedTime": duration,
                                     "airline_rate": air.get(airline, base), "origin_rate": org.get(origin, base),
                                     "dest_rate": dst.get(dest, base), "hour_rate": hr.get(hour, base)}])[feats]
                p = float(model.predict_proba(row)[0][1])
                level, color, bg = (("Low", GREEN, "#E6F7ED") if p < base else
                                    ("Medium", ORANGE, "#FFEDE3") if p < base + 0.10 else ("High", RED, "#FFEDEB"))
                g1, g2 = st.columns([3, 2])
                with g1:
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number", value=p * 100, number=dict(suffix="%", valueformat=".1f"),
                        gauge=dict(axis=dict(range=[0, 100]), bar=dict(color=color, thickness=0.35),
                                   bgcolor="#EEF2F7", borderwidth=0)))
                    show(style(fig, 250))
                with g2:
                    st.markdown(f'<span class="st-badge" style="background:{bg};color:{color}">{level} risk</span>',
                                unsafe_allow_html=True)
                    st.markdown(f"**{(p - base) * 100:+.1f} points** vs the average flight ({base * 100:.1f}%)")
                    st.caption(f"{airline_label(airline)} · {origin} to {dest} · {day} {hour:02d}:00")
            else:
                st.markdown('<div class="st-callout info">Set the flight details on the left and press '
                            '<b>Predict delay risk</b>.</div>', unsafe_allow_html=True)
            names = {"DepartureHour": "Departure hour", "DayOfWeek": "Day of week", "IsWeekend": "Weekend",
                     "Distance": "Distance", "CRSElapsedTime": "Scheduled duration", "airline_rate": "Airline history",
                     "origin_rate": "Origin history", "dest_rate": "Destination history", "hour_rate": "Hour-of-day history"}
            imp = pd.DataFrame({"factor": [names.get(f, f) for f in feats],
                                "importance": model.feature_importances_}).sort_values("importance")
            st.markdown('<p class="st-card-title" style="margin-top:10px">What the model relies on</p>'
                        '<p class="st-card-sub">Global feature importance of the Random Forest</p>', unsafe_allow_html=True)
            fig = go.Figure(go.Bar(x=imp["importance"], y=imp["factor"], orientation="h", marker=dict(color=NAVY)))
            show(style(fig, 280))
    st.markdown('<div class="st-callout info">Risk estimate based on historical patterns known before departure. '
                'Weather and aircraft problems on the day are not included, so this is a risk estimate, '
                'not a guarantee.</div>', unsafe_allow_html=True)

elif page == "Performance":
    top("Performance", "Pandas vs Apache Spark execution time, and model evaluation")
    b = load("benchmark_results")
    left, right = st.columns([3, 2])
    with left:
        with st.container(border=True):
            card_head("Execution time vs record count (log-log)", "Median of 3 runs, same machine, same workload")
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=b["records"], y=b["pandas_sec"], name="Pandas", mode="lines+markers",
                                     line=dict(color=SKY, width=3)))
            fig.add_trace(go.Scatter(x=b["records"], y=b["spark_sec"], name="Spark (local mode)", mode="lines+markers",
                                     line=dict(color=ORANGE, width=3)))
            fig.update_xaxes(type="log", title="Records")
            fig.update_yaxes(type="log", title="Seconds")
            show(style(fig, 340))
    with right:
        with st.container(border=True):
            card_head("Benchmark results")
            t = b[["records", "pandas_sec", "spark_sec", "speedup", "results_match"]].copy()
            t.columns = ["Records", "Pandas (s)", "Spark (s)", "Speedup", "Results match"]
            t["Records"] = t["Records"].map(lambda v: f"{int(v):,}")
            table(t)
    with st.container(border=True):
        card_head("Model comparison (test months Aug to Sep)", "Spark MLlib, time-based split; best model highlighted")
        mr = load("model_results")
        mr = mr[mr["split"] == "test"].drop(columns=["split"]).copy()
        NAMES = {"model": "Model", "accuracy": "Accuracy", "precision": "Precision", "recall": "Recall", "f1": "F1",
                 "roc_auc": "ROC-AUC", "pr_auc": "PR-AUC", "train_seconds": "Train time (s)"}
        mr.columns = [NAMES.get(c, c) for c in mr.columns]
        best = mr["ROC-AUC"].idxmax() if "ROC-AUC" in mr else None
        fmt = {c: "{:.3f}" for c in mr.columns if c not in ("Model", "Train time (s)")}
        fmt["Train time (s)"] = "{:.1f}"
        sty = mr.style.format(fmt) \
                      .apply(lambda r: ["background-color:#E6F7ED" if r.name == best else "" for _ in r], axis=1)
        try:
            st.dataframe(sty, width="stretch", hide_index=True)
        except TypeError:
            st.dataframe(sty, width='stretch', hide_index=True)
        dm = load("dashboard_model_metrics")
        st.caption("Dashboard model (scikit-learn): " + "; ".join(f"{r.metric} {r.value:.3f}" for r in dm.itertuples()))
    st.markdown('<div class="st-callout info"><b>Execution environment note.</b> Spark ran in local mode on a '
                'small multi-core machine. At this data size Pandas was faster because of Spark\'s start-up and '
                'scheduling overhead. Spark pays off when data no longer fits in one machine\'s memory or when work '
                'is spread across several machines.</div>', unsafe_allow_html=True)

elif page == "Pipeline":
    top("Pipeline", "How the data moves from the BTS download to this dashboard")
    q = load("data_quality_report").set_index("item")["value"]
    raw_rows = int(q.get("Raw rows", 0))
    with st.container(border=True):
        card_head("Architecture", "Big Data workflow, left to right")
        steps = [("1. Acquire", "BTS On-Time files, 9 monthly CSVs, stored unchanged in Google Drive"),
                 ("2. Stage", "PySpark keeps 40 of 110 columns, fixes types, writes Parquet"),
                 ("3. Clean", "Duplicates, invalid rows, missing values, IQR outlier flags"),
                 ("4. Engineer", "8 new features: hour, weekend, season, route, status and more"),
                 ("5. Process", "Spark SQL aggregates saved as small CSV tables"),
                 ("6. Analyse", "Pandas and NumPy statistics on a 1% sample, 11 charts"),
                 ("7. Model", "Logistic Regression and Random Forest, time-based split"),
                 ("8. Serve", "Streamlit dashboard reads the saved aggregates and model")]
        html = '<div class="st-flow">'
        for i, (t, d) in enumerate(steps):
            html += f'<div class="st-step"><b>{t}</b><span>{d}</span></div>'
            if i < len(steps) - 1:
                html += '<div class="st-arrow">›</div>'
        st.markdown(html + '</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            card_head("Data quality summary", "Results of the cleaning step")
            t = pd.DataFrame({"Check": list(q.index), "Result": [f"{int(v):,}" for v in q.values]})
            table(t)
            mv = load("missing_values_before").head(6)
            st.caption("Largest missing-value columns before cleaning (structural: causes are only reported for "
                       "late flights; cancellation codes only for cancelled flights).")
            mv.columns = ["Column", "Missing", "Missing %"]
            table(mv)
    with right:
        with st.container(border=True):
            card_head("Tech stack")
            tags = ["Python", "PySpark 4.0", "Spark SQL", "Spark MLlib", "Pandas", "NumPy", "scikit-learn",
                    "Matplotlib", "Plotly", "Streamlit", "Parquet", "Google Colab", "Google Drive", "GitHub"]
            st.markdown("".join(f'<span class="st-tag">{t}</span>' for t in tags), unsafe_allow_html=True)
        with st.container(border=True):
            card_head("Method and limitations")
            st.markdown(
                f"- **Scale:** {raw_rows:,} flights from 9 monthly files (Jan to Sep 2026).\n"
                "- **Split:** train on Jan to Jun, validate on Jul, test on Aug to Sep (no shuffling across time).\n"
                "- **Leakage control:** the model sees only information known before departure.\n"
                "- **Spark mode:** local multi-core, not a multi-machine cluster.\n"
                "- **Ethics and privacy:** public, flight-level data with no passenger information. "
                "The model is for analysis, not for real travel decisions.")
        with st.container(border=True):
            card_head("Reproduce")
            st.markdown("1. Open the Colab notebook in `notebooks/` and run the cells in order.\n"
                        "2. Copy the generated CSVs into `data/aggregates/` and the model into `models/`.\n"
                        "3. Run `streamlit run dashboard/app.py` from the repository root.")

