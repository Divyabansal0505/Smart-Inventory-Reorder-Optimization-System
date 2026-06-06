import pandas as pd
import sqlite3

df = pd.read_csv("inventory_data.csv")

conn = sqlite3.connect("inventory.db")

df.to_sql(
    "inventory",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

query1 = """
SELECT Product_Name,
       [Current stock],
       [Reorder level]
FROM inventory
WHERE [Current stock] <= [Reorder level]
"""

reorder_products = pd.read_sql(query1, conn)

print("\nPRODUCTS NEEDING REORDER:")
print(reorder_products)

query2 = """
SELECT Product_Name,
       [Monthly sales]
FROM inventory
ORDER BY [Monthly sales] DESC
LIMIT 5
"""

top_products = pd.read_sql(query2, conn)

print("\nTOP SELLING PRODUCTS:")
print(top_products)

query3 = """
SELECT Category,
       SUM(Price * [Monthly sales]) AS Revenue
FROM inventory
GROUP BY Category
ORDER BY Revenue DESC
"""

category_revenue = pd.read_sql(query3, conn)

print("\nCATEGORY REVENUE:")
print(category_revenue)

reorder_products.to_csv(
    "reorder_products.csv",
    index=False
)

top_products.to_csv(
    "top_products.csv",
    index=False
)

category_revenue.to_csv(
    "category_revenue.csv",
    index=False
)

conn.close()

print("\nSQL analysis completed successfully!")