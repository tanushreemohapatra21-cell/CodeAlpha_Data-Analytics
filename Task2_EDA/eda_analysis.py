import pandas as pd
from pathlib import Path

# Locate the dataset inside the data folder
data_folder = Path("data")
files = list(data_folder.glob("*.xls")) + list(data_folder.glob("*.xlsx")) + list(data_folder.glob("*.csv"))

if not files:
    raise FileNotFoundError("No Excel or CSV dataset found inside the data folder.")

file_path = files[0]

# Load the dataset
if file_path.suffix.lower() == ".csv":
    df = pd.read_csv(file_path)
else:
    df = pd.read_excel(file_path)

print("DATASET INSPECTION")
print("-" * 40)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())


print("\n--- DATA TYPE ANALYSIS ---")

print("\nNumeric columns:")
print(df.select_dtypes(include="number").columns.tolist())

print("\nText columns:")
print(df.select_dtypes(include="object").columns.tolist())

print("\nStatistical summary:")
print(df.describe())


print("\n--- SALES AND PROFIT BY CATEGORY ---")

category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)


print("\n--- SALES AND PROFIT BY REGION ---")

region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(region_analysis)

print("\nRegion with highest sales:")
print(region_analysis["Total_Sales"].idxmax())

print("\nRegion with highest profit:")
print(region_analysis["Total_Profit"].idxmax())


print("\n--- PROFIT BY SUB-CATEGORY ---")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()
subcategory_profit = subcategory_profit.sort_values(ascending=False)

print(subcategory_profit)

print("\nHighest profit sub-category:")
print(subcategory_profit.idxmax())

print("\nLowest profit sub-category:")
print(subcategory_profit.idxmin())


print("\n--- DISCOUNT AND PROFIT ANALYSIS ---")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
)

print(discount_analysis)

print("\nAverage profit at each discount level:")
print(df.groupby("Discount")["Profit"].mean())


print("\n--- SALES TREND OVER TIME ---")

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year-Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

print("\nMonth with highest sales:")
print(monthly_sales.idxmax())

print("\nMonth with lowest sales:")
print(monthly_sales.idxmin())


print("\n--- CUSTOMER SEGMENT ANALYSIS ---")

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
)

print(segment_analysis)

print("\nSegment with highest sales:")
print(segment_analysis["Total_Sales"].idxmax())

print("\nSegment with highest profit:")
print(segment_analysis["Total_Profit"].idxmax())

import matplotlib.pyplot as plt

print("\n--- CREATING SALES CHART ---")

category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar", title="Total Sales by Product Category")

plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

print("Chart saved as sales_by_category.png")

print("\n--- CREATING PROFIT CHART ---")

category_profit = df.groupby("Category")["Profit"].sum()

category_profit.plot(
    kind="bar",
    title="Total Profit by Product Category"
)

plt.xlabel("Product Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()

print("Chart saved as profit_by_category.png")

print("\n--- CREATING MONTHLY SALES TREND CHART ---")

monthly_sales_chart = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

monthly_sales_chart.index = monthly_sales_chart.index.astype(str)

monthly_sales_chart.plot(
    kind="line",
    figsize=(12, 6),
    title="Monthly Sales Trend"
)

plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

print("Chart saved as monthly_sales_trend.png")


print("\n--- OUTLIER DETECTION ---")

columns_to_check = ["Sales", "Profit", "Quantity", "Discount"]

for column in columns_to_check:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Potential outliers:", len(outliers))

print("\n--- HYPOTHESIS TESTING ---")

correlation = df["Discount"].corr(df["Profit"])

print("Correlation between Discount and Profit:", round(correlation, 3))

if correlation < 0:
    print("Observation: Discount and Profit have a negative relationship.")
elif correlation > 0:
    print("Observation: Discount and Profit have a positive relationship.")
else:
    print("Observation: No linear relationship was detected.")
    
print("\n--- DISCOUNT VS PROFIT CHART ---")

plt.figure(figsize=(8, 5))

plt.scatter(df["Discount"], df["Profit"], alpha=0.4)

plt.title("Relationship Between Discount and Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.axhline(y=0, linestyle="--")

plt.tight_layout()
plt.savefig("discount_vs_profit.png")
plt.show()

print("Chart saved as discount_vs_profit.png")
