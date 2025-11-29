class person:
    __name  = "anonymous"

    def __hello(self): # __ se cheeze private hoti hain 
        print("hello person")

    def welcome(self):
        self.__hello() # internally call ho raha hai toh call ho jaega 

p1 = person()

print(p1.welcome())
