import sys 
for line in sys.stdin:
    try:
     if len(line)>0 and line.strip().lower() == "exit":
        break
     
     emp_id , name, department, salary = line.strip().split(",")
     salary = int(salary)
     bonus = salary * 0.1
     sys.stdout.write(f"{emp_id},{name},{department},{salary},{bonus}\n")  #Processed Output
    except Exception as e:
        sys.stderr.write(f"Error processing line: {line}. Error: {e}\n") #Errors Separate
    