"""from etl_ex import *
data=load_csv("employees.csv")
print(data)
transform_data(data)
save_csv(data,"employees_with_bonus.csv")"""
from encapsulation import SecureETL

connect=SecureETL("root")
connect.run()