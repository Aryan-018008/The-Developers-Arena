import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Create revenue column
df["Revenue"] = df["Units_Sold"] * df["Price"]

#  Chart 1 : Revenue 

product_sales = df.groupby("Product")["Revenue"].sum()

plt.figure()
product_sales.plot(kind="bar")
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.savefig("visualization/revenue_by_product.png")
plt.close()

#  Chart 2 : Monthly Revenue Trend 

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.savefig("visualization/monthly_sales_trend.png")
plt.close()

#Insights

total_revenue = df["Revenue"].sum()
best_product = product_sales.idxmax()

print("Total Revenue:", total_revenue)
print("Best Selling Product:", best_product)