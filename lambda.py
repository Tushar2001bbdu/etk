calc_bonus = lambda salary: 0.1 * salary if salary < 6000 else 0.9 * salary
print(calc_bonus(5000))