class complex:

    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def showno(self):
        print(self.real,"i+ ", self.imaginary, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg= self.imaginary + num2.imaginary
        return complex(newReal, newImg)


num1 = complex(1,3)
num1.showno()

num2 = complex(5,6)
num2.showno()

num3 = num1 + num2
num3.showno()