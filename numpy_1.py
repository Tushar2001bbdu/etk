import numpy as np
np.set_printoptions(suppress=True, formatter={'float_kind':'{:,.2f}'.format})
#Create NumPy array
salaries = np.array([35000,42000,50000,60000,75000])

#Bonus calculation(vectorized)
bonus = salaries * 0.1
final_salary = salaries + bonus

print("Original Salaries",salaries)
print("Final Salaries With Bonus:",final_salary)
employees =np.array([[1,35000],[2,42000],[3,50000],[4,60000],[5,75000]])
print("Original Data: \n",employees)
salaries = employees[:,1]
bonus = salaries * 0.2
final_salary = salaries+ bonus
result = np.column_stack((employees,bonus,final_salary))
print("\n Final Result With Bonus: \n",result)
salaries = np.array([35000,-42000,50000,60000,-75000])
salaries[salaries<0] = np.mean(salaries[salaries >0])
print("Clean Salaries:",salaries)
import pandas as pd
#Create Dataframes
data={
    "EmpID":[101,102,103],
    "Name":["Raj","Neha","Amit"],
    "salary":[40000,55000,30000]
}
df=pd.DataFrame(data)
print(df)
df=pd.read_csv("employees.csv")
df["bonus"] =df["Salary"] * 0.2
df["final_salary"] = df["Salary"] + df["bonus"]
df.to_csv("employees_with_tax.csv",index=False)
print("Original Data : \n", df)