#with closing 
"""
f = open("hello.txt","r")
data = f.read()
print(data)
f.close()
"""

# without closing
"""
with open("hello.txt","r") as f:
    data = f.read()
    print(data)
"""

# specific number of characters read karna hai toh 
"""
with open("hello.txt","r") as f:
    data = f.read(5)
    print(data)
"""


# use of r+ mode : overwrite from the begining
f = open("hello.txt", "r+")
f.write("naah man")
data = f.read()
print(data)
f.close()