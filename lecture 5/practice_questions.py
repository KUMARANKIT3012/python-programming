# WAF to print the length of a list (list is the parameter)
"""
cities = ["delhi", "gurgaon", "noida", "pune"]
heroes=  ["thor","iron man","captain america"];
def print_len(list ):
    print(len(list))
print_len(cities)
print_len(heroes)
"""


#WAF TO PRINT the element of a list in a single line(list is the parameter)
"""
cities = ["delhi", "gurgaon", "noida", "pune"]
heroes=  ["thor","iron man","captain america"]

def print_len(list ):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(heroes)
"""


# WAF to find the factorial of n(n is the parameter)
"""
n = 5
def calc_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

calc_fact(6)
"""


# WAF to convert USD to INR:
"""
def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"usd = ",inr_val,"inr")

converter(100)
"""