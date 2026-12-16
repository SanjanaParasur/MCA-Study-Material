import pandas as pd

data = {
    "Product": ["Mobile", "Laptop", "Mobile", "Laptop", "Tablet"],
    "Sales": [20000, 50000, 25000, 60000, 15000]
}

df = pd.DataFrame(data)

print("Sales Data:")
print(df)

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nProduct-wise Sales:")
print(df.groupby("Product")["Sales"].sum())

print("\nAverage Sales:")
print(df.groupby("Product")["Sales"].mean())