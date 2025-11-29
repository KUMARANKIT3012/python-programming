class student:
    def __init__(self, phy, maths, chemistry):
        self.phy = phy
        self.maths = maths
        self.chemistry = chemistry
        # self.percentage = str((self.phy +  self.maths + self.chemistry)/3 ) + "%"

    @property #property decorator
    def percentage(self):
        return str((self.phy +  self.maths + self.chemistry)/3 ) + "%"


s1 = student(100,89,56)
print(s1.percentage)

s1.phy = 86
print(s1.phy)
print(s1.percentage) 

        