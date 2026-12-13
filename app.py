import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Coimbatore Water Rejuvenation", page_icon="💧", layout="wide")

# ----------------------------------------------------------------------------
# Reference data (approximate coordinates, for map display only)
# ----------------------------------------------------------------------------
LAKES = pd.DataFrame(
    {
        "name": ["Ukkadam Periyakulam", "Valankulam", "Singanallur", "Kurichi", "Selvampathy", "Krishnampathy"],
        "lat": [10.9895, 10.9990, 10.9990, 10.9390, 10.9930, 10.9990],
        "lon": [76.9660, 76.9770, 77.0300, 76.9650, 76.9470, 76.9560],
        "area_ha": [130, 40, 288, 365, 150, 140],
    }
)

PLANTS = pd.DataFrame(
    {
        "Plant": ["Typha angustifolia (Cattail)", "Canna indica", "Phragmites karka (Reed)",
                  "Chrysopogon zizanioides (Vetiver)", "Colocasia esculenta"],
        "Main role": ["Nutrient uptake, root-zone biofilm", "N & P uptake, ornamental",
                      "Dense roots, heavy-metal uptake", "Deep roots, N/P and toxin uptake",
                      "Nutrient uptake, shade"],
    }
)


# ----------------------------------------------------------------------------
# Sidebar
# ----------------------------------------------------------------------------
st.sidebar.title("💧 Water Body")
lake_name = st.sidebar.selectbox("Select lake / tank", LAKES["name"])
lake = LAKES[LAKES["name"] == lake_name].iloc[0]
st.sidebar.metric("Approx. area", f"{lake['area_ha']} ha")
st.sidebar.caption("Areas and coordinates are approximate placeholders. Replace with surveyed data.")

st.title("Coimbatore Surface Water Rejuvenation Framework")
st.caption("Clean  →  Purify  →  Monitor")

tab_over, tab_bot, tab_bio, tab_iot = st.tabs(
    ["🏠 Overview", "🤖 1. Cleaning Bots", "🌿 2. FTW + MBBR", "📡 3. IoT Monitoring"]
)

# ----------------------------------------------------------------------------
# Overview
# ----------------------------------------------------------------------------
with tab_over:
    c1, c2, c3 = st.columns(3)
    c1.subheader("1. Automated Surface Cleaning")
    c1.write(
        "Solar-powered, remote-controlled bots with conveyor mechanisms skim and harvest "
        "floating plastics and invasive weeds, removing manual-labour risk."
    )
    c2.subheader("2. In-Situ Biological Purification")
    c2.write(
        "Floating Treatment Wetlands with native macrophytes plus MBBR carriers absorb "
        "nutrients, degrade toxins and restore dissolved oxygen, with no concrete plant."
    )
    c3.subheader("3. Smart Inflow Monitoring")
    c3.write(
        "Low-cost IoT nodes at municipal and industrial outfalls track pH, turbidity and TDS "
        "in real time and flag illegal dumping."
    )
    st.markdown("---")
    st.subheader("Target water bodies")
    st.map(LAKES, latitude="lat", longitude="lon", size="area_ha", zoom=6)
    st.dataframe(LAKES.rename(columns={"name": "Water body", "area_ha": "Area (ha)"}), hide_index=True)

# ----------------------------------------------------------------------------
# Tier 1: Cleaning bots
# ----------------------------------------------------------------------------
with tab_bot:
    st.header("Solar Cleaning Bot Fleet Planner")
    left, right = st.columns([1, 2])

    with left:
        n_bots = st.slider("Number of bots", 1, 20, 4)
        swath = st.slider("Conveyor swath width (m)", 1.0, 4.0, 2.0, 0.5)
        speed = st.slider("Cruise speed (m/s)", 0.2, 1.5, 0.5, 0.1)
        conveyor = st.slider("Conveyor capacity (kg wet / h)", 50, 500, 200, 25)
        panel_w = st.slider("Solar panel per bot (W)", 100, 600, 300, 50)
        load_w = st.slider("Avg power draw: motors + conveyor (W)", 100, 500, 250, 25)
        sun_h = st.slider("Peak sun hours per day", 3.0, 7.0, 5.5, 0.5)
        debris0 = st.number_input("Initial floating debris (kg wet / ha)", 100, 5000, int(1200), 100)
        growth = st.slider("Weed regrowth (% per day)", 0.0, 10.0, 3.0, 0.5) / 100

    # Energy and productivity model
    energy_wh = panel_w * sun_h * 0.75                       # 75% system efficiency
    runtime_h = min(energy_wh / load_w, 10.0)                # max 10 h operation / day
    area_per_bot_ha = swath * speed * 3600 * runtime_h * 0.7 / 1e4   # 70% path efficiency
    fleet_ha_day = area_per_bot_ha * n_bots
    water_ha = float(lake["area_ha"])
    days_one_pass = water_ha / fleet_ha_day
    cap_kg_day = n_bots * conveyor * runtime_h * 0.6         # 60% conveyor fill factor

    # Day-by-day simulation of debris stock (kg)
    days = 60
    stock = debris0 * water_ha
    series = []
    frac = min(1.0, fleet_ha_day / water_ha)
    for d in range(days + 1):
        series.append(stock)
        removed = min(stock * frac, cap_kg_day)
        stock = (stock - removed) * (1 + growth)
    sim = pd.DataFrame({"Day": range(days + 1), "Debris remaining (tonnes)": np.array(series) / 1000}).set_index("Day")

    with right:
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Runtime / bot / day", f"{runtime_h:.1f} h")
        m2.metric("Fleet coverage", f"{fleet_ha_day:.1f} ha/day")
        m3.metric("Days per full pass", f"{days_one_pass:.1f}")
        m4.metric("Removal capacity", f"{cap_kg_day/1000:.1f} t/day")
        st.line_chart(sim)
        end = sim.iloc[-1, 0]
        start = sim.iloc[0, 0]
        if end < 0.1 * start:
            st.success(f"Debris reduced by {100*(1-end/start):.0f}% in {days} days.")
        else:
            st.warning("Fleet cannot keep up with debris + regrowth. Add bots, panel power or conveyor capacity.")

    st.caption("Assumes 75% solar system efficiency, 70% path efficiency and 60% conveyor fill. Edit in code.")

