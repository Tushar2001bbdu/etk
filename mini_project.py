import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
import re
from collections import defaultdict
from tqdm import tqdm


rows = 50_000   # for demo (change to 10_000_000 for ~1GB)
np.random.seed(42)

data = {
    "OrderID": np.arange(1, rows+1),
    "Customer": np.random.choice(
        ["Alice ", " Bob", "Charlie", None, "Eva", "Dave ", "alice"], rows),
    "Product": np.random.choice(
        ["Laptop", "Mobile", "Tablet", "Headphones", "Laptop ", "mobile"], rows),
    "Quantity": np.random.choice([1, 2, 3, np.nan, 5], rows),
    "Price": np.random.choice(
        [500, 800, 850, 300, "not_available", np.nan], rows),
    "OrderDate": np.random.choice(
        ["2021-07-01", "2021/07/05", "07-10-2021", None], rows),
    "Region": np.random.choice(
        ["North", "East", "West", "South", " Unknown"], rows)
}

df = pd.DataFrame(data)
df["OrderDate"] = df["OrderDate"].fillna(pd.Timestamp.today())
df["OrderDate"] = pd.to_datetime(df["OrderDate"],format="mixed")
df["OrderDate"] =df["OrderDate"].dt.strftime("%d-%m-%Y")
df["Product"] = df["Product"].fillna(0)
df["Quantity"] =df["Quantity"].fillna(0)
df["Price"] = pd.to_numeric(df["Price"],errors='coerce')
df.to_csv("Result.csv")
#df["Total_Amount"] = df.apply(lambda row:(row["Price"] * row["Quantity"]),axis=1)

df.to_csv("Result.csv")