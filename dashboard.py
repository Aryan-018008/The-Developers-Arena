import pandas as pd
import plotly.express as px


df = pd.read_csv("sales_data.csv")


df["Revenue"] = df["Units_Sold"] * df["Price"]
df["Profit"] = df["Revenue"] * 0.2


fig1 = px.line(df, x="Date", y="Revenue", title="Sales Trend")


fig2 = px.bar(df, x="Product", y="Revenue", color="Product", title="Revenue by Product")


fig3 = px.scatter(df, x="Units_Sold", y="Revenue", color="Customer_Type",
                  title="Customer Segmentation")


fig4 = px.bar(df, x="Region", y="Revenue", color="Region", title="Region-wise Sales")


fig5 = px.histogram(df, x="Profit", nbins=20, title="Profit Distribution")

# Show all
fig1.show()
fig2.show()
fig3.show()
fig4.show()
fig5.show()