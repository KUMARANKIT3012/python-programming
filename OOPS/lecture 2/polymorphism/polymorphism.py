# print(1+2) #3
# print("ankit" + "kumar") #concatenation
# print(type("ankit"))
# print([1,2,3,4] + [6,7,8,9]) #merge



class complex:

    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def showno(self):
        print(self.real,"i+ ", self.imaginary, "j")

n1 = complex(1,3)
n1.showno()

        