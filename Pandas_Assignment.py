
import pandas as pd
import numpy as np

print("=" * 60)
print("---------------- RETAIL STORES ANALYSIS ------------------")
print("-" * 60)

categories = ["Groceries", "Sports", "Video games", "Home Essentials"]

stores = ["Store_A", "Store_B", "Store_C", "Store_D"]

data = []

for i in range(60):
    store = np.random.choice(stores)
    category = np.random.choice(categories)
    units = np.random.randint(5, 120)
    price = np.random.randint(10, 500)

    data.append([store, category, units, price])

sales = pd.DataFrame(data, columns=[
    "Store", "Category", "Units", "Price"
])

sales["Total Sales"] = sales["Units"] * sales["Price"]

# RAW DATA
print("\nRAW SALES DATA")
print(sales.to_string(index=False))

# STORE-WISE SALES
print("\nSTORE WISE SALES")

store_sales = sales.groupby("Store")["Total Sales"].sum()
print(store_sales)

# HIGHEST SALES STORE
highest_sales = store_sales.idxmax()

print("\nHighest Sales Store:", highest_sales)
print("Total Sales:", store_sales.max())

# HIGHEST SELLING CATEGORY
product_sales = sales.groupby("Category")["Total Sales"].sum()

highest_product = product_sales.idxmax()

print("\nHIGHEST SELLING CATEGORY:", highest_product)
print("TOTAL SALES:", product_sales.max())

# AVERAGE SALES
average = sales["Total Sales"].mean()

print("\nAverage Sales:", round(average, 2))

print("\n" + "=" * 50)
print("          ANALYSIS COMPLETED")
print("=" * 50)
