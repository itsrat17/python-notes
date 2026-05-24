#Python can be used to perform operations on a file( read & write data )

"""
types of files
text files: .txt, .docx, .log, etc
binary files: .mp4, .mov, .png, .jpeg etc"""

# Opening a file in Python is done using the open() function.
# Syntax: open('filename', mode)
# Modes:
# 'r'  - Read (default), file must exist
# 'w'  - Write, creates file if not exists, truncates if exists
# 'a'  - Append, creates file if not exists, writes at end
# 'b'  - Binary mode (e.g., 'rb', 'wb')
# 'x'  - Create, fails if file exists
# 't'  - Text mode (default, e.g., 'rt', 'wt')
# '+'  - Update (read and write, e.g., 'r+', 'w+')

# # Example:
# file = open('example.txt', 'r')  # Opens file for reading

# # Always close the file after operations to free resources
# file.close()

# # Using 'with' statement is recommended as it auto-closes the file:
# with open('example.txt', 'r') as file:
#     data = file.read()  # Reads entire file content

# Reading methods:
# file.read(size) - Reads 'size' bytes (or all if omitted)
# file.readline() - Reads one line at a time
# file.readlines() - Reads all lines into a list

# Writing methods:
# file.write(string) - Writes string to file
# file.writelines(list_of_strings) - Writes list of strings

# For binary files, use 'b' mode:
# with open('image.png', 'rb') as f:
#     content = f.read()

# File attributes:
# file.name - Name of the file
# file.mode - Mode in which file was opened
# file.closed - True if file is closed

# Always handle exceptions when working with files
# try:
#     with open('example.txt', 'r') as f:
#         print(f.read())
# except FileNotFoundError:
#     print("File not found.")

# os and pathlib modules provide advanced file operations (deleting, renaming, etc.)

# f = open("demo.txt", "r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# f = open("demo.txt", "w")
# f.write("This is the new log that has been published into the file")
# f.write("\n use slash n for the new line that has to be added after the first write ")

#With syntax
# with open ("demo.txt", "r") as f:
#     x = f.read()
#     print(x)

#with automatically closes the files after doing its work

#Deleting a file
# import os
# os.remove("demo.txt")

# with open("demo1.txt", "r") as f:
#     data = f.read()
    
# x = data.replace("Java", "Python")
# print(x)

#The correct way to do it is to read the content first, update and then print the updated content
#wap to find if learning is present in the file or not


# word = "learning"
# with open("demo1.txt", "r") as f:
#     data = f.read()
#     if(data.find(word) == -1):
#         print("not found")
#     else:
#         print("Found")

# #this can also be written as
# word = "learning"
# with open("demo1.txt", "r") as f:
#       data = f.read()
#       if(word in data):
#             print("Found")
#       else:
#             print("not found")
#this is a better way of writing the syntax

# def check_line():
#     word = "Java"
#     data = True # we wrote this so we know until when to parse the data of the file
#     line_num = 1
#     with open("demo1.txt", "r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_num)
#             line_num += 1
#     return -1

# check_line()

#From a file containing numbers, seperated by comma, print the number of even numbers
count = 0
with open("demo1.txt", "r") as f:
    data = f.read()

#but this gives a string
# now we need individual numbers and now cast them in int
# now use the split method
# or split them using the ", " , before the comma everything is a number
    # num = ""
    # for i in range(len(data)):
    #     if(data[i] == ","):
    #         print(int(num))
    #         num = ""
    #     else:
    #         num += data[i]
    #this is the scratch way

    nums = data.split(",")
    for val in nums:
        if(int(val) %2 == 0):
            count+=1
print(count)
    
