import pandas as pd

df = pd.read_csv("sales_data_TDA.csv")

# Create total sales column
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Total sales
total_sales = df["Total_Sales"].sum()

# Best selling product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

# Sales report
report = df.groupby("Product").agg({
    "Quantity": "sum",
    "Total_Sales": "sum"
})

print("Total Sales:", total_sales)
print("Best Selling Product:", best_product)
print("\nSales Report:\n", report)