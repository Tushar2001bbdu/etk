import pandas as pd
import numpy as np
rows = 10**7
df = pd.DataFrame({
    "EmpID":np.arange(1,rows+1),
    "Name" : np.random.choice(["Raj","Asha","Nisha","Amit","Vikram"],size=rows),
     "Department":np.random.choice(["IT","HR","Finance","Sales"],size=rows),
     "Salary":np.random.randint(20000,100000, size=rows)


})
df.to_csv("big_employees.csv", index=False)