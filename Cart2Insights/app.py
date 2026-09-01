import streamlit as st
import pandas as pd
import os


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide"
)


# =========================================================
# CUSTOM DASHBOARD STYLE
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f7f9fc;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: white !important;
}


/* KPI Cards */

[data-testid="stMetric"] {
    background-color: white;
    padding: 12px 10px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    border: 1px solid #e5e7eb;
    min-width: 0;
}

[data-testid="stMetricLabel"] {
    font-size: 12px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    font-size: 18px !important;
    font-weight: 700 !important;
    white-space: nowrap !important;
    letter-spacing: -0.6px !important;
}


/* Headers */

h1 {
    font-weight: 700;
}

h2, h3 {
    font-weight: 600;
}


/* Dataframes */

[data-testid="stDataFrame"] {
    border-radius: 10px;
}


/* Buttons */

.stButton > button {
    border-radius: 8px;
}


/* Divider */

hr {
    margin-top: 1rem;
    margin-bottom: 1rem;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

BASE_PATH = r"C:\Users\Lenovo\OneDrive\Desktop\Cart2Insights\Data\Raw"


@st.cache_data
def load_data():

    customers = pd.read_csv(
        os.path.join(BASE_PATH, "customers.csv")
    )

    geolocation = pd.read_csv(
        os.path.join(BASE_PATH, "geolocation.csv")
    )

    orders = pd.read_csv(
        os.path.join(BASE_PATH, "orders.csv")
    )

    order_items = pd.read_csv(
        os.path.join(BASE_PATH, "order_items.csv")
    )

    order_payments = pd.read_csv(
        os.path.join(BASE_PATH, "order_payments.csv")
    )

    order_reviews = pd.read_csv(
        os.path.join(BASE_PATH, "order_reviews.csv")
    )

    products = pd.read_csv(
        os.path.join(BASE_PATH, "products.csv")
    )

    product_translation = pd.read_csv(
        os.path.join(
            BASE_PATH,
            "product_category_name_translation.csv"
        )
    )

    sellers = pd.read_csv(
        os.path.join(BASE_PATH, "sellers.csv")
    )

    return (
        customers,
        geolocation,
        orders,
        order_items,
        order_payments,
        order_reviews,
        products,
        product_translation,
        sellers
    )


(
    customers,
    geolocation,
    orders,
    order_items,
    order_payments,
    order_reviews,
    products,
    product_translation,
    sellers
) = load_data()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🛒 Cart2Insights")

st.sidebar.write(
    "E-Commerce Performance Analysis"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Select Analysis",
    [
        "📊 Executive Overview",
        "💰 Sales & Revenue",
        "👥 Customer Analytics",
        "💳 Payment Analytics",
        "⭐ Review & Complaints",
        "🚚 Delivery Performance",
        "🏪 Seller Performance",
        "📦 Product Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Cart2Insights\n\n"
    "E-Commerce Performance Intelligence Dashboard"
)


# =========================================================
# COMMON KPIs
# =========================================================

total_orders = orders["order_id"].nunique()

total_customers = customers["customer_id"].nunique()

total_revenue = (
    order_items["price"]
    .sum()
)

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0
    else 0
)

average_review = (
    order_reviews["review_score"].mean()
)


# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================

if page == "📊 Executive Overview":

    st.title("🛒 Cart2Insights")

    st.subheader(
        "E-Commerce Performance Intelligence Dashboard"
    )

    st.write(
        "A complete business analysis covering sales, "
        "customers, payments, reviews, delivery, sellers "
        "and products."
    )

    st.divider()


    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

    col2.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col3.metric(
        "Total Revenue",
        f"R$ {total_revenue:,.2f}"
    )

    col4.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

    col5.metric(
        "Average Review Score",
        f"{average_review:.2f} / 5"
    )

    st.divider()


    # -----------------------------------------------------
    # KEY BUSINESS INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Key Business Insights")

    top_state = (
        customers["customer_state"]
        .value_counts()
        .idxmax()
    )

    st.markdown(f"""
    - 🛒 **{total_orders:,} orders** were recorded across the marketplace.
    - 💰 Total product revenue is approximately **R$ {total_revenue:,.2f}**.
    - ⭐ The overall average customer review score is **{average_review:.2f} / 5**.
    - 📍 **{top_state}** is the state with the highest number of customers.
    - 💳 Payment behavior shows strong usage of credit-card transactions.
    - 🚚 Delivery performance is an important contributor to customer satisfaction.
    """)

    st.divider()


    # -----------------------------------------------------
    # REVIEW DISTRIBUTION
    # -----------------------------------------------------

    st.header("⭐ Review Score Distribution")

    review_distribution = (
        order_reviews["review_score"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(
        review_distribution,
        use_container_width=True
    )


# =========================================================
# SALES & REVENUE
# =========================================================

elif page == "💰 Sales & Revenue":

    st.title("💰 Sales & Revenue Analysis")

    st.write(
        "Analysis of revenue, order volume, customer markets "
        "and major revenue contributors."
    )

    st.divider()


    # -----------------------------------------------------
    # SALES KPIs
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"R$ {total_revenue:,.2f}"
    )

    col2.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

    col3.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

    st.divider()


    # -----------------------------------------------------
    # REVENUE BY CUSTOMER STATE
    # -----------------------------------------------------

    st.header("🌎 Revenue by Customer State")

    state_revenue = (
        orders[
            ["order_id", "customer_id"]
        ]
        .merge(
            customers[
                ["customer_id", "customer_state"]
            ],
            on="customer_id",
            how="left"
        )
        .merge(
            order_items[
                ["order_id", "price"]
            ],
            on="order_id",
            how="left"
        )
        .groupby("customer_state")["price"]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(10)
    )

    st.bar_chart(
        state_revenue,
        use_container_width=True
    )

    st.dataframe(
        state_revenue.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # SALES INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Sales Insights")

    top_revenue_state = state_revenue.index[0]

    st.markdown(f"""
    - 💰 **{top_revenue_state}** generates the highest customer revenue.
    - 📊 The top states contribute a significant share of marketplace revenue.
    - 🛍️ Revenue concentration can help identify priority markets.
    - 📈 High-performing states can be targeted for additional marketing and customer-retention campaigns.
    """)


# =========================================================
# CUSTOMER ANALYTICS
# =========================================================

elif page == "👥 Customer Analytics":

    st.title("👥 Customer Analytics")

    st.write(
        "Analysis of customer distribution, purchasing behavior "
        "and customer contribution."
    )

    st.divider()


    # -----------------------------------------------------
    # CUSTOMER TYPES
    # -----------------------------------------------------

    customer_order_counts = (
        orders
        .groupby("customer_id")["order_id"]
        .nunique()
    )

    repeat_customers = (
        customer_order_counts > 1
    ).sum()

    one_time_customers = (
        customer_order_counts == 1
    ).sum()


    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "One-Time Customers",
        f"{one_time_customers:,}"
    )

    col3.metric(
        "Repeat Customers",
        f"{repeat_customers:,}"
    )

    st.divider()


    # -----------------------------------------------------
    # CUSTOMER STATES
    # -----------------------------------------------------

    st.header("🌎 Top 10 Customer States by Orders")

    state_orders = (
        customers
        .groupby("customer_state")
        .size()
        .sort_values(
            ascending=False
        )
        .head(10)
    )

    st.bar_chart(
        state_orders,
        use_container_width=True
    )

    st.dataframe(
        state_orders.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # CUSTOMER INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Customer Insights")

    st.markdown("""
    - 📍 The leading customer states represent the strongest marketplace markets.
    - 👥 Customer concentration is highest in major commercial regions.
    - 🔁 Repeat-customer analysis helps measure retention opportunities.
    - 🎯 Retention campaigns can focus on customers who have already completed one purchase.
    """)


# =========================================================
# PAYMENT ANALYTICS
# =========================================================

elif page == "💳 Payment Analytics":

    st.title("💳 Payment Analytics")

    st.write(
        "Analysis of payment methods, payment revenue "
        "and installment behavior."
    )

    st.divider()


    # -----------------------------------------------------
    # PAYMENT METHOD COUNT
    # -----------------------------------------------------

    payment_counts = (
        order_payments["payment_type"]
        .value_counts()
    )

    st.header("💳 Payment Method Distribution")

    st.bar_chart(
        payment_counts,
        use_container_width=True
    )

    st.dataframe(
        payment_counts.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # PAYMENT REVENUE
    # -----------------------------------------------------

    st.header("💰 Revenue by Payment Method")

    payment_revenue = (
        order_payments
        .groupby("payment_type")["payment_value"]
        .sum()
        .sort_values(
            ascending=False
        )
    )

    st.bar_chart(
        payment_revenue,
        use_container_width=True
    )

    st.dataframe(
        payment_revenue.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # INSTALLMENTS
    # -----------------------------------------------------

    st.header(
        "💳 Average Payment by Installment Count"
    )

    credit_card = order_payments[
        order_payments["payment_type"] == "credit_card"
    ]

    avg_installment = (
        credit_card
        .groupby("payment_installments")[
            "payment_value"
        ]
        .mean()
        .sort_index()
    )

    st.line_chart(
        avg_installment,
        use_container_width=True
    )

    st.divider()


    # -----------------------------------------------------
    # PAYMENT INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Payment Insights")

    dominant_payment = (
        payment_counts.idxmax()
    )

    st.markdown(f"""
    - 💳 **{dominant_payment}** is the most frequently used payment method.
    - 💰 Payment-value analysis shows the financial contribution of each payment method.
    - 📊 Credit-card installment behavior provides insight into customer purchasing preferences.
    - 🛒 Payment analysis can help optimize checkout and financing strategies.
    """)


# =========================================================
# REVIEW & COMPLAINTS
# =========================================================

elif page == "⭐ Review & Complaints":

    st.title("⭐ Review & Complaint Analysis")

    st.write(
        "Analysis of customer satisfaction and the major "
        "issues mentioned in negative reviews."
    )

    st.divider()


    # -----------------------------------------------------
    # REVIEW DISTRIBUTION
    # -----------------------------------------------------

    st.header("⭐ Review Score Distribution")

    review_distribution = (
        order_reviews["review_score"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(
        review_distribution,
        use_container_width=True
    )

    st.divider()


    # -----------------------------------------------------
    # LOW RATINGS
    # -----------------------------------------------------

    low_rating_reviews = order_reviews[
        order_reviews["review_score"] <= 2
    ]

    low_rating_count = len(
        low_rating_reviews
    )


    # Only reviews that actually contain comments

    low_rating_comments = (
        low_rating_reviews[
            low_rating_reviews[
                "review_comment_message"
            ].notna()
        ]
    )

    comment_count = len(
        low_rating_comments
    )


    if low_rating_count > 0:

        comment_percentage = (
            comment_count /
            low_rating_count
        ) * 100

    else:

        comment_percentage = 0


    # -----------------------------------------------------
    # COMPLAINT COMMENTS
    # -----------------------------------------------------

    comments = (
        low_rating_comments[
            "review_comment_message"
        ]
        .fillna("")
        .astype(str)
        .str.lower()
    )


    # Product-related complaints

    product_issue_count = (
        comments
        .str.contains(
            "produto|product|qualidade|defeito|errado|quebrado",
            na=False
        )
        .sum()
    )


    # Delivery-related complaints

    delivery_issue_count = (
        comments
        .str.contains(
            "entrega|entregue|chegou|prazo|atrasado|atraso",
            na=False
        )
        .sum()
    )


    # -----------------------------------------------------
    # REVIEW KPIs
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Low-Rating Reviews",
        f"{low_rating_count:,}"
    )

    col2.metric(
        "Low-Rating Reviews with Comments",
        f"{comment_count:,}"
    )

    col3.metric(
        "Product Issue Comments",
        f"{product_issue_count:,}"
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Delivery Issue Comments",
        f"{delivery_issue_count:,}"
    )

    col5.metric(
        "Comment Rate",
        f"{comment_percentage:.2f}%"
    )

    st.divider()


    # -----------------------------------------------------
    # COMPLAINT THEMES
    # -----------------------------------------------------

    st.header(
        "📌 Negative Review Complaint Themes"
    )

    complaints = pd.Series(
        {
            "Product Issues": product_issue_count,
            "Delivery Issues": delivery_issue_count
        }
    )

    st.bar_chart(
        complaints,
        use_container_width=True
    )

    st.dataframe(
        complaints.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # REVIEW INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Review Insights")

    if product_issue_count > delivery_issue_count:

        main_issue = "Product Issues"

    else:

        main_issue = "Delivery Issues"


    st.markdown(f"""
    - ⭐ The overall average review score is **{average_review:.2f} / 5**.
    - ⚠️ **{low_rating_count:,}** reviews received a score of 1 or 2.
    - 💬 **{comment_percentage:.2f}%** of low-rating reviews contain comments.
    - 📦 **{product_issue_count:,}** comments mention product-related issues.
    - 🚚 **{delivery_issue_count:,}** comments mention delivery-related issues.
    - 🎯 **{main_issue}** is the larger complaint theme based on keyword analysis.
    """)


# =========================================================
# DELIVERY PERFORMANCE
# =========================================================

elif page == "🚚 Delivery Performance":

    st.title("🚚 Delivery Performance")

    st.write(
        "Analysis of delivery timing and late-delivery patterns."
    )

    st.divider()


    # -----------------------------------------------------
    # PREPARE DELIVERY DATA
    # -----------------------------------------------------

    delivery_data = orders.copy()

    delivery_data[
        "order_delivered_customer_date"
    ] = pd.to_datetime(
        delivery_data[
            "order_delivered_customer_date"
        ],
        errors="coerce"
    )

    delivery_data[
        "order_estimated_delivery_date"
    ] = pd.to_datetime(
        delivery_data[
            "order_estimated_delivery_date"
        ],
        errors="coerce"
    )


    delivery_data[
        "delivery_days_difference"
    ] = (
        delivery_data[
            "order_delivered_customer_date"
        ]
        -
        delivery_data[
            "order_estimated_delivery_date"
        ]
    ).dt.days


    # -----------------------------------------------------
    # DELIVERY STATUS
    # -----------------------------------------------------

    def delivery_status(x):

        if pd.isna(x):
            return "Unknown"

        elif x < 0:
            return "Early"

        elif x == 0:
            return "On Time"

        else:
            return "Late"


    delivery_data[
        "delivery_status"
    ] = (
        delivery_data[
            "delivery_days_difference"
        ]
        .apply(delivery_status)
    )


    delivery_counts = (
        delivery_data[
            "delivery_status"
        ]
        .value_counts()
    )


    # -----------------------------------------------------
    # DELIVERY STATUS
    # -----------------------------------------------------

    st.header("🚚 Delivery Status")

    st.bar_chart(
        delivery_counts,
        use_container_width=True
    )

    st.dataframe(
        delivery_counts.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # LATE DELIVERY BY STATE
    # -----------------------------------------------------

    st.header(
        "🌎 Top States by Late Delivery Rate"
    )

    delivery_state = (
        delivery_data
        .merge(
            customers[
                ["customer_id", "customer_state"]
            ],
            on="customer_id",
            how="left"
        )
    )


    state_late_rate = (
        delivery_state
        .groupby("customer_state")[
            "delivery_status"
        ]
        .apply(
            lambda x:
                (
                    x == "Late"
                ).mean() * 100
        )
        .sort_values(
            ascending=False
        )
        .head(10)
    )


    st.bar_chart(
        state_late_rate,
        use_container_width=True
    )

    st.dataframe(
        state_late_rate.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # -----------------------------------------------------
    # DELIVERY INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Delivery Insights")

    late_orders = (
        delivery_data[
            "delivery_status"
        ] == "Late"
    ).sum()

    st.markdown(f"""
    - 🚚 **{late_orders:,}** orders were classified as late based on the available delivery dates.
    - 📍 State-level late-delivery rates help identify locations requiring logistics attention.
    - ⏱️ Reducing late deliveries can improve the overall customer experience.
    - ⭐ Delivery performance can have a direct relationship with customer satisfaction.
    """)


# =========================================================
# SELLER PERFORMANCE
# =========================================================

elif page == "🏪 Seller Performance":

    st.title("🏪 Seller Performance")

    st.write(
        "Analysis of seller revenue, order volume "
        "and average selling value."
    )

    st.divider()


    # -----------------------------------------------------
    # SELLER REVENUE
    # -----------------------------------------------------

    seller_revenue = (
        order_items
        .groupby("seller_id")["price"]
        .agg(
            order_volume="count",
            revenue="sum",
            avg_order_value="mean"
        )
        .sort_values(
            "revenue",
            ascending=False
        )
        .head(10)
    )


    st.header(
        "🏆 Top 10 Sellers by Revenue"
    )

    st.dataframe(
        seller_revenue,
        use_container_width=True
    )

    st.divider()


    # -----------------------------------------------------
    # SELLER LOCATION
    # -----------------------------------------------------

    seller_location = (
        seller_revenue
        .reset_index()
        .merge(
            sellers[
                [
                    "seller_id",
                    "seller_city",
                    "seller_state"
                ]
            ],
            on="seller_id",
            how="left"
        )
    )


    st.header(
        "📍 Top Sellers with Location"
    )

    st.dataframe(
        seller_location,
        use_container_width=True
    )

    st.divider()


    # -----------------------------------------------------
    # SELLER INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Seller Insights")

    top_seller = (
        seller_revenue
        .reset_index()
        .iloc[0]
    )

    st.markdown(f"""
    - 🏆 The highest-revenue seller generated approximately **R$ {top_seller["revenue"]:,.2f}** in product sales.
    - 📦 Seller performance differs in both order volume and average selling value.
    - 💰 High order volume does not always mean the highest average order value.
    - 🎯 Seller-level monitoring can help identify strong performers and improvement opportunities.
    """)


# =========================================================
# PRODUCT ANALYSIS
# =========================================================

elif page == "📦 Product Analysis":

    st.title("📦 Product Performance Analysis")

    st.write(
        "Analysis of products generating the highest "
        "marketplace revenue."
    )

    st.divider()


    # -----------------------------------------------------
    # PRODUCT REVENUE
    # -----------------------------------------------------

    product_revenue = (
        order_items
        .groupby("product_id")["price"]
        .agg(
            order_volume="count",
            revenue="sum",
            avg_price="mean"
        )
        .sort_values(
            "revenue",
            ascending=False
        )
        .head(10)
    )


    # -----------------------------------------------------
    # ADD PRODUCT CATEGORY
    # -----------------------------------------------------

    product_revenue = (
        product_revenue
        .reset_index()
        .merge(
            products[
                [
                    "product_id",
                    "product_category_name"
                ]
            ],
            on="product_id",
            how="left"
        )
    )


    # -----------------------------------------------------
    # ADD ENGLISH TRANSLATION
    # -----------------------------------------------------

    product_revenue = (
        product_revenue
        .merge(
            product_translation,
            on="product_category_name",
            how="left"
        )
    )


    # -----------------------------------------------------
    # RENAME CATEGORY
    # -----------------------------------------------------

    product_revenue = (
        product_revenue.rename(
            columns={
                "product_category_name_english":
                    "product_category"
            }
        )
    )


    # -----------------------------------------------------
    # TOP PRODUCTS
    # -----------------------------------------------------

    st.header(
        "🏆 Top 10 Products by Revenue"
    )

    st.dataframe(
        product_revenue,
        use_container_width=True
    )

    st.divider()


    # -----------------------------------------------------
    # PRODUCT INSIGHTS
    # -----------------------------------------------------

    st.header("📌 Product Insights")

    top_product = (
        product_revenue.iloc[0]
    )

    st.markdown(f"""
    - 🏆 The highest-revenue product generated approximately **R$ {top_product["revenue"]:,.2f}**.
    - 📦 Product revenue can be driven by either strong order volume or higher average selling price.
    - 🛍️ Top-performing products deserve closer inventory and marketing attention.
    - 📊 Category-level analysis can help identify the strongest product segments.
    """)


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Cart2Insights | E-Commerce Performance Analysis"
)
