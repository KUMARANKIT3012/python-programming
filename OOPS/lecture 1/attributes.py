# creating class
class student:

    college_name = "ABC COLLEGE"
    name ="anonymous" #class atr

    def __init__(self, fullname, marks):
        self.name = fullname #obj atr > class atr
        self.marks = marks
        print("adding new student in database")
    

# creating object:
s1 = student("karan", 97)
print(s1.name, s1.marks)

s2 = student("arjun", 88)
print(s2.name, s2.marks)

print(s2.college_name)
