from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


MEASUREMENTS = [
    "radius",
    "texture",
    "perimeter",
    "area",
    "smoothness",
    "compactness",
    "concavity",
    "concave_points",
    "symmetry",
    "fractal_dimension",
]
COLUMNS = ["id", "diagnosis"] + [
    f"{measurement}_{stat}"
    for stat in ("mean", "se", "worst")
    for measurement in MEASUREMENTS
]
DATA_PATH = Path(__file__).resolve().parent / "data.csv"


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH, header=None, names=COLUMNS, dtype={"id": str})
    data["diagnosis"] = data["diagnosis"].map(
        {"B": "Benign", "M": "Malignant"}
    )
    for column in COLUMNS[2:]:
        data[column] = pd.to_numeric(data[column], errors="raise")
    if data["diagnosis"].isna().any():
        raise ValueError("The diagnosis column contains an unknown value.")
    return data


st.set_page_config(page_title="Cell Measurement Explorer", page_icon="✨", layout="wide")
st.markdown(
    """
    <style>
    :root {
        color-scheme: light;
        --text-color: #351329;
        --background-color: #fff0f8;
        --secondary-background-color: #fffafd;
        --primary-color: #e6007e;
    }
    .stApp {
        background:
            radial-gradient(ellipse at 3% 3%, #ffc0e0 0, transparent 30%),
            radial-gradient(ellipse at 97% 12%, #e8c7ff 0, transparent 27%),
            linear-gradient(135deg, #fff0f8 0%, #fffafd 55%, #fff0fa 100%);
    }
    [data-testid="stMainBlockContainer"] {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stAppViewContainer"],
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stCaptionContainer"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-testid="stSelectbox"] label {
        color: #351329 !important;
    }
    [data-testid="stHeader"] {
        background: linear-gradient(90deg, #ffacd1 0%, #ff83bd 100%);
        border-bottom: 2px solid #ec168f;
    }
    [data-testid="stHeader"] button {
        color: #351329 !important;
    }
    h2, h3 {
        color: #c90068;
    }
    h2 {
        font-weight: 750;
        letter-spacing: -0.02em;
    }
    .hero {
        position: relative;
        overflow: hidden;
        margin: 0 0 1.5rem;
        padding: 2rem 2.2rem;
        color: #ffffff;
        background: linear-gradient(115deg, #e6007e 0%, #bd1a9b 52%, #7629bf 100%);
        border: 1px solid rgba(255, 255, 255, 0.6);
        border-radius: 28px;
        box-shadow: 0 14px 34px rgba(181, 18, 123, 0.22);
    }
    .hero-kicker {
        margin-bottom: 0.7rem;
        color: #ffe4f2;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }
    .hero h1 {
        position: relative;
        z-index: 1;
        margin: 0;
        color: #ffffff !important;
        font-size: clamp(2rem, 4vw, 3.2rem);
        font-weight: 850;
        letter-spacing: -0.045em;
        line-height: 1.1;
    }
    .hero p {
        position: relative;
        z-index: 1;
        max-width: 46rem;
        margin: 0.8rem 0 1.2rem;
        color: #fff4fb !important;
        font-size: 1.05rem;
        line-height: 1.55;
    }
    .hero-pills {
        position: relative;
        z-index: 1;
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
    }
    .hero-pills span {
        padding: 0.38rem 0.8rem;
        color: #ffffff;
        background: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(255, 255, 255, 0.42);
        border-radius: 999px;
        font-size: 0.83rem;
        font-weight: 650;
    }
    .hero-sparkle {
        position: absolute;
        top: 0.3rem;
        right: 2rem;
        color: rgba(255, 255, 255, 0.22);
        font-size: 8rem;
        line-height: 1;
        transform: rotate(12deg);
    }
    [data-testid="stBaseButton-primary"] {
        color: #ffffff !important;
        background: linear-gradient(100deg, #e6007e, #7629bf);
        border: 0;
        border-radius: 999px;
        box-shadow: 0 7px 18px rgba(181, 18, 123, 0.2);
        transition: transform 160ms ease, box-shadow 160ms ease;
    }
    [data-testid="stBaseButton-primary"]:hover {
        color: #ffffff !important;
        background: linear-gradient(100deg, #cf006f, #6420a8);
        box-shadow: 0 10px 24px rgba(181, 18, 123, 0.28);
        transform: translateY(-2px);
    }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #ffffff, #fff3fa);
        border: 1px solid #ff8fc7;
        border-radius: 18px;
        padding: 1rem;
        box-shadow: 0 8px 22px rgba(225, 0, 120, 0.11);
    }
    [data-testid="stMetricValue"] {
        color: #bd126d !important;
        font-weight: 800;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 250, 253, 0.9);
        border: 1px solid #ffc1df !important;
        border-radius: 22px !important;
        box-shadow: 0 8px 24px rgba(181, 18, 123, 0.08);
    }
    [data-baseweb="select"] {
        color: #351329;
        background-color: #fffafd;
        border-color: #f04b9b;
    }
    [role="listbox"],
    [role="option"] {
        color: #351329;
        background-color: #fffafd;
    }
    [data-testid="stSelectbox"] > label {
        font-weight: 600;
        color: #a80056 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.html(
    """
    <style>
    @keyframes sparkle-burst {
        0% { opacity: 0; transform: scale(0.25) rotate(-20deg); }
        20% { opacity: 1; }
        100% {
            opacity: 0;
            transform: translate(var(--sparkle-x), var(--sparkle-y)) scale(0.7) rotate(35deg);
        }
    }
    .cell-explorer-sparkle {
        position: fixed;
        z-index: 999999;
        pointer-events: none;
        font-size: 1.6rem;
        line-height: 1;
        animation: sparkle-burst 1100ms ease-out forwards;
    }
    @media (prefers-reduced-motion: reduce) {
        .cell-explorer-sparkle { animation-duration: 300ms; }
    }
    </style>
    <script>
    (() => {
        if (window.cellExplorerSparklesInstalled) return;
        window.cellExplorerSparklesInstalled = true;
        document.addEventListener("click", (event) => {
            const bounds = event.target.getBoundingClientRect();
            const x = event.clientX || bounds.left + bounds.width / 2;
            const y = event.clientY || bounds.top + bounds.height / 2;
            const sparkles = ["✨", "💖", "✦", "🌸", "⭐", "💫"];
            for (let index = 0; index < sparkles.length; index += 1) {
                const angle = (index / sparkles.length) * Math.PI * 2;
                const sparkle = document.createElement("span");
                sparkle.className = "cell-explorer-sparkle";
                sparkle.textContent = sparkles[index];
                sparkle.style.left = `${x}px`;
                sparkle.style.top = `${y}px`;
                sparkle.style.setProperty("--sparkle-x", `${Math.cos(angle) * 48}px`);
                sparkle.style.setProperty("--sparkle-y", `${Math.sin(angle) * 48}px`);
                document.body.appendChild(sparkle);
                window.setTimeout(() => sparkle.remove(), 1200);
            }
        });
    })();
    </script>
    """,
    unsafe_allow_javascript=True,
)

sparkle_col, hint_col = st.columns([1, 3])
with sparkle_col:
    if st.button("Make it sparkle ✨", type="primary"):
        st.balloons()
        st.toast("A little extra sparkle for you!", icon="💖")
with hint_col:
    st.caption("Click the button for a celebration, or try the diagnosis filter to explore the charts.")

try:
    data = load_data()
except (OSError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Could not read the dataset: {error}")
    st.stop()

st.markdown(
    f"""
    <div class="hero">
        <div class="hero-kicker">✨ Your data playground ✨</div>
        <h1>Cell Measurement Explorer</h1>
        <p>Discover how cell measurements look across the samples. Pick a diagnosis,
        explore the charts, and see what changes.</p>
        <div class="hero-pills">
            <span>💗 {len(data):,} samples</span>
            <span>🌸 30 measurements</span>
            <span>✨ Made for curious minds</span>
        </div>
        <div class="hero-sparkle" aria-hidden="true">✦</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Choose your view")
st.caption("Your selection updates the summary numbers and both charts.")
diagnosis_filter = st.selectbox(
    "Choose which samples to view",
    ["All diagnoses", "Benign", "Malignant"],
    help="This filter updates the numbers and both charts below.",
)

measurement_columns = COLUMNS[2:]
histogram_col, x_axis_col, y_axis_col = st.columns(3)
with histogram_col:
    histogram_measurement = st.selectbox(
        "Histogram measurement",
        measurement_columns,
        index=measurement_columns.index("radius_mean"),
        format_func=lambda column: column.replace("_", " ").title(),
    )
with x_axis_col:
    x_measurement = st.selectbox(
        "Scatterplot horizontal axis",
        measurement_columns,
        index=measurement_columns.index("radius_mean"),
        format_func=lambda column: column.replace("_", " ").title(),
    )
with y_axis_col:
    y_measurement = st.selectbox(
        "Scatterplot vertical axis",
        measurement_columns,
        index=measurement_columns.index("area_mean"),
        format_func=lambda column: column.replace("_", " ").title(),
    )

with st.expander("Narrow by average radius or area"):
    radius_filter_col, area_filter_col = st.columns(2)
    with radius_filter_col:
        radius_range = st.slider(
            "Average radius range",
            min_value=float(data["radius_mean"].min()),
            max_value=float(data["radius_mean"].max()),
            value=(float(data["radius_mean"].min()), float(data["radius_mean"].max())),
            step=0.1,
            format="%.1f",
        )
    with area_filter_col:
        area_range = st.slider(
            "Average area range",
            min_value=float(data["area_mean"].min()),
            max_value=float(data["area_mean"].max()),
            value=(float(data["area_mean"].min()), float(data["area_mean"].max())),
            step=1.0,
            format="%.1f",
        )

selected = data
if diagnosis_filter != "All diagnoses":
    selected = selected[selected["diagnosis"] == diagnosis_filter]
selected = selected[
    selected["radius_mean"].between(*radius_range)
    & selected["area_mean"].between(*area_range)
]

st.subheader("Your snapshot")
count_col, radius_col, area_col = st.columns(3)
count_col.metric("Samples shown", f"{len(selected):,}")
radius_col.metric(
    "Average radius_mean",
    f"{selected['radius_mean'].mean():.2f}" if not selected.empty else "—",
)
area_col.metric(
    "Average area_mean",
    f"{selected['area_mean'].mean():.1f}" if not selected.empty else "—",
)
if selected.empty:
    st.warning("No samples match these filters. Widen a range to see charts.")
st.caption(
    "These averages describe only the samples selected above; the file does not list measurement units."
)

st.subheader("Explore the patterns")
hist_col, scatter_col = st.columns(2)

with hist_col:
    with st.container(border=True):
        st.subheader(f"Distribution of {histogram_measurement.replace('_', ' ')}")
        st.caption("Hover over bars for counts; drag to zoom and double-click to reset.")
        median_value = selected[histogram_measurement].median()
        hist_fig = go.Figure(
            go.Histogram(
                x=selected[histogram_measurement],
                nbinsx=30,
                marker={"color": "#ec168f", "line": {"color": "#fffafd", "width": 1}},
                hovertemplate=(
                    f"{histogram_measurement.replace('_', ' ').title()}: %{{x}}"
                    "<br>Samples in range: %{y}<extra></extra>"
                ),
            )
        )
        if not selected.empty:
            hist_fig.add_vline(
                x=median_value,
                line_dash="dash",
                line_color="#6b21a8",
                annotation_text=f"Median {median_value:.3g}",
                annotation_position="top",
            )
        hist_fig.update_layout(
            height=330,
            margin={"l": 35, "r": 18, "t": 35, "b": 45},
            paper_bgcolor="#fffafd",
            plot_bgcolor="#fffafd",
            font={"color": "#351329"},
            showlegend=False,
            bargap=0.08,
            dragmode="zoom",
        )
        hist_fig.update_xaxes(
            title=histogram_measurement.replace("_", " ").title(),
            gridcolor="#ffc1df",
            zeroline=False,
        )
        hist_fig.update_yaxes(
            title="Number of samples",
            gridcolor="#ffc1df",
            zeroline=False,
        )
        st.plotly_chart(
            hist_fig,
            width="stretch",
            config={"displaylogo": False, "scrollZoom": True},
            key="radius_histogram",
        )

with scatter_col:
    with st.container(border=True):
        st.subheader(
            f"{x_measurement.replace('_', ' ').title()} vs. "
            f"{y_measurement.replace('_', ' ').title()}"
        )
        st.caption("Hover for details, click a dot to inspect it, or drag to zoom.")
        colors = {"Benign": "#e6007e", "Malignant": "#7b2cbf"}
        scatter_fig = go.Figure()
        for diagnosis in ["Benign", "Malignant"]:
            group = selected[selected["diagnosis"] == diagnosis]
            if not group.empty:
                scatter_fig.add_trace(
                    go.Scatter(
                        x=group[x_measurement],
                        y=group[y_measurement],
                        mode="markers",
                        name=diagnosis,
                        customdata=group[
                            ["id", "diagnosis", x_measurement, y_measurement]
                        ].to_numpy(),
                        marker={
                            "color": colors[diagnosis],
                            "symbol": "circle" if diagnosis == "Benign" else "diamond",
                            "size": 8,
                            "opacity": 0.8,
                            "line": {"color": "#fffafd", "width": 1},
                        },
                        hovertemplate=(
                            "Diagnosis: %{customdata[1]}<br>"
                            "Sample ID: %{customdata[0]}<br>"
                            f"{x_measurement.replace('_', ' ').title()}: %{{x:.4g}}<br>"
                            f"{y_measurement.replace('_', ' ').title()}: %{{y:.4g}}"
                            "<extra></extra>"
                        ),
                    )
                )
        scatter_fig.update_layout(
            height=330,
            margin={"l": 35, "r": 18, "t": 35, "b": 45},
            paper_bgcolor="#fffafd",
            plot_bgcolor="#fffafd",
            font={"color": "#351329"},
            legend={
                "title": "Diagnosis",
                "bgcolor": "rgba(255,255,255,0.8)",
                "bordercolor": "#ff9dcc",
                "borderwidth": 1,
            },
            dragmode="zoom",
            clickmode="event+select",
        )
        scatter_fig.update_xaxes(
            title=x_measurement.replace("_", " ").title(),
            gridcolor="#ffc1df",
            zeroline=False,
        )
        scatter_fig.update_yaxes(
            title=y_measurement.replace("_", " ").title(),
            gridcolor="#ffc1df",
            zeroline=False,
        )
        scatter_chart_key = (
            f"scatter_{diagnosis_filter.replace(' ', '_')}_{x_measurement}_{y_measurement}_"
            f"{radius_range[0]:.2f}_{radius_range[1]:.2f}_"
            f"{area_range[0]:.1f}_{area_range[1]:.1f}"
        )
        scatter_event = st.plotly_chart(
            scatter_fig,
            width="stretch",
            config={"displaylogo": False, "scrollZoom": True},
            key=scatter_chart_key,
            on_select="rerun",
            selection_mode="points",
        )

selected_points = scatter_event.selection.points
if selected_points:
    sample_id = str(selected_points[0]["customdata"][0])
    sample_rows = selected[selected["id"] == sample_id]
    if not sample_rows.empty:
        sample = sample_rows.iloc[0]
        st.subheader(f"Sample {sample_id} details")
        detail_cols = st.columns(3)
        detail_cols[0].metric("Diagnosis", sample["diagnosis"])
        detail_cols[1].metric(
            x_measurement.replace("_", " ").title(),
            f"{sample[x_measurement]:.4g}",
        )
        detail_cols[2].metric(
            y_measurement.replace("_", " ").title(),
            f"{sample[y_measurement]:.4g}",
        )
        with st.expander("See all measurement values for this sample"):
            sample_measurements = pd.DataFrame(
                {
                    "Measurement": [
                        column.replace("_", " ").title()
                        for column in measurement_columns
                    ],
                    "Value": [sample[column] for column in measurement_columns],
                }
            )
            st.dataframe(sample_measurements, hide_index=True, width="stretch")

st.caption(
    "Patterns in this dataset do not show that a measurement causes a diagnosis or predict what will happen for an individual."
)
