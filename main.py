
import pandas as pd

# ==========================================
# 1. LOAD THE SALES DATASET
# ==========================================

df = pd.read_csv("data/sales.csv")

print("========== SALES DATASET ==========")

# Display first five records
print("\nFirst five records:")
print(df.head())

# Display dataset shape
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns)

# Display dataset information
print("\nDataset information:")
df.info()

# Display statistical summary
print("\nStatistical summary:")
print(df.describe())


# ==========================================
# 2. DATA QUALITY CHECKING
# ==========================================

print("\n========== DATA QUALITY CHECK ==========")

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Check data types
print("\nData types:")
print(df.dtypes)


# ==========================================
# 3. DATA PREPROCESSING
# ==========================================

# Convert Order_Date from string to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Extract month number and month name
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.month_name()

print("\n========== PREPROCESSED DATA ==========")
print(df.head())


# ==========================================
# 4. OVERALL SALES ANALYSIS
# ==========================================

print("\n========== OVERALL SALES ANALYSIS ==========")

# Calculate total revenue
total_sales = df["Sales"].sum()
print("\nTotal Revenue: ₹", round(total_sales, 2))

# Calculate total number of orders
total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

# Calculate average order value
average_order_value = total_sales / total_orders
print("Average Order Value: ₹", round(average_order_value, 2))

# Calculate total quantity sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)


# ==========================================
# 5. PRODUCT PERFORMANCE ANALYSIS
# ==========================================

print("\n========== PRODUCT PERFORMANCE ==========")

# Calculate sales for each product
product_sales = df.groupby("Product")["Sales"].sum()

print("\nSales by Product:")
print(product_sales.sort_values(ascending=False))

# Find the best-performing product
best_product = product_sales.idxmax()

print("\nBest Performing Product:", best_product)

# Find the lowest-performing product
lowest_product = product_sales.idxmin()

print("Lowest Performing Product:", lowest_product)


# ==========================================
# 6. CATEGORY-WISE SALES ANALYSIS
# ==========================================

print("\n========== CATEGORY-WISE SALES ==========")

category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(category_sales.sort_values(ascending=False))

best_category = category_sales.idxmax()

print("\nBest Performing Category:", best_category)


# ==========================================
# 7. CITY-WISE SALES ANALYSIS
# ==========================================

print("\n========== CITY-WISE SALES ==========")

city_sales = df.groupby("City")["Sales"].sum()

print("\nSales by City:")
print(city_sales.sort_values(ascending=False))

best_city = city_sales.idxmax()

print("\nHighest Revenue City:", best_city)


# ==========================================
# 8. REGION-WISE SALES ANALYSIS
# ==========================================

print("\n========== REGION-WISE SALES ==========")

region_sales = df.groupby("Region")["Sales"].sum()

print("\nSales by Region:")
print(region_sales.sort_values(ascending=False))


# ==========================================
# 9. MONTHLY SALES ANALYSIS
# ==========================================

print("\n========== MONTHLY SALES ==========")

monthly_sales = df.groupby("Month_Name")["Sales"].sum()

# Arrange months in calendar order
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

print("\nMonthly Revenue:")
print(monthly_sales)

best_month = monthly_sales.idxmax()

print("\nBest Sales Month:", best_month)


# ==========================================
# 10. PAYMENT MODE ANALYSIS
# ==========================================

print("\n========== PAYMENT MODE ANALYSIS ==========")

payment_sales = df.groupby("Payment_Mode")["Sales"].sum()

print("\nSales by Payment Mode:")
print(payment_sales.sort_values(ascending=False))


# ==========================================
# 11. CUSTOMER ANALYSIS
# ==========================================

print("\n========== CUSTOMER ANALYSIS ==========")

customer_sales = df.groupby("Customer_Type")["Sales"].sum()

print("\nSales by Customer Type:")
print(customer_sales)

customer_orders = df.groupby("Customer_Type")["Order_ID"].nunique()

print("\nOrders by Customer Type:")
print(customer_orders)


# ==========================================
# 12. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SALES SUMMARY ==========")

print("Total Revenue: ₹", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Average Order Value: ₹", round(average_order_value, 2))
print("Total Quantity Sold:", total_quantity)
print("Best Product:", best_product)
print("Best Category:", best_category)
print("Best City:", best_city)
print("Best Sales Month:", best_month)

print("\nSales Data Analysis Completed Successfully!")
