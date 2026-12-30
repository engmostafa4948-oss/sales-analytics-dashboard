import pandas as pd
import plotly.express as px
import streamlit as st
df= pd.read_csv("sales.csv")
print(df.isna().sum())
df=df.dropna(subset=["price","quantity"])

print(df.duplicated().sum())
df=df.drop_duplicates()
print(df.duplicated().sum())

print(len(df))

df = df[(df["quantity"]>0) & (df["price"]>0)]
df["revenue"] = df["quantity"] * df["price"]
total_revenue=df["revenue"].sum()

total_order=df["order_id"].count()

total_units=df["quantity"].sum()

lowest_order_value=df["revenue"].min()

highest_order_value=df["revenue"].max()

average_order_value=total_revenue/total_order
#####################################################

product_revenue=df.groupby("product")["revenue"].sum()

branch_revenue=df.groupby("branch")["revenue"].sum()

sorting_revenue = product_revenue.sort_values(ascending=False)

best_product = product_revenue.idxmax()

best_product_revenue = product_revenue.max()

best_branch=branch_revenue.idxmax()

best_branch_revenue=branch_revenue.max()

daily_revenue=df.groupby("date")["revenue"].sum()

print("""        ================================
              SALES ANALYTICS
        ================================""")

print(f"the total of revenue: {total_revenue:,} EGP")
print("================================")
print(f"the total of orders: {total_order}")
print("================================")
print(f"the total of units: {total_units}")
print("================================")
print(f"the lowest order value: {lowest_order_value:,} EGP")
print("================================")
print(f"the highest order value: {highest_order_value:,} EGP")
print("================================")
print(f"the average order value {average_order_value:,.2f} EGP")
print("================================")
print("Revenue by Product (EGP):")
print(product_revenue)
print("================================")
print("Revenue by Branch (EGP):")
print(branch_revenue)
print("================================")
print(f"the sorting of revenuse {sorting_revenue} EGP")
print("================================")
print(f"the best product {best_product}")
print("================================")
print(f"the best product revenue: {best_product_revenue} EGP")
print("================================")
print(f"the best brunch {best_branch}")
print("================================")
print(f"the best brunch revenue: {best_branch_revenue} EGP")
print("================================")
print(f"the daily revenue: {daily_revenue} EGP")



fig = px.bar(
    x=sorting_revenue.index,
    y=sorting_revenue.values,
    title="Revenue by Product",
    labels={"x": "Product", "y": "Revenue (EGP)"},
    template="plotly_dark"
)
fig.write_html("product_chart.html", auto_open=True)



fig2 = px.pie(
    names=branch_revenue.index,
    values=branch_revenue.values,
    title="Revenue by Branch",
    labels={"names": "Brunch", "values": "Revenue (EGP)"},
    template="plotly_dark"
)
fig2.write_html("branch_chart.html",auto_open=True)

fig3= px.line(
    x=daily_revenue.index,
    y=daily_revenue.values,
    title="Daily Sales Revenue",
    labels={"x":"Day","y":"daily_revenue"},
    template="plotly_dark",
    markers=True


)
fig3.write_html("daily_revenue_chart.html",auto_open=True)

