"""
collection = set()
collection.add(1)
collection.add(2)
collection.add("ankit kumar")
collection.add((1,2,3)) #tuple
# collection.add([1,2,3]) #list : error aaega

# collection.remove(1)
# collection.remove(7) #key error
collection.clear()
print(len(collection)) 
"""

# collection = {"hello","i","am","doing","python"}
# print(collection.pop()) #random order mein pop honge
# print(collection.pop()) 


              # UNION & INTERSECTION:
set1={1,2,3}
set2={3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))