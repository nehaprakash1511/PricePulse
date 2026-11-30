
import streamlit as st
import pandas as pd
import joblib

# ==========================================================
# PRICEPULSE | AI DYNAMIC PRICING PLATFORM
# PREMIUM PINK AND VIOLET EDITION
# ==========================================================

st.set_page_config(
    page_title="PricePulse | Intelligent Commerce",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# 1. CUSTOM DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #11121C;
    --panel: #1B1D2B;
    --panel-light: #25283A;
    --border: #38364D;
    --text: #F5F0FA;
    --muted: #AAA5B9;
    --pink: #D946EF;
    --violet: #8B5CF6;
    --orchid: #F0ABFC;
    --mint: #A7E8C2;
    --gold: #E9BD70;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            circle at 85% 0%,
            rgba(217,70,239,0.10),
            transparent 30%
        ),
        radial-gradient(
            circle at 5% 80%,
            rgba(139,92,246,0.08),
            transparent 30%
        ),
        #11121C;
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(17,18,28,0.85);
}

[data-testid="stSidebar"] {
    background: #191A29;
    border-right: 1px solid #38364D;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: #F5F0FA !important;
    letter-spacing: -0.7px;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,#25283A,#1C1E2D);
    border: 1px solid #38364D;
    border-radius: 16px;
    padding: 19px;
}

[data-testid="stMetricLabel"] {
    color: #AAA5B9 !important;
}

[data-testid="stMetricValue"] {
    color: #F5F0FA !important;
    font-weight: 800;
}

[data-testid="stMetricDelta"] {
    color: #A7E8C2 !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #38364D;
    border-radius: 13px;
    overflow: hidden;
}

