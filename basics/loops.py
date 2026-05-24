# # While Loops in Python
# # A while loop repeatedly executes a block of code as long as a given condition is True.
# # Basic Syntax:
# # while condition:
    # code block

# # Example 1: Simple while loop
# count = 0
# while count < 5:
#     print("Count is:", count)
#     count += 1

# # Output:
# # Count is: 0
# # Count is: 1
# # Count is: 2
# # Count is: 3
# # Count is: 4

# # The loop runs as long as count < 5. The variable 'count' is incremented in each iteration.

# # Infinite Loop Example:
# # Be careful: if the condition never becomes False, the loop will run forever.
# # Uncomment the following lines to see an infinite loop (use with caution):
# # while True:
# #     print("This will run forever!")

# # Using break to exit a while loop
# n = 0
# while n < 10:
#     print(n)
#     if n == 5:
#         break  # Exit the loop when n is 5
#     n += 1

# # Using continue to skip to the next iteration
# x = 0
# while x < 5:
#     x += 1
#     if x == 3:
#         continue  # Skip the rest of the loop when x is 3
#     print("x is", x)

# # Using else with while loops
# # The else block executes when the condition becomes False (unless the loop is exited with break)
# y = 0
# while y < 3:
#     print("y:", y)
#     y += 1
# else:
#     print("Loop finished normally.")

# # Nested while loops
# i = 1
# while i <= 3:
#     j = 1
#     while j <= 2:
#         print(f"i={i}, j={j}")
#         j += 1
#     i += 1

# # Common mistakes:
# # - Forgetting to update the loop variable, causing infinite loops.
# # - Using assignment (=) instead of comparison (==) in the condition.

# # Summary:
# # - Use while loops when the number of iterations is not known in advance.
# # - Always ensure the loop condition will eventually become False, or use break to exit.

# # For Loops in Python
# # A for loop is used to iterate over a sequence (such as a list, tuple, string, or range).
# # Basic Syntax:
# # for variable in sequence:
# #     code block

# # Example 1: Simple for loop with range
# for i in range(5):
#     print("i is:", i)

# # Output:
# # i is: 0
# # i is: 1
# # i is: 2
# # i is: 3
# # i is: 4

# # Iterating over a list
# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print("Fruit:", fruit)

# # Using break to exit a for loop
# for num in range(10):
#     if num == 5:
#         break  # Exit the loop when num is 5
#     print(num)

# # Using continue to skip to the next iteration
# for x in range(5):
#     if x == 3:
#         continue  # Skip the rest of the loop when x is 3
#     print("x is", x)

# # Using else with for loops
# # The else block executes when the loop completes normally (not exited by break)
# for y in range(3):
#     print("y:", y)
# else:
#     print("Loop finished normally.")

# # Nested for loops
# for i in range(1, 4):
#     for j in range(1, 3):
#         print(f"i={i}, j={j}")

# Common mistakes:
# - Modifying the sequence while iterating over it.
# - Forgetting the colon at the end of the for statement.

# Summary:
# - Use for loops when you want to iterate over a sequence or a known range of values.
# - Use break and continue to control the flow inside the loop.

#range(start?, stop, step?)
#start can be 0 by default and step can be +1 by default
# for i in range(1, 101):
#     print(i)

# for i in range(100, 0, -1):
#     print(i)

# name = "Rachit Baliyan"
# for x in name:
#     if(x == "i"):
#         print("I found")
#         break
#     print(x)

# nums = [1, 4, 9, 16, 25, 35, 49, 64, 81, 100]
# x = 49
# index = 0
# for i in nums:
#     if(i == x):
#         print("element found at index", index
#               )
#     index+= 1

# n = int(input("Enter the number: "))
# for i in range(1, 11):
#     print(n * i)
    
# n = int(input("enter the number"))
# i = 0
# sum = 0
# while( i< n+1):
#     sum = sum+ i
#     i+= 1
# print(sum)