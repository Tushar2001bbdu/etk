

class EmployeeETL:
    def set_bonus(self,record):
        salary = int(record["salary"])
        if(salary>40000):
         bonus = 0.2 * salary
        else:
         bonus = 0.1 * salary
        record["salary"] = str(salary+bonus)
        return record

class EmployeeITParent(EmployeeETL):
    def set_bonus(self,records):
        for record in records:
            salary = int(record["salary"])
            bonus = 0
            if(record["department"]  == "IT"):
                bonus = salary * 0.25
                record["salary"] = str(salary+bonus)
            else:
                record = super().set_bonus(record)
        return records

records=[{"EmpID":"1","Name":"Raj","department":"IT","salary":"50000"},
         {"EmpID":"2","Name":"Asha","department":"HR","salary":"30000"},
         {"EmpID":"3","Name":"Nisha","department":"Sales","salary":"30000"}]
employee_set_bonus = EmployeeITParent()
print(employee_set_bonus.set_bonus(records))


