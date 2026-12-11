import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="FAF6 U.S. Freight Analytics (2022)",
    page_icon="🚚",
    layout="wide",
)


# --- Load pre-aggregated tables (auto-refreshes if CSVs are re-exported) ---
@st.cache_data
def load_data(last_modified):
    base = "outputs/tables"
    cube = pd.read_csv(f"{base}/freight_cube.csv")
    orig = pd.read_csv(f"{base}/origin_regions_summary.csv")
    dest = pd.read_csv(f"{base}/destination_regions_summary.csv")
    corridors = pd.read_csv(f"{base}/top50_interregional_corridors.csv")
    imp = pd.read_csv(f"{base}/import_partners_summary.csv")
    exp = pd.read_csv(f"{base}/export_partners_summary.csv")
    return cube, orig, dest, corridors, imp, exp


cube_path = "outputs/tables/freight_cube.csv"
if not os.path.exists(cube_path):
    st.error(
        "Missing exported tables in `outputs/tables/`. Run the Stage 10 export cell in your Jupyter Notebook first."
    )
    st.stop()

last_mod = os.path.getmtime(cube_path)
cube, orig, dest, corridors, imp, exp = load_data(last_mod)

# --- Initialize Filter State ---
all_trades = sorted(cube["trade_type_name"].unique())
all_modes = sorted(cube["dms_mode_name"].unique())

if "trade_filter" not in st.session_state:
    st.session_state.trade_filter = list(all_trades)
if "mode_filter" not in st.session_state:
    st.session_state.mode_filter = list(all_modes)
if "top_n_filter" not in st.session_state:
    st.session_state.top_n_filter = 10


def set_modes(values):
    st.session_state.mode_filter = list(values)


def reset_all_filters():
    st.session_state.trade_filter = list(all_trades)
    st.session_state.mode_filter = list(all_modes)
    st.session_state.top_n_filter = 10


# --- Header + Popover Filter Button ---
header_col, filter_col = st.columns([4, 1], vertical_alignment="bottom")

with header_col:
    st.title("FAF6 U.S. Freight Flow Analytics (2022)")
    st.caption(
        "Interactive Operations Analytics Dashboard | Source: U.S. DOT Bureau of Transportation Statistics (FAF6.0 Regional Database)"
    )

with filter_col:
    with st.popover("Filter Freight Flows", icon=":material/tune:", width="stretch"):
        selected_trades = st.pills(
            "Trade Type",
            options=all_trades,
            key="trade_filter",
            selection_mode="multi",
        )

        # Short display labels for clean UI (underlying filter values stay exact)
        mode_labels = {
            "Truck (include customer pick-up)": "Truck",
            "Pipeline": "Pipeline",
            "Rail": "Rail",
            "Multiple modes & mail": "Multimodal",
            "Water": "Water",
            "Air (include truck-air)": "Air",
            "Other and unknown": "Other",
            "No domestic mode": "No Domestic Mode",
        }

        with st.container(horizontal=True, vertical_alignment="bottom"):
            st.markdown("**Domestic Transportation Mode**")
            st.button("Select all", type="tertiary", on_click=set_modes, args=(all_modes,))

        selected_modes = st.pills(
            "Domestic Transportation Mode",
            options=all_modes,
            key="mode_filter",
            format_func=lambda m: mode_labels.get(m, m),
            selection_mode="multi",
            label_visibility="collapsed",
            wrap=True,
        )

        top_n = st.slider(
            "Top N Items to Display",
            min_value=5,
            max_value=20,
            key="top_n_filter",
        )

        st.button(
            "Reset all filters",
            icon=":material/restart_alt:",
            on_click=reset_all_filters,
            width="stretch",
        )

# --- Apply Cross-Filters ---
filtered = cube[
    (cube["trade_type_name"].isin(selected_trades))
    & (cube["dms_mode_name"].isin(selected_modes))
]

if filtered.empty:
    st.warning("No data matches your current filter selection. Select at least one Trade Type and Mode.")
    st.stop()

