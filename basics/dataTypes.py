# integers, string, float, boolean , none
#in boolean, True and False are valid, true and false are not
#none is given where there should be no assignment

#Keywords
#reserved words in python that cant be named as variables

#python is a case sensitive language

#print sum
a = 20
b = 13
print(a+b)
print(a-b)

#Types of tokens -
#Punctuators - to organise sentence structure in programming
# (), {}, @, [], # etc.

#python is a typed langauge - Implicit typed, 

#String and numeric values can operate with *
a,b = 2,3
txt = '@'
print(a * txt * b)

#String and string can operate with +
a, b = "2",3
txt = "@" 
print( (a + txt)* b)

#Numerix values can work with all arithmetic operator
#Arithmetic expressions with int and float result in float
a, b = 2, 1.0
print(a*b)

#result of division operator results in float
#integer division(//) gives integer but is displayed as float

#result of a//b is same as floor(a/b)


#Remainder is negative when Only denominator is negative
a,b = -5,2
print(a%b)

a,b = 5,2
print(a%b)

a,b = 5, -2
print(a%b)

# - used for single line comments
""" this is a multi line
 comment"""

"""input in python

string input = name = input("name :")
int input = int(input("Age: "))
"""

#Conditional statements
"""if-elif-else
if(condition):
    statement1
elif(condition2):
    statement2
else:
    statementN
"""

#single line if statement/ ternary operator 
#food = input("Food :" ")
# eat = "yes" if food == "Cake" else "no"
#print(eat)

#basically, var = <value1> if <condition> else <value 2> OR statement1 if condition else statement2

"""
CLEVER IF

<var> = (false-value, true-value) [<condition]

age = int(input("age :"))
vote = ("yes", "no")[age<18]
"""

# types of operators
# arithmetic : +,-, *, /, %, **
# relational/comparison : ++, !=, >, < , >=, <=
# assignment operator : =, +=, -=, ...
#logical : not, and, or

"""

Type conversion = 
a,b = 1, 2.0
sum = a+b
type(sum) == float


Type casting 
a,b = 1,"2"
c = int(b)

"""

"""
input() = result of input() is always a str"""



a = int(input("Enter first number"))
b = int(input("Enter second number"))
x = a>b if True else False
print(x)

#better approach?
# a = int(input("Enter first number"))
# b = int(input("Enter second number"))
# print(a>=b)
