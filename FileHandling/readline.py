f  = open("hello.txt")
line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

line3 = f.readline()
print(line3)
f.close()


# readline() reads one line at a time from the file
# each time readline() is called, it reads the next line from the file
# if there are no more lines to read, it returns an empty string
# useful for reading large files line by line without loading the entire file into memory