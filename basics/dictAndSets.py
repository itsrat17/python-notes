dict = {
    "name" : "Rat", 
    "age" : 22, 
    "Marks" : [1, 5, 45],
    12 : 34
    #key can be anything that is immutable = tuples can also be a key
    #dictionaries are unordered, mutable and dont allow duplicate key 
    #dict["name"], dict["age"], works in dictionary
    #dict[key] = "Value" #to assign or add new
}

"""Lets talk about nested dictionaries
student = {
    "name": "Rachit",
    "age": 20,
    "marks": {
        "math": 90,
        "science": 85,
        "english": 88
    }
}

print(student["name"])              # Rachit
print(student["marks"]["math"])    # 90

"""

"""
Dictionary methods
dict.keys() #returns all the keys
dict.values() #returns all the values
dict.items() #returns all (key, value) as tuples
dict.get("key") #returns the value according to key
dict.update(newDict)

how are dict[key] and dict.get("key") different
d = {"a": 1, "b": 2}

print(d.get("a"))   #  1
print(d.get("c"))   #  None (no error) it is a safe way to move ahead
"""

#Sets
# Sets are unordered collections of unique, immutable elements.
# Sets do not allow duplicate values.
# Sets are mutable, but their elements must be immutable (e.g., numbers, strings, tuples).
# Sets are defined using curly braces {} or the set() constructor.
# Example:
# s = {1, 2, 3}
# s.add(4)
# s.remove(2)
# s.clear() clears the set(empties it basically)
# s.pop() removes a random value 
# print(s)

nums = {1, 2, 3, 4}
null_set = set()

#There are 2 more methods of sets
#set1.union(set2) returns a new set of combination of all unique values
#set1.intersection(set2)

"""
WAPs
1. store the following word meanings in a python dictionary
table: "a piece of furniture", "list of facts & figures"
cat: "a small animal"

2. you are given a list of subject for students. Assume one classroom is required for 1 subject, determine how many classrooms are needed
"python", "java", "c++", "python" -> turn into a set and print the length of the set is the answer

3.Wap to enter marks of 3 subjects from the userand store them in a dict,start with an empty dict& add one by one.
Use subject name as key & marks as value

4. Figure out a way to store 9 and 9.0 as seperate values in the set(Take help from built in data types)
"""

