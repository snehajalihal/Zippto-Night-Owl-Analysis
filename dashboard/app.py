import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Zippto Night Owl | CFO Dashboard", layout="wide")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"

@st.cache_data
def load_data():
    city = pd.read_csv(OUT / "city_contribution_analysis.csv")
    answers = pd.read_csv(OUT / "business_question_answers.csv")
    quality = pd.read_csv(OUT / "data_quality_checks.csv")
    return city, answers, quality

city, answers, quality = load_data()
city["period"] = city["is_night"].map({True: "Night", False: "Day"})
st.title("Zippto Night Owl | CFO Decision Dashboard")
st.caption("Business performance since launch · Night = 00:00–03:59 IST · Aggregated, delivered non-test orders")

st.sidebar.header("Explore the analysis")
available_cities = sorted(city["city"].unique().tolist())
selected_cities = st.sidebar.multiselect("City", available_cities, default=available_cities)
period = st.sidebar.selectbox("Period", ["All", "Night", "Day"])

filtered = city[city["city"].isin(selected_cities)].copy()
if period != "All":
    filtered = filtered[filtered["period"] == period]

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

orders = int(filtered["orders"].sum())
gmv = float(filtered["gmv"].sum())
contribution = float(filtered["contribution"].sum())
aov = gmv / orders if orders else 0
contribution_per_order = contribution / orders if orders else 0

m1, m2, m3, m4 = st.columns(4)
m1.metric("Delivered orders", f"{orders:,}")
m2.metric("GMV", f"₹{gmv:,.0f}")
m3.metric("Average order value", f"₹{aov:,.2f}")
m4.metric("Contribution / order", f"₹{contribution_per_order:,.2f}")

st.subheader("City-level performance")
chart_left, chart_right = st.columns(2)
with chart_left:
    st.plotly_chart(
        px.bar(filtered, x="city", y="contribution_per_order",
               color="period" if period == "All" else None, barmode="group",
               title="Contribution per order by city",
               labels={"contribution_per_order": "₹ per order", "city": "City", "period": "Period"}),
        use_container_width=True
    )
with chart_right:
    st.plotly_chart(
        px.bar(filtered, x="city", y="gmv",
               color="period" if period == "All" else None, barmode="group",
               title="Gross merchandise value by city",
               labels={"gmv": "GMV (₹)", "city": "City", "period": "Period"}),
        use_container_width=True
    )

st.subheader("Night vs day: key business findings")
answer_map = dict(zip(answers["business_question"], answers["answer"]))
night_day = answers[answers["question_no"].isin([3, 4, 5, 6, 8, 9, 12])]
st.dataframe(
    night_day[["business_question", "answer", "definition_or_note"]].rename(
        columns={"business_question": "Metric / question", "answer": "Finding", "definition_or_note": "Definition"}
    ),
    hide_index=True, use_container_width=True
)

st.subheader("City contribution detail")
detail = filtered[["city", "period", "orders", "gmv", "net_gmv", "contribution", "contribution_per_order"]].copy()
st.dataframe(detail, hide_index=True, use_container_width=True)

with st.expander("Data quality and preparation"):
    st.caption("The repository includes the validated aggregate outputs below. Raw order-level source files are not all present in this GitHub repository, so this deployed dashboard uses the committed aggregate outputs and does not attempt to rebuild the missing transaction-level CSV.")
    st.dataframe(quality, hide_index=True, use_container_width=True)

st.info("Decision takeaway: night contribution per order is materially weaker than daytime contribution. Review city-level economics before expanding late-night operations.")
