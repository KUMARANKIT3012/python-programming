# creating class
class student:

    college_name = "ABC COLLEGE"

    def __init__(self, fullname, marks):
        self.name = fullname 
        self.marks = marks
        print("adding new student in database")

    @staticmethod # decorator
    def hello():
        print("hello")

    def welcome(self):
        print("welcome student", self.name)

    def get_marks(self):
        return self.marks
    

# creating object:
s1 = student("karan", 97)
print(s1.name, s1.marks)

s2 = student("arjun", 88)
print(s2.name, s2.marks)
s1.welcome()
print(s1.get_marks())

s1.hello()
