import pandas as pd
df= pd.DataFrame({"Salary":[30000,40000,50000,100000]})
#Cap outliers using threshold
df["Salary"] = df["Salary"].apply(lambda x : 100000 if x> 1000000 else x)
df.to_csv("removing_outliers.csv")
print(df)