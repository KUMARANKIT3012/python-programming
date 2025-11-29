student = {
    "name" : "ankit kumar",
    "subjects": {
        "phy" : 97,
        "chem" :98,
        "math" : 95
    }    
}         
            # keys method
# print(student.keys())
# print(list(student.keys()))
# print(len(list(student.keys())))
# print(len(list(student.keys())))


            # values method:
# print(student.values())
# print(list(student.values()))


            # items method: key value pair mein aaega 
# print(student.items())
# pairs = list(student.items())
# print(pairs[0])


            # get method: 
# print(student["name2"]) #error
# print(student.get("name2")) # no error -> None


            # update method:
# student.update({"city" : "delhi"})    
# print(student)        
