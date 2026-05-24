str1 = "This is a string"
str2 = 'a'
str3 = '''this is a string
it is made in python''' #multi line strings
print(str3)

#we can use escape sequence characters as well
str4 = "this is a string\nand it is a slash n usage"
print(str4) #we can use \t as well for a tab usage

str4 = "Rachit"
str5 = "Baliyan"
final_str = str4 + str5
print(final_str)

#len(string name) is the function to find the length of any string
print(len(str4)) #empty spaces are also used in the counting of the length of string

#Indexing in Strings
#we can find indexing but also we cannot assign/mutate a string
# str[4] is valid but str[4] = "@" is not valid 

#There is an option for slicing in python
str = "RachitBaliyan"
print(str[0:4]) #gives Rach (4 is not included)
#str[0:4] is the same as str[:4] and [1:] is same as str[1:len(string)]

#slicing can also work on negative indexes.
"""
Basically,
str = apple
A, P,  , E = -5, -4, -3, -2, -1
now str[-3:-1]
means go from -3 till -1(not included)
answer = pl
"""

"""
String Functions





"""


#WAP using coniditonals - multiple of 7, greatest of three, greatest of four

