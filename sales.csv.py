
# Sales Data Analysis Project

import pandas as pd

# Step 1: Load CSV File
df = pd.read_csv("sales.csv")

# Step 2: Display first 5 rows
print("===== FIRST 5 ROWS =====")
print(df.head())

# Step 3: Dataset Information
print("\n===== DATASET INFO =====")
print(df.info())

# Step 4: Check Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Step 5: Remove Duplicate Rows
df = df.drop_duplicates()

# Step 6: Create Revenue Column
df["Revenue"] = df["Quantity"] * df["Price"]

# Step 7: Calculate Metrics
total_revenue = df["Revenue"].sum()
average_price = df["Price"].mean()
highest_price = df["Price"].max()
lowest_price = df["Price"].min()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()
best_quantity = df.groupby("Product")["Quantity"].sum().max()

# Step 8: Print Report
print("\n========== SALES REPORT ==========")
print("Total Revenue :", total_revenue)
print("Average Price :", average_price)
print("Highest Price :", highest_price)
print("Lowest Price  :", lowest_price)
print("Best Selling Product :", best_product)
print("Units Sold :", best_quantity)

print("\nRevenue by Product")
print(df.groupby("Product")["Revenue"].sum())