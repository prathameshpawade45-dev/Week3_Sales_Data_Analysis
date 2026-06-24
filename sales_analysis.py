import pandas as pd

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Display first few rows
print("===== SALES DATA =====")
print(df.head())

# Dataset Information
print("\n===== DATASET INFO =====")
print("Rows and Columns:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# Check Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Remove duplicates if any
df = df.drop_duplicates()

# Analysis
total_revenue = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sales = df["Total_Sales"].max()
lowest_sales = df["Total_Sales"].min()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()

# Report
print("\n===== SALES REPORT =====")
print(f"Total Revenue: ₹{total_revenue}")
print(f"Average Sales: ₹{average_sales:.2f}")
print(f"Highest Sale: ₹{highest_sales}")
print(f"Lowest Sale: ₹{lowest_sales}")
print(f"Best Selling Product: {best_product}")