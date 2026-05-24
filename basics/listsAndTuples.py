#Array like structure for python
#list has many functions built in so we dont have to type it

m1 = 91.5
m2 = 93.2
m3 = 20

marks =  [91.5, 93.2, 20]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])

#Unlike c++ and java arrays, list can store any data type and not just similar data type
marks2 = ["Siddhant", 45, True]

#Lists are mutable, letsgo

marks2[2] = "False"
print(marks2)

"""Slicing is allowed in python as well
marks[1:3] will return marks[1] and marks[2] 


Negative indices are also similar to strings"""

"""List Method
list = [12, 34, 25, 37, 45]

list.append(4) #adds an element at the end
list.sort() #sorts the list in ascending order
list.sort( reverse = "True" ) #sorts in descending order
list.reverse()
list.insert(index, element) #adds an element at a particular index
list.remove(25) #removes the first occurence of an element
list.pop(idx) #removes the element at index

#Sorting also works on list = ["Apple", "Banana", "Cherry"]
"""

#TUPLES
tuple = (87, 77, 45, 24, 46)
#tup[0] = 77 #is not allowed
#Tuples is an immutable sequence of values
tup1 = ()
tup2 = (1, ) #Single value tuple
tup3 = (1,2,3)

"""Tuple Methods
Slicing is similar as strings and list

tup.index(element) returns the index of first occurence
tup.count(element) counts the total occurences

wap - 
1. take 3 input from user and store them in a list
2. to check a list contains a palindrome of elements
"""

#1
# list = []
# x = input("Enter your fav movie 1")
# y = input("Enter your fav movie 2")
# z = input("Enter your fav movie 3")

# list.append(x)
# list.append(y)
# list.append(z)
# print(list)

#2
#example = [1, 2, 3, 4, 1], [1, "abc", "abc", 1]
list1 = [1, "abc", "abc", 1]
