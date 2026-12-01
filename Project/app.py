
from pathlib import Path
import textwrap

import streamlit as st
import pandas as pd
import joblib

from components.theme import apply_theme


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Airbnb Price Prediction | NYC",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply the shared NYC theme
apply_theme()
# Homepage NYC hero image
ASSETS_DIR = Path(__file__).resolve().parent / "assets"
HERO_IMAGE = ASSETS_DIR / "nyc_skyline.jpg"

if HERO_IMAGE.exists():
    import base64

    with open(HERO_IMAGE, "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode()

    st.markdown(
        f"""
        <div class="nyc-hero-image">
            <img src="data:image/jpeg;base64,{image_data}">
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# 2. HTML RENDERING FUNCTION
# =========================================================

def show_html(content):
    """
    Render HTML directly using Streamlit's HTML component.
    This avoids Markdown interpreting HTML as code.
    """
    clean_content = textwrap.dedent(content).strip()
    st.html(clean_content)


# =========================================================
# 3. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "deployment" / "final_dataset.csv"
FEATURE_PATH = BASE_DIR / "deployment" / "feature_columns.pkl"


# =========================================================
# 4. LOAD DATASET
# =========================================================

@st.cache_data
def load_dataset():
    return pd.read_csv(DATA_PATH)


@st.cache_data
def load_feature_count():
    if FEATURE_PATH.exists():
        columns = joblib.load(FEATURE_PATH)
        return len(columns)
    return None


if not DATA_PATH.exists():
    st.error(
        "Dataset not found. Please check "
        "deployment/final_dataset.csv."
    )
    st.stop()

try:
    df = load_dataset()
    feature_count = load_feature_count()

except Exception as error:
    st.error("Unable to load the project data.")
    st.exception(error)
    st.stop()


# =========================================================
# 5. DATASET STATISTICS
# =========================================================

total_listings = len(df)

if "price" in df.columns:
    prices = pd.to_numeric(df["price"], errors="coerce")
    average_price = prices.mean()
else:
    average_price = None

total_neighbourhoods = (
    df["neighbourhood"].nunique()
    if "neighbourhood" in df.columns else 0
)

total_room_types = (
    df["room_type"].nunique()
    if "room_type" in df.columns else 0
)


# =========================================================
# 6. HIDE DEFAULT STREAMLIT NAVIGATION
# =========================================================

st.markdown(
    """
    <style>
    [data-testid="stSidebarNav"] {
        display: none !important;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 7. SIDEBAR
# =========================================================

with st.sidebar:

    show_html("""
    <div style="padding: 12px 4px 20px;">
        <div style="
            color: #F2C94C;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
        ">
            NEW YORK CITY
        </div>

        <div style="
            color: #FFFFFF;
            font-size: 27px;
            font-weight: 800;
            margin-top: 7px;
        ">
            AIRBNB
        </div>

        <div style="
            color: #B7BDC3;
            font-size: 12px;
            margin-top: 4px;
        ">
            Price Prediction System
        </div>
    </div>
    """)

    st.divider()

    show_html("""
    <div style="
        color: #F2C94C;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 12px;
    ">
        NAVIGATION
    </div>
    """)

    st.page_link("app.py", label="Home")
    st.page_link("pages/dashboard.py", label="Dashboard")
    st.page_link(
        "pages/price_prediction.py",
        label="Price Prediction"
    )

    st.divider()

    show_html("""
    <div style="
        background: #252E38;
        border: 1px solid #3B4650;
        border-radius: 8px;
        padding: 15px;
        color: #F5F3ED;
        font-size: 12px;
        line-height: 1.9;
    ">
        <div style="
            color: #F2C94C;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.5px;
            margin-bottom: 10px;
        ">
            PROJECT DETAILS
        </div>

        <b>Airbnb Price Prediction</b><br>
        Machine Learning and NLP<br><br>
        Model: Random Forest Regression<br>
        Text Processing: TF-IDF<br>
        Interface: Streamlit
    </div>
    """)

    st.divider()
    st.caption("Academic Machine Learning Project")


# =========================================================
# 8. HERO SECTION
# =========================================================

show_html("""
<div class="nyc-hero">

    <div style="
        color: #F2C94C;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2.5px;
        margin-bottom: 18px;
    ">
        NEW YORK CITY / LISTING PRICE ANALYTICS
    </div>

    <h1 style="
        font-size: clamp(32px, 5vw, 54px);
        line-height: 1.12;
        margin-bottom: 16px;
    ">
        Understand the market.
        <br>
        <span style="color: #D88CA3;">
            Predict the price.
        </span>
    </h1>

    <p style="
        max-width: 720px;
        color: #D0D3D5;
        font-size: 15px;
        line-height: 1.8;
    ">
        Explore Airbnb listing patterns across New York City
        and estimate nightly prices using machine learning
        and natural language processing.
    </p>

    <div style="margin-top: 24px;">
        <span class="borough-label">MANHATTAN</span>
        <span class="borough-label">BROOKLYN</span>
        <span class="borough-label">QUEENS</span>
        <span class="borough-label">BRONX</span>
        <span class="borough-label">STATEN ISLAND</span>
    </div>

</div>
""")


# =========================================================
# 9. PROJECT OVERVIEW
# =========================================================

show_html("""
<div class="section-kicker">01 / PROJECT OVERVIEW</div>

<div class="section-title">
    The project at a glance
</div>

<div class="section-description">
    An overview of the Airbnb dataset and the information
    used by the prediction system.
</div>
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Listings", f"{total_listings:,}")

with col2:
    if pd.notna(average_price):
        st.metric("Average Listing Price", f"${average_price:,.2f}")
    else:
        st.metric("Average Listing Price", "N/A")

with col3:
    st.metric("Neighbourhoods", f"{total_neighbourhoods:,}")

with col4:
    st.metric(
        "Model Features",
        f"{feature_count:,}" if feature_count is not None else "N/A"
    )


st.divider()


# =========================================================
# 10. APPLICATION FEATURES
# =========================================================

show_html("""
<div class="section-kicker">02 / APPLICATION FEATURES</div>

<div class="section-title">
    What this application offers
</div>

<div class="section-description">
    Three capabilities that bring together data,
    machine learning and interactive analytics.
</div>
""")

feature1, feature2, feature3 = st.columns(3, gap="medium")

with feature1:
    show_html("""
    <div class="nyc-card" style="min-height: 205px;">
        <div style="
            color: #B6533C;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1.5px;
        ">
            01 / PREDICTION
        </div>

        <h3 style="margin-top: 15px;">
            Machine Learning
        </h3>

        <p style="
            color: #777D82;
            font-size: 13px;
            line-height: 1.7;
        ">
            Random Forest Regression analyses listing
            characteristics to estimate the nightly
            price of an Airbnb property.
        </p>
    </div>
    """)

with feature2:
    show_html("""
    <div class="nyc-card" style="min-height: 205px;">
        <div style="
            color: #B6533C;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1.5px;
        ">
            02 / TEXT ANALYSIS
        </div>

        <h3 style="margin-top: 15px;">
            Natural Language Processing
        </h3>

        <p style="
            color: #777D82;
            font-size: 13px;
            line-height: 1.7;
        ">
            TF-IDF converts listing names into numerical
            features so textual information can be
            included in the prediction process.
        </p>
    </div>
    """)

with feature3:
    show_html("""
    <div class="nyc-card" style="min-height: 205px;">
        <div style="
            color: #B6533C;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1.5px;
        ">
            03 / EXPLORATION
        </div>

        <h3 style="margin-top: 15px;">
            Interactive Analytics
        </h3>

        <p style="
            color: #777D82;
            font-size: 13px;
            line-height: 1.7;
        ">
            Explore price distributions, borough-level
            patterns and geographical information
            through the project dashboard.
        </p>
    </div>
    """)


st.divider()


# =========================================================
# 11. PROJECT WORKFLOW
# =========================================================

show_html("""
<div class="section-kicker">03 / METHODOLOGY</div>

<div class="section-title">
    From data to prediction
</div>

<div class="section-description">
    The main stages followed in developing the
    Airbnb price prediction system.
</div>
""")

workflow = [
    ("01", "Data Collection", "Airbnb listing dataset"),
    ("02", "Data Cleaning", "Prepare and clean records"),
    ("03", "EDA", "Explore data patterns"),
    ("04", "NLP", "Apply TF-IDF"),
    ("05", "Feature Engineering", "Prepare model features"),
    ("06", "Model Training", "Random Forest Regression"),
    ("07", "Prediction", "Estimate listing price")
]

for start in range(0, len(workflow), 4):

    workflow_row = workflow[start:start + 4]
    columns = st.columns(4, gap="medium")

    for column, item in zip(columns, workflow_row):

        number, title, description = item

        with column:
            show_html(f"""
            <div class="nyc-card" style="
                min-height: 125px;
                margin-bottom: 12px;
            ">
                <div style="
                    color: #B6533C;
                    font-size: 11px;
                    font-weight: 800;
                    letter-spacing: 1px;
                ">
                    STAGE {number}
                </div>

                <div style="
                    color: #171C22;
                    font-size: 16px;
                    font-weight: 750;
                    margin-top: 12px;
                ">
                    {title}
                </div>

                <div style="
                    color: #777D82;
                    font-size: 12px;
                    margin-top: 6px;
                ">
                    {description}
                </div>
            </div>
            """)


st.divider()


# =========================================================
# 12. MODEL INFORMATION
# =========================================================

show_html("""
<div class="section-kicker">04 / MODEL INFORMATION</div>

<div class="section-title">
    The prediction engine
</div>

<div class="section-description">
    The system combines numerical and text-based features
    to estimate Airbnb listing prices.
</div>
""")

model_col, performance_col = st.columns([1.2, 1], gap="large")

with model_col:
    show_html("""
    <div class="nyc-dark-card" style="min-height: 260px;">

        <div style="
            color: #F2C94C;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
        ">
            SELECTED REGRESSION MODEL
        </div>

        <h2 style="
            color: #FFFFFF !important;
            margin-top: 18px;
        ">
            Random Forest Regression
        </h2>

        <p style="
            color: #D0D3D5;
            font-size: 13px;
            line-height: 1.8;
        ">
            The model uses listing characteristics,
            geographical information and text-derived
            features to estimate nightly prices.
        </p>

        <div style="
            border-top: 1px solid #46515C;
            margin-top: 22px;
            padding-top: 15px;
            color: #D88CA3;
            font-size: 12px;
            font-weight: 700;
        ">
            RANDOM FOREST + TF-IDF
        </div>

    </div>
    """)

with performance_col:
    show_html("""
    <div class="nyc-card" style="min-height: 155px;">

        <div class="section-kicker">
            PREVIOUSLY RECORDED RESULTS
        </div>

        <h3 style="margin-top: 12px;">
            Model evaluation
        </h3>

        <p style="
            color: #777D82;
            font-size: 12px;
            line-height: 1.6;
        ">
            These are historical project results, not
            a fresh model evaluation.
        </p>

    </div>
    """)

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("R² Score", "60.18%")

    with metric2:
        st.metric("MAE", "30.23")

    with metric3:
        st.metric("RMSE", "43.07")


st.caption(
    "Historical evaluation values. Revalidate the model "
    "before presenting them as current performance."
)


# =========================================================
# 13. EXPLORE THE APPLICATION
# =========================================================

st.divider()

show_html("""
<div class="section-kicker">05 / EXPLORE</div>

<div class="section-title">
    Explore the application
</div>

<div class="section-description">
    Move from the project overview to interactive
    data exploration or price prediction.
</div>
""")

dashboard_col, prediction_col = st.columns(2, gap="large")

with dashboard_col:
    show_html("""
    <div class="nyc-card">
        <h3>Explore the dashboard</h3>

        <p style="
            color: #777D82;
            font-size: 13px;
            line-height: 1.7;
        ">
            Analyse listing prices, borough-level patterns
            and neighbourhood information.
        </p>
    </div>
    """)

    st.page_link(
        "pages/dashboard.py",
        label="Open Dashboard",
        use_container_width=True
    )

with prediction_col:
    show_html("""
    <div class="nyc-card">
        <h3>Predict a listing price</h3>

        <p style="
            color: #777D82;
            font-size: 13px;
            line-height: 1.7;
        ">
            Enter property details and generate an
            estimated nightly Airbnb price.
        </p>
    </div>
    """)

    st.page_link(
        "pages/price_prediction.py",
        label="Open Price Prediction",
        use_container_width=True
    )


# =========================================================
# 14. FOOTER
# =========================================================

show_html("""
<div class="nyc-footer">
    <b>Airbnb Price Prediction System</b>
    <br>
    Machine Learning · Natural Language Processing · Data Analytics
    <br>
    Academic Project
</div>
""")
