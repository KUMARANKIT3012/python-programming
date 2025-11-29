# dictionary matlab ---> key , value pair

info = {
    "key":"value",
    "language" : ["java","python","c++"],
    "topics" : ("dict", "set"),
    "name" : "ankit",
    "age" : 20,
    "is_adult" : True
}

print(type(info))
print(info["key"])
print(info["topics"])
print(info["language"])

null_dict={}
null_dict["name"] = "ankit"
print(null_dict)