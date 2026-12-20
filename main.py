
# ==========================================
# RETAIL SALES DATA ANALYSIS
# ==========================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# 2. PROJECT INTRODUCTION

print("=" * 50)
print("       RETAIL SALES DATA ANALYSIS")
print("=" * 50)


# 3. DATASET LOADING

df = pd.read_csv(
    "data/raw/superstore.csv",
    encoding="cp1252"
)

print("\nDataset loaded successfully!")


# 4. INITIAL DATA EXPLORATION

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()


# 5. DATA QUALITY ANALYSIS

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nMissing Value Percentage:")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage[missing_percentage > 0])


# 6. DATA PREPARATION

# Convert date columns into datetime format

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="mixed",
    dayfirst=False
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="mixed",
    dayfirst=False
)

print("\nUpdated Date Types:")
print(df[["Order Date", "Ship Date"]].dtypes)

print("\nOrder Date Range:")
print("Earliest:", df["Order Date"].min())
print("Latest:", df["Order Date"].max())

print("\nSample Converted Dates:")
print(df[["Order Date", "Ship Date"]].head(10))

print("\nMissing Postal Codes by Country:")
print(
    df[df["Postal Code"].isnull()]
    ["Country"]
    .value_counts()
    .head(10)
)

# ==========================================
# 7. DESCRIPTIVE STATISTICS
# ==========================================

print("\nNumerical Column Statistics:")
print(
    df[["Sales", "Quantity", "Discount", "Profit", "Shipping Cost"]]
    .describe()
)

categorical_columns = [
    "Segment",
    "Category",
    "Sub-Category",
    "Ship Mode",
    "Region",
    "Market"
]

print("\nUnique Values in Categorical Columns:")

for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].unique())


# ==========================================
# 8. CATEGORICAL DISTRIBUTION ANALYSIS
# ==========================================

print("\nCustomer Segment Distribution:")
print(df["Segment"].value_counts())

print("\nProduct Category Distribution:")
print(df["Category"].value_counts())

print("\nShipping Mode Distribution:")
print(df["Ship Mode"].value_counts())

print("\nRegional Distribution:")
print(df["Region"].value_counts())

print("\nMarket Distribution:")
print(df["Market"].value_counts())


# ==========================================
# 9. OVERALL BUSINESS PERFORMANCE
# ==========================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

average_sales = df["Sales"].mean()
average_profit = df["Profit"].mean()

profit_margin = (total_profit / total_sales) * 100

print("\nOverall Business Performance:")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Average Sales:", round(average_sales, 2))
print("Average Profit:", round(average_profit, 2))
print("Overall Profit Margin:", round(profit_margin, 2), "%")


# ==========================================
# 10. CATEGORY AND PRODUCT ANALYSIS
# ==========================================

category_sales = df.groupby("Category")["Sales"].sum()

category_profit = df.groupby("Category")["Profit"].sum()

print("\nSales by Product Category:")
print(category_sales.sort_values(ascending=False).round(2))

print("\nProfit by Product Category:")
print(category_profit.sort_values(ascending=False).round(2))

category_performance = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

category_performance["Profit Margin (%)"] = (
    category_performance["Profit"] /
    category_performance["Sales"]
) * 100

print("\nCategory-wise Business Performance:")
print(category_performance.round(2))


# Sub-category analysis

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

print("\nSales by Sub-Category:")
print(subcategory_sales.sort_values(ascending=False).round(2))

print("\nProfit by Sub-Category:")
print(subcategory_profit.sort_values(ascending=False).round(2))


# Tables sub-category investigation

table_analysis = df[df["Sub-Category"] == "Tables"]

print("\nTables Sub-Category Analysis:")
print("Total Sales:", round(table_analysis["Sales"].sum(), 2))
print("Total Profit:", round(table_analysis["Profit"].sum(), 2))
print(
    "Average Discount:",
    round(table_analysis["Discount"].mean() * 100, 2),
    "%"
)
print("Number of Records:", len(table_analysis))

print("\nTables Profit by Discount Level:")
print(
    table_analysis.groupby("Discount")["Profit"]
    .agg(["count", "sum", "mean"])
    .round(2)
)


# ==========================================
# 11. CUSTOMER SEGMENT ANALYSIS
# ==========================================

segment_performance = df.groupby("Segment").agg({
    "Sales": "sum",
    "Profit": "sum"
})

segment_performance["Profit Margin (%)"] = (
    segment_performance["Profit"] /
    segment_performance["Sales"]
) * 100

print("\nCustomer Segment Performance:")
print(segment_performance.round(2))


# ==========================================
# 12. REGIONAL BUSINESS ANALYSIS
# ==========================================

region_performance = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum"
})

region_performance["Profit Margin (%)"] = (
    region_performance["Profit"] /
    region_performance["Sales"]
) * 100

