from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Colombia Services Trade", layout="wide")

CSV_PATH = Path(__file__).resolve().parent.parent / "WTO_Cleaned_Data.csv"
FLOW_CODES = {"Exports": "BAT_BV_X", "Imports": "BAT_BV_M"}
MAJOR_SECTORS = ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SI", "SJ", "SK", "SL"]


@st.cache_data(show_spinner="Loading the cleaned WTO data...")
def load_data(path: Path) -> pd.DataFrame:
    """Load only the columns needed for this dashboard."""
    columns = [
        "Indicator Code",
        "Frequency",
        "Year",
        "Partner Economy",
        "Product/Sector Code",
        "Product/Sector",
        "Value",
    ]
    return pd.read_csv(path, usecols=columns)


def billions(amount: float) -> float:
    """Convert the source's USD millions into USD billions."""
    return amount / 1000


def money_label(amount: float) -> str:
    return f"${amount:,.2f}B"


if not CSV_PATH.exists():
    st.error("I could not find WTO_Cleaned_Data.csv in the project folder.")
    st.stop()

data = load_data(CSV_PATH)
data["Year"] = pd.to_numeric(data["Year"], errors="coerce")
data["Value"] = pd.to_numeric(data["Value"], errors="coerce")
data = data.dropna(subset=["Year", "Value"])
data["Year"] = data["Year"].astype(int)

# Keep the comparable annual balanced services series used in Task 2.
annual_data = data[
    data["Indicator Code"].isin(FLOW_CODES.values())
    & data["Frequency"].eq("Annual")
    & data["Year"].between(2019, 2025)
].copy()

world_totals = annual_data[
    annual_data["Partner Economy"].eq("World")
    & annual_data["Product/Sector Code"].eq("S")
].copy()
world_totals["USD billions"] = world_totals["Value"].map(billions)

st.title("Colombia Services Trade Dashboard")
st.caption(
    "Explore annual WTO balanced services trade from 2019 to 2025. "
    "Values are shown in billions of US dollars."
)

with st.sidebar:
    st.header("Dashboard filters")
    year_range = st.slider(
        "Year range",
        min_value=2019,
        max_value=2025,
        value=(2019, 2025),
        step=1,
    )
    flow_label = st.selectbox("Trade flow for breakdowns", ["Exports", "Imports"])
    flow_code = FLOW_CODES[flow_label]

filtered_totals = world_totals[world_totals["Year"].between(*year_range)]
annual = (
    filtered_totals.pivot(index="Year", columns="Indicator Code", values="USD billions")
    .rename(columns={"BAT_BV_X": "Exports", "BAT_BV_M": "Imports"})
    .sort_index()
)
annual["Trade balance"] = annual["Exports"] - annual["Imports"]

if annual.empty:
    st.warning("There are no annual trade totals for this year range.")
    st.stop()

first_year = int(annual.index.min())
latest_year = int(annual.index.max())
latest = annual.loc[latest_year]
period_export_change = None
if first_year < latest_year:
    first_exports = annual.loc[first_year, "Exports"]
    period_export_change = (latest["Exports"] / first_exports - 1) * 100

st.subheader(f"Key figures · {latest_year}")
kpi_columns = st.columns(4)
kpi_columns[0].metric("Services exports", money_label(latest["Exports"]))
kpi_columns[1].metric("Services imports", money_label(latest["Imports"]))
kpi_columns[2].metric("Trade balance", money_label(latest["Trade balance"]))
kpi_columns[3].metric(
    f"Export change · {first_year}–{latest_year}",
    f"{period_export_change:+.1f}%" if period_export_change is not None else "—",
    help="Percent change from the first year to the last year in the selected range.",
)

st.subheader("Annual services trade")
trade_chart_data = annual.reset_index()[["Year", "Exports", "Imports"]].copy()
trade_chart_data["Year"] = trade_chart_data["Year"].astype(str)
st.echarts_chart(
    {
        "legend": {"top": 4},
        "tooltip": {"trigger": "axis"},
        "dataset": {"source": trade_chart_data},
        "xAxis": {"type": "category", "name": "Year"},
        "yAxis": {"type": "value", "name": "USD billions"},
        "series": [
            {"type": "line", "name": "Exports", "encode": {"x": "Year", "y": "Exports"}, "showSymbol": True},
            {"type": "line", "name": "Imports", "encode": {"x": "Year", "y": "Imports"}, "showSymbol": True},
        ],
    },
    alt="Annual Colombia services imports exceed exports across the selected years",
)

