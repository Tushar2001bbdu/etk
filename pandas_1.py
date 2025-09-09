import pandas as pd
df= pd.read_csv("employees_dirty.csv")
print("Original Data:\n", df)
 #Strip spaces from Name column
df["Name"]= df["Name"].str.strip()
df["Salary"] = pd.to_numeric(df["Salary"],errors = "coerce")
df["Name"].fillna("Unknown",inplace=True)
df["Department"].fillna("General",inplace=True)
df["Salary"].fillna(df["Salary"].mean(),inplace=True)