# --- Executive KPI Row ---
total_tons = filtered["tons_2022"].sum()
total_val = filtered["value_2022"].sum()
val_per_ton = (total_val / total_tons) * 1000 if total_tons > 0 else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Freight Volume", f"{total_tons / 1e6:,.2f}B Tons")
k2.metric("Total Freight Value", f"${total_val / 1e6:,.2f}T")
k3.metric("Avg Value Density", f"${val_per_ton:,.0f} / Ton")
k4.metric("Active Commodities", f"{filtered['commodity_name'].nunique()} / 42")

st.divider()

# --- Dashboard Tabs ---
tab1, tab2, tab3, tab4 = st.tabs(
    ["Trade & Modes", "Commodities", "Regions & Corridors", "International Trade"]
)

# TAB 1: Trade & Modes
with tab1:
    c1, c2 = st.columns(2)

    trade_df = (
        filtered.groupby("trade_type_name", as_index=False)[["tons_2022", "value_2022"]]
        .sum()
        .sort_values("tons_2022", ascending=False)
    )
    trade_df["tons_B"] = trade_df["tons_2022"] / 1e6

    fig_trade = px.bar(
        trade_df,
        x="trade_type_name",
        y="tons_B",
        text_auto=".2f",
        color="trade_type_name",
        title="Freight Volume by Trade Type (Billion Short Tons)",
        labels={"trade_type_name": "Trade Type", "tons_B": "Billion Short Tons"},
    )
    fig_trade.update_layout(showlegend=False)
    c1.plotly_chart(fig_trade, width="stretch")

    mode_df = (
        filtered.groupby("dms_mode_name", as_index=False)[["tons_2022", "value_2022"]]
        .sum()
    )
    mode_df["tons_B"] = mode_df["tons_2022"] / 1e6
    mode_df["val_T"] = mode_df["value_2022"] / 1e6

    metric_mode = c2.radio(
        "Mode Chart Metric", ["Volume (Billion Tons)", "Value (Trillion USD)"], horizontal=True
    )
    x_col = "tons_B" if "Volume" in metric_mode else "val_T"
    mode_df = mode_df.sort_values(x_col, ascending=True)

    fig_mode = px.bar(
        mode_df,
        x=x_col,
        y="dms_mode_name",
        orientation="h",
        text_auto=".2f",
        title=f"Freight by Domestic Mode — {metric_mode}",
        labels={"dms_mode_name": "", x_col: metric_mode},
        color=x_col,
        color_continuous_scale="Blues" if "Volume" in metric_mode else "Greens",
    )
    fig_mode.update_layout(coloraxis_showscale=False)
    c2.plotly_chart(fig_mode, width="stretch")

# TAB 2: Commodities
with tab2:
    comm_df = (
        filtered.groupby("commodity_name", as_index=False)[["tons_2022", "value_2022"]]
        .sum()
    )
    comm_df["tons_B"] = comm_df["tons_2022"] / 1e6
    comm_df["val_T"] = comm_df["value_2022"] / 1e6
    comm_df["val_per_ton"] = (comm_df["value_2022"] / comm_df["tons_2022"]) * 1000

    c1, c2 = st.columns(2)

    top_t = comm_df.sort_values("tons_2022", ascending=False).head(top_n).sort_values("tons_2022")
    fig_ct = px.bar(
        top_t,
        x="tons_B",
        y="commodity_name",
        orientation="h",
        text_auto=".2f",
        title=f"Top {top_n} Commodities by Volume (Billion Tons)",
        labels={"commodity_name": "", "tons_B": "Billion Short Tons"},
        color="tons_B",
        color_continuous_scale="Blues",
    )
    fig_ct.update_layout(coloraxis_showscale=False)
    c1.plotly_chart(fig_ct, width="stretch")

    top_v = comm_df.sort_values("value_2022", ascending=False).head(top_n).sort_values("value_2022")
    fig_cv = px.bar(
        top_v,
        x="val_T",
        y="commodity_name",
        orientation="h",
        text_auto=".2f",
        title=f"Top {top_n} Commodities by Value (Trillion USD)",
        labels={"commodity_name": "", "val_T": "Trillion USD"},
        color="val_T",
        color_continuous_scale="Greens",
    )
    fig_cv.update_layout(coloraxis_showscale=False)
    c2.plotly_chart(fig_cv, width="stretch")

    fig_scatter = px.scatter(
        comm_df[comm_df["value_2022"] > 0],
        x="tons_B",
        y="val_T",
        size="val_per_ton",
        hover_name="commodity_name",
        log_x=True,
        log_y=True,
        title="Commodity Volume vs. Value (Log Scale — Bubble Size = $/Ton)",
        labels={"tons_B": "Volume (Billion Tons, log)", "val_T": "Value (Trillion USD, log)"},
    )
    st.plotly_chart(fig_scatter, width="stretch")

