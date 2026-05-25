# =====================================================
# CODEALPHA DATA VISUALIZATION PROJECT
# SALES DATA ANALYSIS
# =====================================================

# IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv("sales_data_sample.csv", encoding='latin1')

# =====================================================
# BASIC INFORMATION
# =====================================================

print("\n FIRST 5 ROWS\n")
print(df.head())

print("\n DATASET INFO\n")
print(df.info())

print("\n DATASET SHAPE\n")
print(df.shape)

print("\n MISSING VALUES\n")
print(df.isnull().sum())

# =====================================================
# SALES BY PRODUCT LINE
# =====================================================

plt.figure(figsize=(12,5))

sns.barplot(x=df['PRODUCTLINE'],
            y=df['SALES'])

plt.xticks(rotation=45)

plt.title("Sales by Product Line")

plt.savefig("sales_by_productline.png")

plt.show()

# =====================================================
# SALES DISTRIBUTION
# =====================================================

plt.figure(figsize=(10,5))

sns.histplot(df['SALES'],
             bins=30,
             kde=True)

plt.title("Sales Distribution")

plt.savefig("sales_distribution.png")

plt.show()

# =====================================================
# TOP COUNTRIES BY SALES
# =====================================================

top_country = df.groupby('COUNTRY')['SALES'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,5))

sns.barplot(x=top_country.index,
            y=top_country.values)

plt.xticks(rotation=45)

plt.title("Top 10 Countries by Sales")

plt.savefig("top_countries_sales.png")

plt.show()

# =====================================================
# DEAL SIZE DISTRIBUTION
# =====================================================

plt.figure(figsize=(6,6))

deal_size = df['DEALSIZE'].value_counts()

plt.pie(deal_size.values,
        labels=deal_size.index,
        autopct='%1.1f%%')

plt.title("Deal Size Distribution")

plt.savefig("deal_size_distribution.png")

plt.show()

# =====================================================
# MONTHLY SALES TREND
# =====================================================

monthly_sales = df.groupby('MONTH_ID')['SALES'].sum()

plt.figure(figsize=(12,5))

plt.plot(monthly_sales.index,
         monthly_sales.values)

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.savefig("monthly_sales_trend.png")

plt.show()

# =====================================================
# CORRELATION HEATMAP
# =====================================================

plt.figure(figsize=(8,5))

numeric_df = df.select_dtypes(include=['float64', 'int64'])

corr = numeric_df.corr()

sns.heatmap(corr,
            annot=True,
            cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.savefig("correlation_heatmap.png")

plt.show()

# =====================================================
# BOXPLOT
# =====================================================

plt.figure(figsize=(10,5))

sns.boxplot(x=df['SALES'])

plt.title("Boxplot of Sales")

plt.savefig("sales_boxplot.png")

plt.show()

# =====================================================
# FINAL INSIGHTS
# =====================================================

print("\n PROJECT INSIGHTS\n")

print("1. Some product lines generate higher sales.")
print("2. Sales distribution contains outliers.")
print("3. Certain countries contribute most revenue.")
print("4. Monthly sales fluctuate across the year.")

print("\n DATA VISUALIZATION PROJECT COMPLETED")