# ----------------------------------------------------------------------------
# Tier 2: FTW + MBBR
# ----------------------------------------------------------------------------
with tab_bio:
    st.header("Floating Treatment Wetland + MBBR Simulator")
    left, right = st.columns([1, 2])

    with left:
        cover = st.slider("FTW surface coverage (%)", 5, 50, 20) / 100
        fill = st.slider("MBBR carrier fill (% of treated volume)", 10, 60, 40) / 100
        depth = st.slider("Average depth (m)", 0.5, 4.0, 1.5, 0.5)
        temp = st.slider("Water temperature (°C)", 18, 34, 27)
        st.markdown("**Initial water quality (mg/L)**")
        bod0 = st.number_input("BOD", 5.0, 100.0, 30.0)
        tn0 = st.number_input("Total nitrogen", 1.0, 50.0, 12.0)
        tp0 = st.number_input("Total phosphorus", 0.1, 10.0, 2.0)
        do0 = st.number_input("Dissolved oxygen", 0.0, 8.0, 1.5)
        horizon = st.slider("Simulation length (days)", 30, 180, 90, 10)

    # Illustrative first-order rate constants (1/day) at 20% cover and 40% fill, 20°C
    K = {"BOD": (0.05, 0.10), "TN": (0.03, 0.04), "TP": (0.02, 0.01)}
    theta = 1.06 ** (temp - 20)

    def k_total(param):
        k_ftw, k_mbbr = K[param]
        return theta * (k_ftw * cover / 0.20 + k_mbbr * fill / 0.40)

    t = np.arange(horizon + 1)
    bod = bod0 * np.exp(-k_total("BOD") * t)
    tn = tn0 * np.exp(-k_total("TN") * t)
    tp = tp0 * np.exp(-k_total("TP") * t)
    do_sat = 14.6 - 0.39 * temp + 0.0066 * temp**2          # rough DO saturation (mg/L)
    do = np.minimum(do_sat, do0 + 0.25 * (bod0 - bod))

    df = pd.DataFrame({"BOD": bod, "Total N": tn, "Total P": tp, "DO": do}, index=pd.Index(t, name="Day"))

    with right:
        def days_to(series, target, below=True):
            hit = np.where(series <= target)[0] if below else np.where(series >= target)[0]
            return f"{hit[0]} d" if len(hit) else f">{horizon} d"

        m1, m2, m3 = st.columns(3)
        m1.metric("Days to BOD ≤ 3 mg/L", days_to(bod, 3))
        m2.metric("Days to DO ≥ 5 mg/L", days_to(do, 5, below=False))
        m3.metric("TP removed at end", f"{100*(1-tp[-1]/tp0):.0f}%")
        st.subheader("Nutrients and organic load")
        st.line_chart(df[["BOD", "Total N", "Total P"]])
        st.subheader("Dissolved oxygen recovery")
        st.line_chart(df[["DO"]])

    with st.expander("Suggested native macrophytes"):
        st.dataframe(PLANTS, hide_index=True)
    st.caption("First-order decay with a 1.06 temperature factor. Rate constants are illustrative; calibrate with pilot data.")