.stButton button,
.stDownloadButton button {
    background: linear-gradient(100deg,#D946EF,#8B5CF6);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
    transition: 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(100deg,#F0ABFC,#A78BFA);
    color: #171323;
    border: none;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #25283A;
    border-radius: 9px;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg,#D946EF,#8B5CF6);
}

hr {
    border-color: #38364D;
}

.pp-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 7px 0 20px 0;
}

.pp-logo {
    width: 44px;
    height: 44px;
    background: linear-gradient(135deg,#D946EF,#8B5CF6);
    color: white;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    font-weight: 800;
}

.pp-brand-name {
    font-size: 25px;
    font-weight: 800;
    color: #F5F0FA;
    letter-spacing: -1px;
}

.pp-brand-sub {
    font-size: 10px;
    color: #AAA5B9;
    letter-spacing: 2px;
}

.pp-hero {
    background:
        radial-gradient(
            circle at 90% 20%,
            rgba(217,70,239,0.18),
            transparent 35%
        ),
        linear-gradient(120deg,#28243C,#1A1B2B);
    border: 1px solid #49405D;
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 25px;
}

.pp-eyebrow {
    color: #F0ABFC;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.pp-hero-title {
    color: #F5F0FA;
    font-family: 'Manrope', sans-serif;
    font-size: 36px;
    line-height: 1.2;
    font-weight: 800;
    margin: 13px 0;
}

.pp-hero-text {
    color: #C0B9CF;
    font-size: 14px;
    max-width: 600px;
    line-height: 1.7;
}

.pp-section {
    font-family: 'Manrope', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #F5F0FA;
    margin: 12px 0 4px 0;
}

.pp-muted {
    color: #AAA5B9;
    font-size: 12px;
}

.pp-price-panel {
    background: #222438;
    border: 1px solid #423B59;
    border-radius: 16px;
    padding: 22px;
}

.pp-highlight {
    color: #F0ABFC;
    font-weight: 800;
}

.pp-success {
    color: #A7E8C2;
    font-weight: 700;
}

[data-testid="stRadio"] label {
    color: #E9E4F1;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 2. LOAD DATA AND MODEL
# ==========================================================

@st.cache_resource
def load_resources():

    data = pd.read_csv("data/products.csv")

    model = joblib.load("price_model.joblib")

    encoder = joblib.load("category_encoder.joblib")

    features = joblib.load("model_features.joblib")

    return data, model, encoder, features


try:

    df, model, encoder, features = load_resources()

except Exception as error:

    st.error(f"Unable to load project resources: {error}")
    st.stop()


# ==========================================================
# 3. VALIDATE DATA
# ==========================================================

required_columns = [
    "product_id",
    "product_name",
    "category",
    "base_price",
    "demand_score",
    "inventory_level",
    "competitor_price",
    "seasonality",
    "units_sold"
]

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    st.error(f"Missing dataset columns: {missing}")
    st.stop()

if df.empty or (df["base_price"] <= 0).any():
    st.error("Invalid product or price records.")
    st.stop()


# ==========================================================
# 4. AI PREDICTION ENGINE
# ==========================================================

def predict_price(
    category,
    base_price,
    demand_score,
    inventory_level,
    competitor_price,
    seasonality,
    units_sold
):

    encoded_category = encoder.transform([category])[0]

    input_data = pd.DataFrame([{
        "category": encoded_category,
        "base_price": base_price,
        "demand_score": demand_score,
        "inventory_level": inventory_level,
        "competitor_price": competitor_price,
        "seasonality": seasonality,
        "units_sold": units_sold
    }])

    input_data = input_data[features]

    result = model.predict(input_data)[0]

    return max(0, float(result))


try:

    model_data = df.copy()

    model_data["category"] = encoder.transform(
        model_data["category"]
    )

    predictions = model.predict(
        model_data[features]
    )

    df["recommended_price"] = predictions.round(2)

    df["price_change"] = (
        (
            df["recommended_price"] - df["base_price"]
        ) / df["base_price"]
    ) * 100

    df["price_change"] = df["price_change"].round(2)

except Exception as error:

    st.error(f"Prediction error: {error}")
    st.stop()


# ==========================================================
# 5. SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.markdown("""
<div class="pp-brand">
    <div class="pp-logo">↗</div>
    <div>
        <div class="pp-brand-name">pricepulse.</div>
        <div class="pp-brand-sub">INTELLIGENT COMMERCE</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.caption("WORKSPACE")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Product Intelligence",
        "Price Simulator",
        "Reports",
        "About PricePulse"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("**ENGINE STATUS**")

st.sidebar.markdown(
    '<span style="color:#A7E8C2;">●</span> AI Model Ready',
    unsafe_allow_html=True
)

st.sidebar.caption("Random Forest Regressor")
st.sidebar.caption(f"{len(df)} sample products loaded")

st.sidebar.divider()

st.sidebar.caption("PRICEPULSE © 2026")
st.sidebar.caption("AI Pricing Intelligence")


# ==========================================================
# 6. OVERVIEW PAGE
# ==========================================================

if page == "Overview":

    st.markdown("""
    <div class="pp-hero">
        <div class="pp-eyebrow">
            ✦ AI-POWERED COMMERCE INTELLIGENCE
        </div>
        <div class="pp-hero-title">
            Pricing, with intelligence.
        </div>
        <div class="pp-hero-text">
            Understand your products, explore demand patterns,
            and discover AI-generated pricing recommendations
            from one intelligent workspace.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # KPI CALCULATIONS

    total_products = len(df)

    avg_base = df["base_price"].mean()

    avg_ai = df["recommended_price"].mean()

    avg_change = df["price_change"].mean()

    # KPI CARDS

    st.markdown(
        '<div class="pp-section">Business snapshot</div>',
        unsafe_allow_html=True
    )

    st.caption("A quick look at your product pricing intelligence.")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "PRODUCTS ANALYSED",
            f"{total_products}",
            "Product portfolio"
        )

    with c2:
        st.metric(
            "AVERAGE BASE PRICE",
            f"${avg_base:,.2f}"
        )

    with c3:
        st.metric(
            "AVERAGE AI PRICE",
            f"${avg_ai:,.2f}"
        )

    with c4:
        st.metric(
            "AVERAGE PRICE CHANGE",
            f"{avg_change:+.2f}%"
        )

    st.divider()

    # ANALYTICS

    left, right = st.columns([1.65, 1])

    with left:

        st.markdown(
            '<div class="pp-section">Price intelligence</div>',
            unsafe_allow_html=True
        )

        st.caption("Original price versus AI recommendation.")

        chart_df = df.set_index("product_name")[
            ["base_price", "recommended_price"]
        ]

        st.bar_chart(
            chart_df,
            stack=False,
            height=380
        )

    with right:

        st.markdown(
            '<div class="pp-section">Demand overview</div>',
            unsafe_allow_html=True
        )

        demand_high = int(
            (df["demand_score"] >= 80).sum()
        )

        demand_medium = int(
            (
                (df["demand_score"] >= 50)
                & (df["demand_score"] < 80)
            ).sum()
        )

        demand_low = int(
            (df["demand_score"] < 50).sum()
        )

        st.markdown(
            '<div class="pp-price-panel">',
            unsafe_allow_html=True
        )

        st.markdown("**High demand**")
        st.progress(demand_high / total_products)
        st.caption(f"{demand_high} products")

        st.markdown("**Medium demand**")
        st.progress(demand_medium / total_products)
        st.caption(f"{demand_medium} products")

        st.markdown("**Low demand**")
        st.progress(demand_low / total_products)
        st.caption(f"{demand_low} products")

        st.markdown("</div>", unsafe_allow_html=True)

        st.metric(
            "HIGH-DEMAND PRODUCTS",
            demand_high,
            "Demand score 80 or above"
        )

    st.divider()

    # FEATURED RECOMMENDATIONS

    st.markdown(
        '<div class="pp-section">Featured recommendations</div>',
        unsafe_allow_html=True
    )

    st.caption("Products with the largest absolute price movements.")

    featured = df.copy()

    featured["absolute_change"] = featured["price_change"].abs()

    featured = featured.nlargest(5, "absolute_change")

    featured_display = featured[
        [
            "product_name",
            "category",
            "base_price",
            "recommended_price",
            "price_change"
        ]
    ].copy()

    featured_display.columns = [
        "Product",
        "Category",
        "Base Price ($)",
        "AI Price ($)",
        "Change (%)"
    ]

    st.dataframe(
        featured_display,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Synthetic demonstration data. "
        "AI prices are model predictions, not verified market prices."
    )


# ==========================================================
# 7. PRODUCT INTELLIGENCE PAGE
# ==========================================================

elif page == "Product Intelligence":

    st.title("Product Intelligence")

    st.caption(
        "Explore your catalogue and understand individual product pricing."
    )

    st.divider()

    # SEARCH AND FILTERS

    search_col, category_col = st.columns([1.5, 1])

    with search_col:

        search_text = st.text_input(
            "Search products",
            placeholder="Search by product name..."
        )

    with category_col:

        categories = sorted(df["category"].unique())

        selected_categories = st.multiselect(
            "Filter categories",
            categories,
            default=categories
        )

    filtered = df[
        df["category"].isin(selected_categories)
    ].copy()

    if search_text:

        filtered = filtered[
            filtered["product_name"].str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    st.caption(
        f"Showing {len(filtered)} of {len(df)} products"
    )

    display = filtered[
        [
            "product_id",
            "product_name",
            "category",
            "base_price",
            "recommended_price",
            "price_change",
            "demand_score",
            "inventory_level"
        ]
    ].copy()

    display.columns = [
        "ID",
        "Product",
        "Category",
        "Base Price ($)",
        "AI Price ($)",
        "Change (%)",
        "Demand",
        "Inventory"
    ]

    st.dataframe(
        display,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    if not filtered.empty:

        st.markdown(
            '<div class="pp-section">Product details</div>',
            unsafe_allow_html=True
        )

        selected_product = st.selectbox(
            "Select a product",
            filtered["product_name"].tolist()
        )

        product = df[
            df["product_name"] == selected_product
        ].iloc[0]

        a, b, c = st.columns(3)

        a.metric(
            "Original price",
            f"${product['base_price']:.2f}"
        )

        b.metric(
            "AI recommendation",
            f"${product['recommended_price']:.2f}",
            f"{product['price_change']:+.2f}%"
        )

        c.metric(
            "Demand score",
            f"{product['demand_score']}/100"
        )

        st.markdown(
            '<div class="pp-price-panel">',
            unsafe_allow_html=True
        )

        st.markdown("**Product profile**")

        p1, p2 = st.columns(2)

        with p1:

            st.write("Product:", product["product_name"])
            st.write("Category:", product["category"])
            st.write("Product ID:", product["product_id"])
            st.write("Units sold:", int(product["units_sold"]))

        with p2:

            st.write(
                "Competitor price:",
                f"${product['competitor_price']:.2f}"
            )

            st.write("Inventory:", int(product["inventory_level"]))

            st.write("Seasonality:", product["seasonality"])

        st.markdown("</div>", unsafe_allow_html=True)

    else:

        st.info("No products match your filters.")


# ==========================================================
# 8. PRICE SIMULATOR PAGE
# ==========================================================

elif page == "Price Simulator":

    st.title("AI Price Simulator")

    st.caption(
        "Change product conditions and explore how the trained model "
        "responds to different pricing inputs."
    )

    st.divider()

    selected_product = st.selectbox(
        "Choose a product to simulate",
        df["product_name"].tolist()
    )

    product = df[
        df["product_name"] == selected_product
    ].iloc[0]

    st.markdown(
        '<div class="pp-section">Adjust product conditions</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        base_price = st.number_input(
            "Base price ($)",
            min_value=1.0,
            max_value=100000.0,
            value=float(product["base_price"]),
            step=1.0
        )

        demand_score = st.slider(
            "Demand score",
            min_value=0,
            max_value=100,
            value=int(product["demand_score"])
        )

        inventory_level = st.number_input(
            "Inventory level",
            min_value=0,
            max_value=100000,
            value=int(product["inventory_level"])
        )

    with right:

        competitor_price = st.number_input(
            "Competitor price ($)",
            min_value=0.01,
            max_value=100000.0,
            value=float(product["competitor_price"]),
            step=1.0
        )

        seasonality = st.slider(
            "Seasonality factor",
            min_value=0.5,
            max_value=2.0,
            value=float(product["seasonality"]),
            step=0.05
        )

        units_sold = st.number_input(
            "Units sold",
            min_value=0,
            max_value=1000000,
            value=int(product["units_sold"])
        )

    st.divider()

    if st.button(
        "✦ Generate AI Price Recommendation",
        use_container_width=True
    ):

        try:

            simulated_price = predict_price(
                category=product["category"],
                base_price=base_price,
                demand_score=demand_score,
                inventory_level=inventory_level,
                competitor_price=competitor_price,
                seasonality=seasonality,
                units_sold=units_sold
            )

            change = (
                (simulated_price - base_price)
                / base_price
            ) * 100

            st.markdown(
                '<div class="pp-section">Simulation results</div>',
                unsafe_allow_html=True
            )

            r1, r2, r3 = st.columns(3)

            r1.metric(
                "Base price",
                f"${base_price:,.2f}"
            )

            r2.metric(
                "Predicted AI price",
                f"${simulated_price:,.2f}",
                f"{change:+.2f}%"
            )

            r3.metric(
                "Price difference",
                f"${simulated_price - base_price:+,.2f}"
            )

            result_df = pd.DataFrame({
                "Metric": [
                    "Product",
                    "Category",
                    "Base Price",
                    "AI Recommended Price",
                    "Price Change"
                ],
                "Value": [
                    selected_product,
                    product["category"],
                    f"${base_price:.2f}",
                    f"${simulated_price:.2f}",
                    f"{change:+.2f}%"
                ]
            })

            st.dataframe(
                result_df,
                use_container_width=True,
                hide_index=True
            )

            st.session_state["last_simulation"] = result_df

            st.success(
                "Price prediction generated successfully."
            )

            st.caption(
                "Experimental model simulation. "
                "This is not a guarantee of profit or optimal market pricing."
            )

        except Exception as error:

            st.error(f"Unable to generate prediction: {error}")

    if "last_simulation" in st.session_state:

        st.download_button(
            "Download simulation result",
            data=st.session_state[
                "last_simulation"
            ].to_csv(index=False),
            file_name="pricepulse_simulation.csv",
            mime="text/csv",
            use_container_width=True
        )


# ==========================================================
# 9. REPORTS PAGE
# ==========================================================

elif page == "Reports":

    st.title("Pricing Reports")

    st.caption(
        "Review product pricing analysis and export your reports."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Products",
        len(df)
    )

    col2.metric(
        "Average Base Price",
        f"${df['base_price'].mean():,.2f}"
    )

    col3.metric(
        "Average AI Price",
        f"${df['recommended_price'].mean():,.2f}"
    )

    st.divider()

    st.subheader("Complete Pricing Report")

    report = df[
        [
            "product_id",
            "product_name",
            "category",
            "base_price",
            "recommended_price",
            "price_change",
            "demand_score",
            "inventory_level",
            "competitor_price",
            "units_sold"
        ]
    ].copy()

    report.columns = [
        "Product ID",
        "Product",
        "Category",
        "Base Price",
        "AI Recommended Price",
        "Price Change (%)",
        "Demand Score",
        "Inventory",
        "Competitor Price",
        "Units Sold"
    ]

    st.dataframe(
        report,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download Complete CSV Report",
        data=report.to_csv(index=False),
        file_name="PricePulse_Pricing_Report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.info(
        "This report contains synthetic sample product data "
        "and model-generated pricing recommendations."
    )


# ==========================================================
# 10. ABOUT PAGE
# ==========================================================

elif page == "About PricePulse":

    st.title("About PricePulse")

    st.markdown("""
    <div class="pp-hero">
        <div class="pp-eyebrow">OUR PLATFORM</div>
        <div class="pp-hero-title">
            Smarter pricing starts here.
        </div>
        <div class="pp-hero-text">
            PricePulse is an AI-powered dynamic pricing
            demonstration platform. It explores how product
            demand, inventory, competitor pricing and seasonal
            factors can support pricing recommendations.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Technology Stack")

    tech1, tech2 = st.columns(2)

    with tech1:

        st.markdown("""
        - **Python** — Programming language
        - **Pandas** — Data processing
        - **NumPy** — Numerical operations
        - **Scikit-learn** — Machine learning
        """)

    with tech2:

        st.markdown("""
        - **Random Forest** — Price prediction
        - **Streamlit** — Web dashboard
        - **Joblib** — Model storage
        - **Matplotlib** — Data visualization
        """)

    st.divider()

    st.subheader("Model Information")

    st.write("Model: Random Forest Regressor")
    st.write("Training dataset: 20 synthetic sample products")
    st.write("Prediction target: Demonstration target price")

    st.divider()

    st.subheader("Project Features")

    st.markdown("""
    - AI-generated price recommendations
    - Product catalogue analysis
    - Demand and inventory exploration
    - Interactive pricing simulation
    - Downloadable pricing reports
    """)

    st.warning(
        "PricePulse currently uses synthetic demonstration data "
        "and a demonstration pricing formula. It does not use "
        "live competitor data or verified real-world profit results."
    )


# ==========================================================
# 11. FOOTER
# ==========================================================

st.divider()

footer1, footer2 = st.columns(2)

with footer1:

    st.caption(
        "PRICEPULSE © 2026 | AI DYNAMIC PRICING ENGINE"
    )

with footer2:

    st.caption(
        "INTELLIGENT COMMERCE · PINK & VIOLET EDITION"
    )