st.caption(
    "Task 2 finding: exports dropped 35.9% in 2020, then reached $17.72B in 2025. "
    "Imports were higher than exports in every year."
)

selected_flow_data = annual_data[
    annual_data["Indicator Code"].eq(flow_code)
    & annual_data["Year"].eq(latest_year)
].copy()

partner_data = selected_flow_data[
    selected_flow_data["Product/Sector Code"].eq("S")
    & ~selected_flow_data["Partner Economy"].eq("World")
].copy()
partner_data["USD billions"] = partner_data["Value"].map(billions)
partner_data = partner_data.sort_values("Value", ascending=False)
partner_options = partner_data["Partner Economy"].drop_duplicates().tolist()
default_partners = partner_options[:8]

with st.sidebar:
    selected_partners = st.multiselect(
        f"{flow_label.lower()} partners to show ({latest_year})",
        options=partner_options,
        default=default_partners,
        help="Choose partner economies to include in the partner chart.",
    )

shown_partners = partner_data[partner_data["Partner Economy"].isin(selected_partners)].sort_values(
    "USD billions", ascending=True
)
sector_data = selected_flow_data[
    selected_flow_data["Partner Economy"].eq("World")
    & selected_flow_data["Product/Sector Code"].isin(MAJOR_SECTORS)
].copy()
sector_data["USD billions"] = sector_data["Value"].map(billions)
sector_data = sector_data.sort_values("USD billions", ascending=True)

st.subheader(f"{flow_label} breakdown · {latest_year}")
partner_column, sector_column = st.columns(2)
with partner_column:
    st.markdown(f"**By partner economy**")
    if shown_partners.empty:
        st.info("Choose one or more partners in the sidebar to show this chart.")
    else:
        partner_chart_data = shown_partners[["Partner Economy", "USD billions"]].rename(
            columns={"Partner Economy": "Partner"}
        )
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
                "dataset": {"source": partner_chart_data},
                "grid": {"left": 170, "right": 28, "top": 16, "bottom": 28},
                "xAxis": {"type": "value", "name": "USD billions"},
                "yAxis": {"type": "category", "inverse": True},
                "series": [{"type": "bar", "encode": {"x": "USD billions", "y": "Partner"}}],
            },
            alt=f"{flow_label} by selected partner economies in {latest_year}",
        )

with sector_column:
    st.markdown("**By major services sector**")
    sector_chart_data = sector_data[["Product/Sector", "USD billions"]].rename(
        columns={"Product/Sector": "Sector"}
    )
    st.echarts_chart(
        {
            "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
            "dataset": {"source": sector_chart_data},
            "grid": {"left": 225, "right": 28, "top": 16, "bottom": 28},
            "xAxis": {"type": "value", "name": "USD billions"},
            "yAxis": {"type": "category", "inverse": True},
            "series": [{"type": "bar", "encode": {"x": "USD billions", "y": "Sector"}}],
        },
        alt=f"{flow_label} by major services sector in {latest_year}",
    )

st.subheader("Annual totals")
table_data = annual.reset_index().rename(
    columns={
        "Year": "Year",
        "Exports": "Exports (USD billions)",
        "Imports": "Imports (USD billions)",
        "Trade balance": "Balance (USD billions)",
    }
)
st.dataframe(
    table_data,
    hide_index=True,
    column_config={
        "Exports (USD billions)": st.column_config.NumberColumn(format="$%.2fB"),
        "Imports (USD billions)": st.column_config.NumberColumn(format="$%.2fB"),
        "Balance (USD billions)": st.column_config.NumberColumn(format="$%.2fB"),
    },
    alt="Annual Colombia services exports, imports, and trade balance",
)

st.caption(
    "Source: cleaned WTO BaTiS data. Annual balanced services values are used for 2019–2025; "
    "quarterly observations and the separate commercial-services series are excluded. "
    "Partner and sector breakdowns use the selected flow and the last year in the year range."
)
