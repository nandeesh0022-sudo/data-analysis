import pandas as pd

# extract
sales_path1 = r"C:\data-engineering-bootcamp-chatgpt\data\sales.csv"
df = pd.read_csv(sales_path1)
df.isnull().sum()
print("Raw Data")
print(df.head())

# transform
df["revenue"] = df["Quantity"] * df["Price per Unit"]

df["order_date"] = pd.to_datetime(df["Date"])

# aggregate example

summary = df.groupby("category")["revenue"].sum().reset_index()

# load
load_path = r"C:\data-engineering-bootcamp-chatgpt\data\product_revenue.csv"
summary.to_csv(load_path, index=False)

print("ETL pipeline completed successfully")
