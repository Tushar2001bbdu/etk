import csv
import logging
#Configure logging
logging.basicConfig(
   level = logging.INFO,
   format = "%(asctime)a %(levelname)s %(message)s",
   filename = "ert.log",
   filemode="w"
)
def load_csv(file_path):
    try:
     with open(file_path,"r") as f:
      data=list(csv.DictReader(f))
      logging.info(f"Loaded {file_path} succesfully with {len(data)} records.")
      return data
    except Exception as e:
      logging.error(f"Error loading {file_path}: {e}")
      return []
def transform_data(records):
    for record in records:
      bonus=0
      try:
       salary = int(record["Salary"])
       calc_bonus = lambda salary: 0.1 * salary if salary < 6000 else 0.9 * salary
       record["Bonus"] = int(calc_bonus(salary))
       logging.debug(f"Transformed row:{record}")
      except Exception as e:
        print(e)
      return records
      

def save_csv(records,file_path):
   try:
      with open(file_path,"w",newline="") as f:
       writer=csv.writer(f)
       writer.writerow(["EmpID","Name","Department","Salary","Bonus"]) #header
       for record in records:
         writer.writerow([int(record["EmpID"]),record["Name"],record["Department"],int(record["Salary"]),int(record["Bonus"])])
      logging.info(f"Failed to save {file_path}. :{e}")
   except Exception as e:
      logging.error(f"Failed to Save {file_path}: {e}")

#ETL Execution
data = load_csv("employees.csv")
if data:
  transformed = transform_data(data)
  print(transformed)
  save_csv(transformed,"employees_with_bonus1.csv")
  logging.info("ETL pipeline completed successfully.")
else:
  logging.critical("ETL pipeline aborted - No data loaded.")