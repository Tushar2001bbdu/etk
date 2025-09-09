from etl1 import *

def test_add_bonus():
    #assert add_bonus(1000,10) == 1100
   # assert add_bonus(2000,20) == 2400
    #assert add_bonus(2100,20) == 2400
    assert clean_salary("2,100") == 2100
    assert clean_salary("56,000$") == 56000
    assert clean_salary("100,000 rupees") == 100000
    


test_add_bonus()