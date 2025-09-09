import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re
import seaborn as sns
from collections import defaultdict
from tqdm import tqdm

#Step 1:Generate Noisy Dataset
df=pd.read_csv("raw_sales.csv")

#Strip spaces, standardize casing
#df['Customer'] = df['Customer'].astype(str).str.strip().str.title().replace("None",np.nan)
#df['Region']= df['Region'].astype(str).str.strip().str.title().replace("Unknown",np.nan)

df.to_csv("task_result.csv")
df['Quantity']= pd.to_numeric(df['Quantity'],errors='coerce')
df['Quantity']=df['Quantity'].fillna(0)
df['Product']=df['Product'].fillna(0)
df['Price'] = pd.to_numeric(df['Price'].replace("not_availible",np.nan),errors='coerce')
df['Price'] = df['Price'].fillna(df['Price'].isnull().mean())
df["OrderDate"] = df["OrderDate"].fillna(pd.Timestamp.today())
df["OrderDate"] = pd.to_datetime(df["OrderDate"],format="mixed")
df["OrderDate"] =df["OrderDate"].dt.strftime("%d-%m-%Y")
df['Revenue'] = df['Quantity'] * df['Price']
print("\n Descriptive Statistics")
print(df.describe(include='all'))
print("\n unique customers:",df['Customer'].nunique())
print("\n unique products:",df['Product'].nunique())
print("Date range:",df["OrderDate"].min(),"to ",df["OrderDate"].max())
#Total revenue by product
prod_df = df.groupby('Product')[['Quantity','Revenue']].sum().sort_values('Revenue',ascending = False)
reg_df = df.groupby('Customer')[['Quantity','Revenue']].sum().sort_values('Revenue',ascending = False)
print("\n Revenue By Product")
print(prod_df)
#Pivot Table: Region vs Product
pivot_df = df.pivot_table(values='Revenue',index='Region',columns='Product',aggfunc='sum',fill_value=0)
print("\n Pivot Table (Region vs Project)")
print(pivot_df)
# Sales trend over time


plt.title("Sales trend over time")
plt.ylabel("Revenue")
plt.figure(figsize=[8,5])
sns.barplot()
print("data insights")
print("-Best Region",reg_df.index[0],"with revenue",reg_df['Revenue'].iloc[0])
print("-Best product",prod_df.index[0],"with Revenue:,",prod_df['Revenue'].iloc[0])
#Creating a new row as dict
new_row={
    "OrderID":99999,
    "Customer":"Test Customer",
    "Product":"Laptop",
    "Quantity":2,
    "Price":1200,
    "OrderDate":"2021-07-15",
    "Region":"North"
}
df=pd.concat([df,pd.DataFrame([new_row])],ignore_index=True)
print("\nAfter adding row:\n",df)
print(df.tail(1))
df=df[df['OrderID']!=99999]
print("After dropping row",df)
df=df.rename(columns={"Revenue":"Total-Revenue"})
print("dataframe after renaming",df)
df=df.drop(columns=["Total-Revenue"])
print("data types of dataset",df.dtypes);
df["HighValueOrder"] = np.where(df['Price'] > 700,True,False)
df.to_csv("task_result_2sep.csv")
# KNN IMPUTATION

import pandas as pd
import numpy as np
from sklearn.impute import KNNImputer
# Load dataset (assuming raw_sales.csv is large, we take a sample for demo)
print("Before Imputation (first 10 rows):\n", df.head(10))
print("\nMissing Values Count:\n", df[['Quantity', 'Price']].isnull().sum())

# Select subset for imputation
num_cols = ['Quantity', 'Price']
df_numeric = df[num_cols]
imputer = KNNImputer(n_neighbors=5, weights='distance')  # k=5 neighbors, weighted by distance
df_imputed = pd.DataFrame(imputer.fit_transform(df_numeric), columns=num_cols)
# Replace original numeric columns with imputed ones
df[num_cols] = df_imputed
print("\nAfter Imputation (first 10 rows):\n", df.head(10))
print("\nMissing Values Count (after imputation):\n", df[['Quantity', 'Price']].isnull().sum())
north_orders = df[df['Region'] == 'North']
print("NorthRegon Orders:",north_orders)
test_customers = df[df['Customer'].str.contains("Test", na=False)]
print("\n Customers containing test: \n",test_customers)
sorted_df = df.sort_values(by='Price',ascending=False)
print("\n Sorted by Price (top 10):\n",sorted_df.head(10))
df["PriceRank"]=df["Price"].rank(method='dense',ascending=False)
df_discounts = pd.DataFrame({
    'Product':["Laptop","Mobile"],
    'Discount':[100,50]
})
df_merged = pd.merge(df,df_discounts,on='Product',how='left')
print("\n Merged with Discounts:\n",df_merged)
ct = pd.crosstab(df['Region'],df['Product'])
print("\n Cross Tabulation (Region vs Product):\n",ct)
# Save final cleaned dataset
pivot = df.pivot_table(index = 'Region',columns='Product',values='Price',aggfunc='sum' , fill_value = 0)
print("\n Pivot Table (Region vs Product):\n",pivot)
df = pd.DataFrame({'name':['Alice','Bob'],'age':[25,30]})
df.to_parquet('data.paaquet')
df= pd.read_parquet('data.paaquet')
print(df)
df.to_csv("paraquet_to_csv.csv")