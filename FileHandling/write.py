#writing a new file : 
"""
f = open("hell.txt", "w")
w = f.write("hello world")
f.close()
"""

# another way of writing in a file : 
"""
with open("hell.txt", "w") as f:
    f.write("hello world again")
"""


# append karna ek niya line in an existing file:
"""
with open("hell.txt", "a") as f:
    f.write("\n main hoon gian")
"""

# w+ mode : write and read both
"""
with open("hell.txt", "w+") as f:
    f.write("\n hello there once again")
    f.seek(0) # move the cursor to the beginning of the file
    data = f.read()
    print(data)
"""


# a+ mode : append and read both
with open("hell.txt", "a+") as f:
    f.write("\n appending this line")
    f.seek(0)
    data = f.read()
    print(data)


# NOte - with keyword automatically closes the file after the indented block is executed
# so no need to explicitly close the file when using with keyword