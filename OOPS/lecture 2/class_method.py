class person:
    name = "koi bhi"

    # def changename(self, name):
    #     person.name = name

    @classmethod #class decorator
    def changename(cls, name): 
        cls.name = name

p1 = person()
p1.changename("ankit")
print(p1.name)
print(person.name)