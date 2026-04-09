import streamlit as st
import pandas as pd
import plotly.express as px
from data_generator import generate_data
from utils import forecast_energy

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="VIT Energy AI Dashboard",
    layout="wide",
    page_icon="⚡"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}
.big {
    font-size: 28px;
    font-weight: bold;
    color: #00f5d4;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
data = generate_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")

building = st.sidebar.selectbox(
    "Select Building",
    ["All", "Academic Block", "Hostel", "Labs"]
)

# ---------------- HEADER ----------------
st.title("⚡ VIT Smart Energy Intelligence Dashboard")
st.markdown("AI-Driven Renewable Energy Management System")

# ---------------- KPI ----------------
total_energy = int(data["Energy"].sum())
solar_total = int(data["Solar"].sum())
peak = int(data["Peak Demand"].max())
efficiency = round((solar_total / total_energy) * 100, 2)

c1, c2, c3, c4 = st.columns(4)

def card(col, title, value):
    col.markdown(f"""
    <div class="card">
        <div class="big">{value}</div>
        <div>{title}</div>
    </div>
    """, unsafe_allow_html=True)

card(c1, "Total Consumption", f"{total_energy} kWh")
card(c2, "Solar Contribution", f"{solar_total} kWh")
card(c3, "Peak Demand", f"{peak} kW")
card(c4, "Renewable %", f"{efficiency}%")

st.divider()

# ---------------- GRAPH ----------------
st.subheader("📊 Energy Consumption Trend")

fig = px.line(data, x="Date", y="Energy", markers=True)
st.plotly_chart(fig, use_container_width=True)

# ---------------- MIX ----------------
st.subheader("🌞 Energy Source Mix")

mix = pd.DataFrame({
    "Source": ["Solar", "Grid"],
    "Value": [solar_total, total_energy - solar_total]
})

fig2 = px.pie(mix, names="Source", values="Value", hole=0.5)
st.plotly_chart(fig2, use_container_width=True)

# ---------------- FORECAST ----------------
st.subheader("🔮 AI Energy Forecast")

predictions = forecast_energy(data)

future_dates = pd.date_range(start=data["Date"].iloc[-1], periods=10)

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted": predictions
})

fig3 = px.line(forecast_df, x="Date", y="Predicted")
st.plotly_chart(fig3, use_container_width=True)

# ---------------- SCORE ----------------
st.subheader("💚 Sustainability Score")

score = min(100, int(efficiency + (100 - peak/15)))

st.metric("Campus Sustainability Index", f"{score}/100")

# ---------------- RECOMMENDATIONS ----------------
st.subheader("🤖 Smart Recommendations")

if efficiency < 40:
    st.warning("Increase solar installation capacity")

if peak > 1200:
    st.warning("Implement peak shaving using battery storage")

if score > 75:
    st.success("Campus performing well in sustainability 🚀")

# ---------------- DOWNLOAD ----------------
st.download_button(
    "📄 Download Report",
    data=data.to_csv(index=False),
    file_name="energy_report.csv"
)