import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales & Revenue Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")
st.markdown("### Interactive Business Intelligence Dashboard")

st.sidebar.header("Upload Sales Data")

uploaded_file = st.sidebar.file_uploader(
    "Choose CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Using Sample Dataset")

    data = {
        "Order_ID":[1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,
                    1011,1012,1013,1014,1015,1016,1017,1018,1019,1020],

        "Product":[
            "Laptop","Keyboard","Mouse","Monitor","Printer",
            "Laptop","Keyboard","Mouse","Monitor","Printer",
            "Laptop","Keyboard","Mouse","Monitor","Printer",
            "Laptop","Keyboard","Mouse","Monitor","Printer"
        ],

        "Category":[
            "Electronics","Accessories","Accessories","Electronics","Electronics",
            "Electronics","Accessories","Accessories","Electronics","Electronics",
            "Electronics","Accessories","Accessories","Electronics","Electronics",
            "Electronics","Accessories","Accessories","Electronics","Electronics"
        ],

        "Region":[
            "North","South","East","West","North",
            "South","East","West","North","South",
            "East","West","North","South","East",
            "West","North","South","East","West"
        ],

        "Month":[
            "January","January","January","February","February",
            "March","March","April","April","May",
            "May","June","June","July","July",
            "August","September","October","November","December"
        ],

        "Sales":[
            55000,2500,1800,18000,12000,
            62000,2800,1900,20000,14000,
            71000,3200,1700,24000,15000,
            76000,3100,2200,26000,18000
        ],

        "Profit":[
            12000,500,300,3500,2500,
            15000,650,350,4500,3200,
            18000,700,400,5200,3500,
            20000,650,450,5800,4200
        ]
    }

    df = pd.DataFrame(data)

st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

month = st.sidebar.multiselect(
    "Select Month",
    options=df["Month"].unique(),
    default=df["Month"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Month"].isin(month))
]

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df.shape[0]
avg_sales = filtered_df["Sales"].mean()

col1,col2,col3,col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
col2.metric("📈 Total Profit", f"₹{total_profit:,.0f}")
col3.metric("📦 Orders", total_orders)
col4.metric("📊 Avg Sale", f"₹{avg_sales:,.0f}")

st.markdown("---")

sales_month = filtered_df.groupby("Month",as_index=False)["Sales"].sum()

fig1 = px.bar(
    sales_month,
    x="Month",
    y="Sales",
    title="Monthly Sales"
)

st.plotly_chart(fig1,use_container_width=True)

category_sales = filtered_df.groupby("Category",as_index=False)["Sales"].sum()

fig2 = px.pie(
    category_sales,
    names="Category",
    values="Sales",
    title="Sales by Category"
)

st.plotly_chart(fig2,use_container_width=True)
st.markdown("---")

# -------------------------------
# Sales by Region
# -------------------------------

region_sales = (
    filtered_df.groupby("Region", as_index=False)["Sales"]
    .sum()
    .sort_values(by="Sales", ascending=False)
)

fig3 = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    title="Sales by Region"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# Top Products
# -------------------------------

product_sales = (
    filtered_df.groupby("Product", as_index=False)["Sales"]
    .sum()
    .sort_values(by="Sales", ascending=False)
)

fig4 = px.bar(
    product_sales,
    x="Product",
    y="Sales",
    color="Sales",
    title="Top Selling Products"
)

st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

# -------------------------------
# Data Table
# -------------------------------

st.subheader("Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# -------------------------------
# Download Button
# -------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)

st.markdown("---")

# -------------------------------
# Insights
# -------------------------------

highest_region = region_sales.iloc[0]["Region"]
highest_sales = region_sales.iloc[0]["Sales"]

highest_product = product_sales.iloc[0]["Product"]
highest_product_sales = product_sales.iloc[0]["Sales"]

col1, col2 = st.columns(2)

with col1:
    st.success(
        f"""
### 🏆 Best Performing Region

**{highest_region}**

Sales: **₹{highest_sales:,.0f}**
"""
    )

with col2:
    st.success(
        f"""
### ⭐ Top Selling Product

**{highest_product}**

Sales: **₹{highest_product_sales:,.0f}**
"""
    )

st.markdown("---")

st.caption("© 2026 Sales & Revenue Analysis Dashboard | Built with Streamlit, Pandas & Plotly")
# ===============================
# SALES BY REGION
# ===============================

st.markdown("## 🌍 Sales by Region")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    text_auto=True
)

st.plotly_chart(fig_region, use_container_width=True)

# ===============================
# PROFIT BY CATEGORY
# ===============================

st.markdown("## 💰 Profit by Category")

profit_category = (
    filtered_df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig_profit = px.bar(
    profit_category,
    x="Category",
    y="Profit",
    color="Category",
    text_auto=True
)

st.plotly_chart(fig_profit, use_container_width=True)

# ===============================
# TOP PRODUCTS
# ===============================

st.markdown("## 🏆 Top Products")

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

fig_product = px.bar(
    top_products,
    x="Product",
    y="Sales",
    color="Sales",
    text_auto=True
)

st.plotly_chart(fig_product, use_container_width=True)

# ===============================
# DATA TABLE
# ===============================

st.markdown("## 📄 Sales Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ===============================
# DOWNLOAD CSV
# ===============================

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Data",
    csv,
    "Sales_Report.csv",
    "text/csv"
)

# ===============================
# SUMMARY
# ===============================

st.markdown("---")

left,right = st.columns(2)

with left:

    st.success(f"""
### 📈 Dashboard Summary

✔ Total Orders : **{total_orders}**

✔ Total Sales : **₹{total_sales:,.0f}**

✔ Total Profit : **₹{total_profit:,.0f}**

✔ Average Sale : **₹{avg_sales:,.0f}**
""")

with right:

    best_region = region_sales.sort_values(
        by="Sales",
        ascending=False
    ).iloc[0]

    best_product = top_products.iloc[0]

    st.info(f"""
### ⭐ Best Performance

🏆 Region :

**{best_region['Region']}**

Sales : **₹{best_region['Sales']:,.0f}**

---------------------

🏅 Product :

**{best_product['Product']}**

Sales : **₹{best_product['Sales']:,.0f}**
""")

st.markdown("---")

st.markdown(
"""
<center>

### 📊 Sales & Revenue Analysis Dashboard

Built using **Python | Streamlit | Pandas | Plotly**

</center>
""",
unsafe_allow_html=True
)