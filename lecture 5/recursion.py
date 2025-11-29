# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
#     print("end")
# show(5) #5, 4, 3, 2, 1


# factorial : 
"""
n = 5
def fact(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n * fact(n-1)
print(fact(n))
"""


#  sum of first n natural numbers :
"""
def calsum(n):
    if (n == 0):
        return 0
    return calsum(n-1) + n
sum = calsum(5)
print(sum)
"""


# write a recursion to print all elements in a list

def print_list(list, idx = 0):
    if(idx == len(idx)):
        return
    print(list[idx])
    print_list(list, idx+1)

fruits = ["mango", "litchi", "apple", "banana"]

print_list(fruits)
