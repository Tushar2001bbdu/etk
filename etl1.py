def add_bonus(salary,percent):
    return ( salary + salary * (percent /100))

def clean_salary(salary_str):
    return int(salary_str.replace(",",""))