# Exploratory Data Analysis (EDA) – Superstore Dataset

## Project Overview

This project performs Exploratory Data Analysis (EDA) on a Superstore sales dataset to understand sales performance, profitability, customer segments, and discount patterns.

## Objectives

* Understand the dataset structure and data types.
* Identify trends and patterns in sales and profit.
* Compare sales and profitability across categories and regions.
* Examine the relationship between discounts and profit.
* Identify potential outliers and data quality issues.
* Visualize findings using charts.

## Dataset

The dataset contains order details, customer information, product categories, sales, quantity, discount, and profit.

## Tools and Technologies

* Python
* Pandas
* Matplotlib
* Seaborn
* VS Code

## Analysis Performed

1. Dataset inspection and data type analysis.
2. Missing value and duplicate checks.
3. Statistical summary of numerical columns.
4. Sales and profit analysis by product category.
5. Regional sales and profit analysis.
6. Profit comparison by sub-category.
7. Discount and profit analysis.
8. Monthly sales trend analysis.
9. Customer segment analysis.
10. Outlier detection using the Interquartile Range (IQR) method.
11. Correlation analysis between discount and profit.
12. Data visualization using bar charts, a line chart, and a scatter plot.

## Visualizations

The project generates the following charts:

* `sales_by_category.png`
* `profit_by_category.png`
* `monthly_sales_trend.png`
* `discount_vs_profit.png`

## How to Run

1. Install Python.
2. Install the required libraries:
   `pip install pandas xlrd matplotlib seaborn`
3. Place the dataset inside the `data` folder.
4. Run the analysis:
   `python eda_analysis.py`

## Conclusion

This project demonstrates how Python can be used to explore a sales dataset, analyze business patterns, detect potential outliers, and visualize relationships between variables.