# ----------------------------------------------------------------------------
# Tier 3: IoT monitoring
# ----------------------------------------------------------------------------
NODES = {
    "Municipal sewage outfall": dict(ph=7.2, turb=25, tds=700),
    "Industrial outfall (textile / foundry)": dict(ph=7.6, turb=18, tds=1100),
    "Storm drain inlet": dict(ph=7.4, turb=15, tds=350),
}


def make_data(node, seed, dump_start=None, dump_len=18):
    """Simulate 24 h of 5-minute readings, optionally with a dumping event."""
    rng = np.random.default_rng(seed)
    base = NODES[node]
    n = 24 * 12
    idx = pd.date_range(end=pd.Timestamp.now().floor("5min"), periods=n, freq="5min")
    hour = np.arange(n) / 12
    diurnal = np.sin(2 * np.pi * (hour - 6) / 24)
    ph = base["ph"] + 0.1 * diurnal + rng.normal(0, 0.05, n)
    turb = base["turb"] * (1 + 0.2 * diurnal) + rng.normal(0, 1.5, n)
    tds = base["tds"] * (1 + 0.05 * diurnal) + rng.normal(0, 15, n)
    if dump_start is not None:
        s, e = dump_start, min(n, dump_start + dump_len)
        ph[s:e] -= 3.0
        turb[s:e] += 120
        tds[s:e] += 1800
    return pd.DataFrame({"pH": ph, "Turbidity (NTU)": turb.clip(0), "TDS (mg/L)": tds.clip(0)}, index=idx)


def find_events(df, ph_lo, ph_hi, turb_max, tds_max, min_consec):
    viol = (df["pH"] < ph_lo) | (df["pH"] > ph_hi) | (df["Turbidity (NTU)"] > turb_max) | (df["TDS (mg/L)"] > tds_max)
    group = (viol != viol.shift()).cumsum()
    rows = []
    for _, g in df[viol].groupby(group[viol]):
        if len(g) >= min_consec:
            reasons = []
            if ((g["pH"] < ph_lo) | (g["pH"] > ph_hi)).any():
                reasons.append("pH")
            if (g["Turbidity (NTU)"] > turb_max).any():
                reasons.append("Turbidity")
            if (g["TDS (mg/L)"] > tds_max).any():
                reasons.append("TDS")
            rows.append(
                {
                    "Start": g.index[0],
                    "End": g.index[-1],
                    "Duration (min)": len(g) * 5,
                    "Parameters": ", ".join(reasons),
                    "Peak turbidity": round(g["Turbidity (NTU)"].max(), 1),
                    "Peak TDS": round(g["TDS (mg/L)"].max(), 0),
                    "Min pH": round(g["pH"].min(), 2),
                }
            )
    return pd.DataFrame(rows)


with tab_iot:
    st.header("IoT Outfall Monitoring")
    left, right = st.columns([1, 2])

    with left:
        node = st.selectbox("Sensor node", list(NODES))
        st.markdown("**Alert thresholds**")
        ph_lo, ph_hi = st.slider("Acceptable pH range", 4.0, 10.0, (6.5, 8.5), 0.1)
        turb_max = st.slider("Max turbidity (NTU)", 10, 200, 60)
        tds_max = st.slider("Max TDS (mg/L)", 500, 3000, 2100, 100)
        min_consec = st.slider("Consecutive readings to flag", 1, 6, 3)

        if "dump_seed" not in st.session_state:
            st.session_state.dump_seed = None
        c1, c2 = st.columns(2)
        if c1.button("Simulate dumping"):
            st.session_state.dump_seed = int(np.random.default_rng().integers(1, 10_000))
        if c2.button("Clear"):
            st.session_state.dump_seed = None

    seed = 100 + list(NODES).index(node)
    dump_start = None
    if st.session_state.dump_seed is not None:
        dump_start = 200 + st.session_state.dump_seed % 60   # somewhere in the last few hours
    data = make_data(node, seed, dump_start)
    events = find_events(data, ph_lo, ph_hi, turb_max, tds_max, min_consec)

    with right:
        last = data.iloc[-1]
        m1, m2, m3 = st.columns(3)
        m1.metric("pH", f"{last['pH']:.2f}")
        m2.metric("Turbidity (NTU)", f"{last['Turbidity (NTU)']:.0f}")
        m3.metric("TDS (mg/L)", f"{last['TDS (mg/L)']:.0f}")

        if events.empty:
            st.success("No illegal dumping events detected in the last 24 hours.")
        else:
            st.error(f"{len(events)} suspected dumping event(s) detected at {node}.")
            st.dataframe(events, hide_index=True)
            st.download_button("Download alerts (CSV)", events.to_csv(index=False), "alerts.csv", "text/csv")

        st.line_chart(data[["pH"]])
        st.line_chart(data[["Turbidity (NTU)"]])
        st.line_chart(data[["TDS (mg/L)"]])

    st.caption("Data is simulated. In deployment, replace make_data() with readings from MQTT / HTTP / a database.")