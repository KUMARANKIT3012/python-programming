# class student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum  = 0
#         for val in self.marks:
#             sum+=val
#         print("h1", self.name, "your avg is", sum/3)

# s1 = student("tony stark", [99,98,97])
# s1.get_avg()


# s1.name = "iron man"
# s1.get_avg()



# class account:
#     def __init__(self, bal, acc):
#         self.balance= bal
#         self.account_no = acc

#         # debit method
#     def debit(self, amount):
#         self.balance -= amount
#         print("rs", amount, "was debited")
#         print("total balance =",self.balance())

#         # credit method:
#     def credit(self, amount):
#         self.balance += amount
#         print("rs", amount, "was credit")
#         print("total balance =", self.balance())

#     def get_balane(self):
#         return self.balance

# acc1 = account(10000, 12536)
# acc1.debit(1000)
# acc1.credit(500)