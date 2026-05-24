#Block of statement that performs a specific task

"""
def function_name(para1, para2):  #function definition
    #some work

    
function_name(arg1, arg2) #function_call """

# def avgOf3(a, b, c):
#     print((a+b+c)/3)

# avgOf3(3, 3, 3)

#Functions in python
#There are built in functions in python such as len(), print(), type(), range()
#There are user- defined functions

#we can pass default parameters to the function call as well
# def cal_prod(a, b=2):
#     print(a*b)
# cal_prod(5)

"""
WAF to print the length of the list( list is in the parameter)
WAF to print the elements of the list in a single line( list is in the parameter)
WAF to print the factorial of n(n is the parameter)
WAF to convert USD to INR
"""


# list = [23, 34, 34, 6, 4, 24, 68, 25]

# #1
# def find_len_of_list(list):
#     print(len(list))
# find_len_of_list(list)

# #2
# def print_single_line(list):
#     for i in list:
#         print(i, end = " ")

# print_single_line(list)

#3
# def fact(n):
#     facto = 1
#     for i in range(1, n+1):
#         facto *= i
#     print(facto)
# fact(5)


#Recursion
#prints n to 1 backwards

# def show(n):
#     if(n == 0):
#         return
#     print(n)
#     show(n-1)

# show(5)

#return n!

# def fact(n):
#     if( n == 0 or n ==1):
#         return 1
#     else:
#         return n * fact(n-1)
    
# print(fact(5))

#Write a recursive function to calculate the sum of n natural numbers
def sum(n):
    if(n == 0):
        return 0
    return sum(n-1) + n

print(sum(5))