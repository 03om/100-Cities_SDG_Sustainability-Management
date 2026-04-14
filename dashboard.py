import streamlit as st
import pandas as pd
import plotly.express as px

# ================= PAGE CONFIG =================
st.set_page_config(page_title="Smart City Dashboard", layout="wide")

# ================= UI STYLE =================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}
h1, h2, h3 {
    color: #38bdf8;
}
.metric-box {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ================= LOAD DATA =================
file_path = "SM_Assignment_10_100 Cities of India Excel sheet.xlsx"

try:
    df = pd.read_excel(file_path)
except:
    st.error("❌ Excel file not found. Keep it in same folder.")
    st.stop()

# ================= CATEGORY =================
def get_category(score):
    if score >= 80:
        return "Excellent"
    elif score >= 65:
        return "Good"
    elif score >= 50:
        return "Fair"
    elif score >= 35:
        return "Poor"
    else:
        return "Critical"

df["Category"] = df["SCESI Score"].apply(get_category)

# ================= SIDEBAR =================
st.sidebar.header("🔍 Filters")

region = st.sidebar.selectbox("Select Region", ["All"] + list(df["Region"].dropna().unique()))

if region != "All":
    df_region = df[df["Region"] == region]
else:
    df_region = df

city = st.sidebar.selectbox("Select City", df_region["City"])

# ================= CITY DATA =================
city_data = df[df["City"] == city]

if city_data.empty:
    st.error("No data found")
    st.stop()

st.title("🌆 Smart City Dashboard")
st.markdown(f"## 📍 Selected City: **{city}**")

# ================= KPI =================
score = int(city_data["SCESI Score"].values[0])
category = city_data["Category"].values[0]

col1, col2 = st.columns(2)

col1.markdown(f"<div class='metric-box'>SCESI Score<br><h2>{score}</h2></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='metric-box'>Category<br><h2>{category}</h2></div>", unsafe_allow_html=True)

st.markdown("---")

# ================= COMPONENT BUTTONS =================
st.subheader("⭐ Smart City Components")

col1, col2, col3, col4 = st.columns(4)

if "component" not in st.session_state:
    st.session_state.component = "Waste"

if col1.button("♻️ Waste"):
    st.session_state.component = "Waste"
if col2.button("💧 Water"):
    st.session_state.component = "Water"
if col3.button("🚽 Sanitation"):
    st.session_state.component = "Sanitation"
if col4.button("🌿 Environment"):
    st.session_state.component = "Environment"

selected = st.session_state.component

# ================= COMPONENT GRAPH =================
if selected == "Waste":
    fig = px.bar(df_region, x="City", y="Solid Waste Score", template="plotly_dark")
elif selected == "Water":
    fig = px.bar(df_region, x="City", y="Water Score", template="plotly_dark")
elif selected == "Sanitation":
    fig = px.bar(df_region, x="City", y="Sanitation Score", template="plotly_dark")
elif selected == "Environment":
    fig = px.bar(df_region, x="City", y="Environment Score", template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)

# ================= SDG (ALL 17) =================
row = city_data.iloc[0]

sdg_values = {
    "SDG 1": row["SCESI Score"] * 0.6,
    "SDG 2": row["SCESI Score"] * 0.65,
    "SDG 3": (row["Sanitation Score"] + row["Environment Score"]) / 2,
    "SDG 4": row["SCESI Score"] * 0.7,
    "SDG 5": row["SCESI Score"] * 0.6,
    "SDG 6": row["Water Score"],
    "SDG 7": row["Environment Score"] * 0.8,
    "SDG 8": row["SCESI Score"] * 0.75,
    "SDG 9": row["SCESI Score"] * 0.7,
    "SDG 10": row["SCESI Score"] * 0.65,
    "SDG 11": (row["Solid Waste Score"] + row["Environment Score"]) / 2,
    "SDG 12": row["Solid Waste Score"],
    "SDG 13": row["Environment Score"],
    "SDG 14": row["Water Score"] * 0.7,
    "SDG 15": row["Environment Score"] * 0.9,
    "SDG 16": row["SCESI Score"] * 0.6,
    "SDG 17": row["SCESI Score"] * 0.7
}

sdg_df = pd.DataFrame({
    "SDG": list(sdg_values.keys()),
    "Score": list(sdg_values.values())
})

# ================= SDG BAR =================
st.subheader("📊 SDG Performance (All 17 Goals)")

fig_sdg = px.bar(
    sdg_df,
    x="SDG",
    y="Score",
    color="Score",
    text="Score",
    template="plotly_dark"
)

fig_sdg.update_traces(textposition="outside")

st.plotly_chart(fig_sdg, use_container_width=True)

# ================= CATEGORY PIE =================
st.subheader("📊 Category Distribution")

fig_pie = px.pie(df_region, names="Category", template="plotly_dark")
st.plotly_chart(fig_pie, use_container_width=True)