# TAB 3: Regions & Corridors
with tab3:
    st.info("Regional and corridor views reflect full 2022 Total Flows across all 134 domestic FAF zones.")
    c1, c2 = st.columns(2)

    top_o = orig.head(top_n).sort_values("tons_2022")
    fig_o = px.bar(
        top_o,
        x=top_o["tons_2022"] / 1e6,
        y="region",
        orientation="h",
        text_auto=".2f",
        title=f"Top {top_n} Origin Regions (Billion Tons)",
        labels={"x": "Billion Short Tons", "region": ""},
        color=top_o["tons_2022"],
        color_continuous_scale="Blues",
    )
    fig_o.update_layout(coloraxis_showscale=False)
    c1.plotly_chart(fig_o, width="stretch")

    top_d = dest.head(top_n).sort_values("tons_2022")
    fig_d = px.bar(
        top_d,
        x=top_d["tons_2022"] / 1e6,
        y="region",
        orientation="h",
        text_auto=".2f",
        title=f"Top {top_n} Destination Regions (Billion Tons)",
        labels={"x": "Billion Short Tons", "region": ""},
        color=top_d["tons_2022"],
        color_continuous_scale="Purples",
    )
    fig_d.update_layout(coloraxis_showscale=False)
    c2.plotly_chart(fig_d, width="stretch")

    st.subheader(f"Top {top_n} Inter-Regional Freight Corridors (Excluding Intra-Zone Moves)")
    top_corr = corridors.head(top_n).copy()
    top_corr["Million Short Tons"] = (top_corr["tons_2022"] / 1e3).round(2)
    top_corr["Billion USD"] = (top_corr["value_2022"] / 1e3).round(2)
    st.dataframe(
        top_corr[["corridor", "Million Short Tons", "Billion USD"]],
        width="stretch",
        hide_index=True,
    )

# TAB 4: International Trade
with tab4:
    c1, c2 = st.columns(2)

    imp_sorted = imp.sort_values("value_2022", ascending=True)
    fig_imp = px.bar(
        imp_sorted,
        x=imp_sorted["value_2022"] / 1e3,
        y="foreign_region",
        orientation="h",
        text_auto=".0f",
        title="2022 U.S. Imports by Foreign Region (Billion USD)",
        labels={"x": "Billion USD", "foreign_region": ""},
        color=imp_sorted["value_2022"],
        color_continuous_scale="Greens",
    )
    fig_imp.update_layout(coloraxis_showscale=False)
    c1.plotly_chart(fig_imp, width="stretch")

    exp_sorted = exp.sort_values("value_2022", ascending=True)
    fig_exp = px.bar(
        exp_sorted,
        x=exp_sorted["value_2022"] / 1e3,
        y="foreign_region",
        orientation="h",
        text_auto=".0f",
        title="2022 U.S. Exports by Foreign Region (Billion USD)",
        labels={"x": "Billion USD", "foreign_region": ""},
        color=exp_sorted["value_2022"],
        color_continuous_scale="Oranges",
    )
    fig_exp.update_layout(coloraxis_showscale=False)
    c2.plotly_chart(fig_exp, width="stretch")

# --- Footer ---
st.divider()
st.caption(
    "Built by Ijeoma L. Anya | [GitHub Repository](https://github.com/LiaBfab/us-faf6-freight-flow-analytics) | Data: U.S. DOT BTS (FAF6.0)"
)