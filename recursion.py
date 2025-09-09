import csv
class OrgHierarchy():
    def __init__(self,input_file):
        self.input_file = input_file
        self.data = {}
        self.hierarchy = {}
    #Extract Data
    def extract(self):
        with open(self.input_file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                emp_id = row["EmpId"]
                self.data[emp_id]= row
    # _ is a protected method and __ is a private method / member
    #Transform step (recurisive building hierarchy)
    def _build_hierarchy(self, manager_id = None ,level=0):
        for emp_id , row in self.data.items():
            if(row["ManagerId"] == manager_id or (manager_id is None and row["ManagerId"] == "NULL")):
                print(" "*level + f"{row['Name']} (ID:{emp_id})")
                self._build_hierarchy(emp_id,level+1)
    def transform(self):
        print("Orgnization Hierachy:")
        self._build_hierarchy()
    def load(self):
        print("\n[INFO] Hierarchy loaded successfully.")
    
    def run(self):
        self.extract()
        self.transform()
        self.load()
    
    #Run ETL
etl = OrgHierarchy("data_for_recursion.csv")
etl.run();