print("\nRegional Business Performance:")
print(
    region_performance.sort_values(
        by="Sales",
        ascending=False
    ).round(2)
)

# ==========================================
# 13. DISCOUNT ANALYSIS
# ==========================================

discount_bands = pd.cut(
    df["Discount"],
    bins=[-0.001, 0, 0.2, 0.3, 1],
    labels=["No Discount", "1-20%", "21-30%", "Above 30%"]
)

discount_comparison = df.pivot_table(
    index="Sub-Category",
    columns=discount_bands,
    values="Profit",
    aggfunc="sum",
    observed=True
)

print("\nProfit by Sub-Category and Discount Range:")
print(discount_comparison.round(2))


# ==========================================
# 14. SHIPPING ANALYSIS
# ==========================================

shipping_analysis = df.groupby("Ship Mode").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order ID": "count",
    "Shipping Cost": "mean"
})

shipping_analysis["Profit Margin"] = (
    shipping_analysis["Profit"] /
    shipping_analysis["Sales"]
) * 100

print("\nShipping Mode Analysis:")
print(shipping_analysis.round(2))


# ==========================================
# 15. TIME-BASED ANALYSIS
# ==========================================

# Yearly analysis

df["Year"] = df["Order Date"].dt.year

yearly_analysis = df.groupby("Year").agg({
    "Sales": "sum",
    "Profit": "sum"
})

yearly_analysis["Profit Margin"] = (
    yearly_analysis["Profit"] /
    yearly_analysis["Sales"]
) * 100

print("\nYearly Sales and Profit:")
print(yearly_analysis.round(2))


# Monthly analysis

df["Month"] = df["Order Date"].dt.month

monthly_analysis = df.groupby("Month").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\nMonthly Sales and Profit:")
print(monthly_analysis.round(2))


# ==========================================
# 16. CUSTOMER ANALYSIS
# ==========================================

customer_analysis = df.groupby("Customer Name").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order ID": "count"
})

top_customers = customer_analysis.sort_values(
    by="Sales",
    ascending=False
).head(10)

print("\nTop 10 Customers by Sales:")
print(top_customers.round(2))


top_profit_customers = customer_analysis.sort_values(
    by="Profit",
    ascending=False
).head(10)

print("\nTop 10 Customers by Profit:")
print(top_profit_customers.round(2))

# ==========================================
# 17. DATA VISUALIZATIONS
# ==========================================


# 1. Monthly Sales Trend

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_analysis.index,
    monthly_analysis["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend (2011–2014)")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/monthly_sales_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 2. Monthly Profit Trend

plt.figure(figsize=(10, 5))

plt.bar(
    monthly_analysis.index,
    monthly_analysis["Profit"]
)

plt.title("Monthly Profit Trend (2011–2014)")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(range(1, 13))
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/monthly_profit_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 3. Yearly Sales and Profit Trend

plt.figure(figsize=(10, 5))

plt.plot(
    yearly_analysis.index,
    yearly_analysis["Sales"],
    marker="o",
    label="Sales"
)

plt.plot(
    yearly_analysis.index,
    yearly_analysis["Profit"],
    marker="o",
    label="Profit"
)

plt.title("Yearly Sales and Profit Trend")
plt.xlabel("Year")
plt.ylabel("Amount")
plt.xticks(yearly_analysis.index)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/yearly_sales_profit_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 4. Sales by Category

plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/sales_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 5. Profit by Category

plt.figure(figsize=(8, 5))

category_profit.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/profit_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 6. Profit by Sub-Category

plt.figure(figsize=(10, 6))

subcategory_profit.sort_values().plot(kind="barh")

plt.title("Profit by Sub-Category")
plt.xlabel("Total Profit")
plt.ylabel("Sub-Category")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/profit_by_subcategory.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 7. Sales by Region

plt.figure(figsize=(10, 6))

region_performance["Sales"].sort_values(
    ascending=False
).plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/sales_by_region.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 8. Discount vs Profit

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.3
)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisations/discount_vs_profit.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nAll 8 visualizations saved successfully!")

# ==========================================
# 18. EXPORT PROCESSED DATASET
# ==========================================

df.to_csv(
    "data/processed/superstore_processed.csv",
    index=False
)

print("\nProcessed dataset saved successfully!")


# ==========================================
# 19. PROCESSED DATASET VERIFICATION
# ==========================================

processed_df = pd.read_csv(
    "data/processed/superstore_processed.csv"
)

print("\nProcessed Dataset Verification:")

print("\nDataset Shape:")
print(processed_df.shape)

print("\nColumn Names:")
print(processed_df.columns.tolist())

print("\nFirst Five Rows:")
print(processed_df.head())

print("\nData Types:")
print(processed_df.dtypes)

print("\nMissing Values:")
print(processed_df.isnull().sum())

print("\nDuplicate Rows:")
print(processed_df.duplicated().sum())

print("\nProject execution completed successfully!")
