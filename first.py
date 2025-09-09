with open("employees.txt","w") as f:
    f.write("101,Alice,55000\n")
    f.write("102,Bob,60000\n")
print("Data written to employees.txt")
with open("employees.txt","r") as f:
    data=f.readline()
    data=f.read()
with open("employees.txt","r") as f:
    for line in f:
        print("File stream read:",line.strip())
# writing csv files
import csv
with open("employees.csv","w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["id","name","salary"]) #header
    writer.writerow([101,"adiya",55000])
    writer.writerow([102,"Tarun",60000])
    writer.writerow([103,"Arjun",65000])
print("CSV files 'employees.csv' created successfully !\n")
tax_rate = 0.1
def calculate_tax(amount):
    local_discount= 0.05
    return (amount-(amount*local_discount)+(amount*tax_rate))
print(calculate_tax(1000))


def clean_salary(salary_str):
    salary_str =salary_str.replace(",","").replace("$","").lower()
    if "k" in salary_str:
        return int(salary_str.replace("k",""))*1000;
    return int(salary_str)

#Example Raw Data
salaries = ["60,000","$70000","85k","45000"]

cleaned_salaries = [clean_salary(s) for s in salaries]
print("cleaned salaries:",cleaned_salaries)

from datetime import datetime

def clean_timestamp(date_str):
    formats = ["%d-%m-%Y","%Y/%m/%d","%m-%d-%Y","%d %b %Y"]
    for fmt in formats:
        try:
            return datetime.strptime(date_str,fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None # return None if no format matches
#Example Raw Data
dates = ["25=08-2025","2025/08/25","08-25-2025","25 Aug 2025"]

cleaned_dates = [clean_timestamp(d) for d in dates]
print("Claened Dates:", cleaned_dates)
from transfornations import clean 
salary = clean("75,000")
print("Cleaned Salary using import:",salary)
