import pandas as pd , numpy as np
#Load CSV
df = pd.read_csv("noisy_employee_data.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Dept'] =df['Dept'].fillna(df['Dept'].mode())
df=df.dropna(subset=['EmpID','Salary'])
df =df.drop_duplicates()
df.to_csv("noisy_employee_data.csv")
df["bonus"] = df["Salary"] * 0.1
df["Salary_Log"] = np.log(df["Salary"])
#Normalize Salary
df["salary_normalized"] = (df["Salary"]-df["Salary"].mean())/df["Salary"].std()
df.to_csv("noisy_employee_data.csv")

