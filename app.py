
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. CUSTOM DASHBOARD STYLING
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F7FB;
}

h1 {
    color: #17365D;
    font-weight: 800;
}

h2, h3 {
    color: #23466D;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5F0;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

[data-testid="stMetricLabel"] {
    color: #52677F;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #17365D;
    font-weight: 700;
    font-size: 1.45rem;
    white-space: nowrap;
}

[data-testid="stDataFrame"] {
    border: 1px solid #DCE5F0;
    border-radius: 10px;
}

hr {
    border-color: #DCE5F0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. DASHBOARD TITLE
# ==========================================

st.title("📊 Sales Performance Dashboard")

st.caption(
    "Business Intelligence | Revenue Analytics | Performance Monitoring"
)


# ==========================================
# 4. LOAD THE DATASET
# ==========================================

df = pd.read_csv("data/sales.csv")

# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("🔎 Dashboard Filters")

# Category filter
categories = ["All"] + sorted(
    df["Category"].unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

# City filter
cities = ["All"] + sorted(
    df["City"].unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

# Product filter
products = ["All"] + sorted(
    df["Product"].unique().tolist()
)

selected_product = st.sidebar.selectbox(
    "Select Product",
    products
)

# Date filters
start_date = st.sidebar.date_input(
    "Start Date",
    df["Order_Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Order_Date"].max().date()
)


# ==========================================
# 6. FILTER THE DATASET
# ==========================================

filtered_df = df.copy()

# Apply category filter
if selected_category != "All":

    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# Apply city filter
if selected_city != "All":

    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

# Apply product filter
if selected_product != "All":

    filtered_df = filtered_df[
        filtered_df["Product"] == selected_product
    ]

# Apply date filter
filtered_df = filtered_df[
    (filtered_df["Order_Date"].dt.date >= start_date) &
    (filtered_df["Order_Date"].dt.date <= end_date)
]


# ==========================================
# 7. CHECK FILTERED DATA
# ==========================================

if start_date > end_date:

    st.error("Start date cannot be after end date.")

elif filtered_df.empty:

    st.warning(
        "No sales records found for the selected filters. "
        "Please change your filter selections."
    )

else:

    # Create a separate copy for analysis
    filtered_df = filtered_df.copy()

    # Extract month
    filtered_df["Month"] = (
        filtered_df["Order_Date"].dt.month
    )


    # ==========================================
    # 8. KPI CALCULATIONS
    # ==========================================

    total_revenue = filtered_df["Sales"].sum()

    total_orders = filtered_df["Order_ID"].nunique()

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    total_quantity = filtered_df["Quantity"].sum()


    # ==========================================
    # 9. DISPLAY KPI CARDS
    # ==========================================

    st.subheader("📌 Sales Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Revenue",
            f"₹{total_revenue:,.2f}"
        )

    with col2:
        st.metric(
            "Total Orders",
            total_orders
        )

    with col3:
        st.metric(
            "Average Order Value",
            f"₹{average_order_value:,.2f}"
        )

    with col4:
        st.metric(
            "Quantity Sold",
            total_quantity
        )


    # ==========================================
    # 10. SALES PERFORMANCE ANALYSIS
    # ==========================================

    st.divider()

    st.header("📈 Sales Performance Analysis")

    chart1, chart2 = st.columns(2)


    # ==========================================
    # 11. MONTHLY REVENUE TREND
    # ==========================================

    with chart1:

        st.subheader("Monthly Revenue Trend")

        monthly_sales = (
            filtered_df.groupby("Month")["Sales"]
            .sum()
            .sort_index()
        )

        fig1, ax1 = plt.subplots()

        fig1.set_size_inches(7, 4)

        fig1.patch.set_facecolor("#FFFFFF")
        ax1.set_facecolor("#FFFFFF")

        ax1.plot(
            monthly_sales.index,
            monthly_sales.values,
            marker="o",
            linewidth=2
        )

        ax1.set_xlabel("Month")
        ax1.set_ylabel("Revenue (₹)")
        ax1.set_title("Monthly Sales Trend")

        ax1.set_xticks(range(1, 13))

        ax1.grid(True, alpha=0.3)

        ax1.spines["top"].set_visible(False)
        ax1.spines["right"].set_visible(False)

        fig1.tight_layout()

        st.pyplot(fig1)

        plt.close(fig1)


    # ==========================================
    # 12. PRODUCT-WISE REVENUE
    # ==========================================

    with chart2:

        st.subheader("Product-wise Revenue")

        product_sales = (
            filtered_df.groupby("Product")["Sales"]
            .sum()
            .sort_values()
        )

        fig2, ax2 = plt.subplots()

        fig2.set_size_inches(7, 4)

        fig2.patch.set_facecolor("#FFFFFF")
        ax2.set_facecolor("#FFFFFF")

        ax2.barh(
            product_sales.index,
            product_sales.values
        )

        ax2.set_xlabel("Revenue (₹)")
        ax2.set_ylabel("Product")
        ax2.set_title("Revenue by Product")

        ax2.spines["top"].set_visible(False)
        ax2.spines["right"].set_visible(False)

        fig2.tight_layout()

        st.pyplot(fig2)

        plt.close(fig2)


    # ==========================================
    # 13. CATEGORY-WISE REVENUE
    # ==========================================

    st.divider()

    st.subheader("📦 Category-wise Revenue")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    fig3, ax3 = plt.subplots()

    fig3.set_size_inches(9, 4)

    fig3.patch.set_facecolor("#FFFFFF")
    ax3.set_facecolor("#FFFFFF")

    ax3.bar(
        category_sales.index,
        category_sales.values
    )

    ax3.set_xlabel("Category")
    ax3.set_ylabel("Revenue (₹)")
    ax3.set_title("Revenue by Category")

    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)

    fig3.tight_layout()

    st.pyplot(fig3)

    plt.close(fig3)


    # ==========================================
    # 14. CITY-WISE REVENUE
    # ==========================================

    st.divider()

    st.subheader("🏙️ City-wise Revenue")

    city_sales = (
        filtered_df.groupby("City")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )

    fig4, ax4 = plt.subplots()

    fig4.set_size_inches(9, 5)

    fig4.patch.set_facecolor("#FFFFFF")
    ax4.set_facecolor("#FFFFFF")

    ax4.barh(
        city_sales.index,
        city_sales.values
    )

    ax4.set_xlabel("Revenue (₹)")
    ax4.set_ylabel("City")
    ax4.set_title("Top 10 Cities by Revenue")

    ax4.spines["top"].set_visible(False)
    ax4.spines["right"].set_visible(False)

    fig4.tight_layout()

    st.pyplot(fig4)

    plt.close(fig4)


    # ==========================================
    # 15. PAYMENT MODE ANALYSIS
    # ==========================================

    st.divider()

    st.subheader("💳 Payment Mode Analysis")

    payment_sales = (
        filtered_df.groupby("Payment_Mode")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    fig5, ax5 = plt.subplots()

    fig5.set_size_inches(7, 5)

    fig5.patch.set_facecolor("#FFFFFF")
    ax5.set_facecolor("#FFFFFF")

    ax5.pie(
        payment_sales.values,
        labels=payment_sales.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax5.set_title("Revenue Distribution by Payment Mode")

    fig5.tight_layout()

    st.pyplot(fig5)

    plt.close(fig5)


    # ==========================================
    # 16. AUTOMATIC BUSINESS INSIGHTS
    # ==========================================

    st.divider()

    st.header("💡 Business Insights")

    # Best product
    product_insights = (
        filtered_df.groupby("Product")["Sales"].sum()
    )

    best_product = product_insights.idxmax()
    best_product_sales = product_insights.max()

    # Best category
    category_insights = (
        filtered_df.groupby("Category")["Sales"].sum()
    )

    best_category = category_insights.idxmax()
    best_category_sales = category_insights.max()

    # Best city
    city_insights = (
        filtered_df.groupby("City")["Sales"].sum()
    )

    best_city = city_insights.idxmax()
    best_city_sales = city_insights.max()

    # Best month
    month_insights = (
        filtered_df.groupby("Month")["Sales"].sum()
    )

    best_month = month_insights.idxmax()

    month_names = {
        1: "January",
        2: "February",
        3: "March",
        4: "April",
        5: "May",
        6: "June",
        7: "July",
        8: "August",
        9: "September",
        10: "October",
        11: "November",
        12: "December"
    }

    best_month_name = month_names[best_month]

    # Display insights
    insight1, insight2 = st.columns(2)

    with insight1:

        st.success(
            f"🏆 Best Product: {best_product} "
            f"(₹{best_product_sales:,.2f})"
        )

        st.info(
            f"📦 Best Category: {best_category} "
            f"(₹{best_category_sales:,.2f})"
        )

    with insight2:

        st.success(
            f"🏙️ Highest Revenue City: {best_city} "
            f"(₹{best_city_sales:,.2f})"
        )

        st.info(
            f"📅 Best Sales Month: {best_month_name}"
        )


    # ==========================================
    # 17. FILTERED SALES RECORDS
    # ==========================================

    st.divider()

    st.header("📋 Filtered Sales Records")

    st.write(
        f"Showing {len(filtered_df)} matching transactions."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# ==========================================
# 18. FOOTER
# ==========================================

st.divider()

st.caption(
    "Sales Performance Dashboard | "
    "Built using Python, Pandas, Matplotlib and Streamlit | "
    "Dataset contains synthetic sample transactions."
)
