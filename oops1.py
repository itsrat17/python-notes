# from abc import ABC, abstractmethod
# import math

# # Object-Oriented Programming (OOP) in Python

# # 1. Classes and Objects
# class Animal:
#     # Class attribute
#     species = "Unknown"

#     # Constructor (initializer)
#     #All classes have a function called __init__(), which is always executed when the object is being executed.
#     def __init__(self, name, age):
#         self.name = name    # Instance attribute
#         self.age = age

#     # Instance method
#     def speak(self):
#         print(f"{self.name} makes a sound.")

# # Creating objects (instances)
# dog = Animal("Buddy", 5)
# cat = Animal("Whiskers", 3)

# # Accessing attributes and methods
# print(dog.name)      # Buddy
# print(cat.age)       # 3
# dog.speak()          # Buddy makes a sound.

# # 2. Inheritance
# class Dog(Animal):
#     def speak(self):
#         print(f"{self.name} barks.")

# class Cat(Animal):
#     def speak(self):
#         print(f"{self.name} meows.")

# d = Dog("Rex", 4)
# c = Cat("Luna", 2)
# d.speak()            # Rex barks.
# c.speak()            # Luna meows.

# # 3. Encapsulation (private/protected attributes)
# class Person:
#     def __init__(self, name, age):
#         self._name = name      # Protected (convention)
#         self.__age = age       # Private (name mangling)

#     def get_age(self):
#         return self.__age

# p = Person("Alice", 30)
# print(p._name)        # Alice
# print(p.get_age())    # 30
# # print(p.__age)      # AttributeError

# # 4. Polymorphism
# animals = [Dog("Max", 2), Cat("Kitty", 1)]
# for animal in animals:
#     animal.speak()    # Calls appropriate speak() method

# # 5. Class Methods and Static Methods
# class MathUtils:
#     count = 0

#     @classmethod
#     def increment_count(cls):
#         cls.count += 1

#     @staticmethod
#     def add(a, b):
#         return a + b

# MathUtils.increment_count()
# print(MathUtils.count)      # 1
# print(MathUtils.add(2, 3))  # 5

# # 6. Special Methods (Magic/Dunder Methods)
# class Book:
#     def __init__(self, title):
#         self.title = title

#     def __str__(self):
#         return f"Book: {self.title}"

#     def __len__(self):
#         return len(self.title)

# b = Book("Python OOP")
# print(str(b))        # Book: Python OOP
# print(len(b))        # 11

# # 7. Properties (getter/setter)
# class Temperature:
#     def __init__(self, celsius):
#         self._celsius = celsius

#     @property
#     def celsius(self):
#         return self._celsius

#     @celsius.setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise ValueError("Temperature below absolute zero!")
#         self._celsius = value

# t = Temperature(25)
# print(t.celsius)     # 25
# t.celsius = 30

# # 8. Abstract Base Classes (abc module)

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return math.pi * self.radius ** 2

# circle = Circle(5)
# print(circle.area()) # 78.53981633974483

# # 9. Multiple Inheritance
# class A:
#     def foo(self):
#         print("A")

# class B:
#     def foo(self):
#         print("B")

# class C(A, B):
#     pass

# c = C()
# c.foo()              # A (Method Resolution Order)

# # 10. Composition
# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self):
#         self.engine = Engine()

#     def start(self):
#         self.engine.start()
#         print("Car started")

# car = Car()
# car.start()

# # OOP in Python enables code reuse, modularity, and abstraction.

# class Student:

#     #default constructor
#     def __init__(self):
#         print("x")

#     #Parameterised constructors
#     def __init__(self, fullName):
#         self.name = fullName
#         print("adding new tudent in Database...")

# s1 = Student()

"""Class and Object attributes
the object attributes (specific to that object of the class) must be declared using the self. (self and dot operator) in the __init__ function
the class attributes can be declared as a global variable in the class itself

object attribute has greater precedence than class attribute
"""

"""Methods :
methods are the functions that belong to an object"""
# creating class
# class Student:
#     def __init__(self, fullName, marks):
#         self.name = fullName
#         self.marks = marks

#     def hello(self):
#         print("hello", self.name)
    
#     def get_marks(self):
#         return self.marks

# s1 = Student("rachit", 97)
# s1.hello()
# print(s1.get_marks())

#wap to create a student class that takes name and marks of 3 subjects as argument in constructor. Then create a method to print the average
# class Student:
#     def __init__(self,name, m1, m2, m3):
#         self.name = name
#         self.marks1 = m1
#         self.marks2 = m2
#         self.marks3 = m3
#     def avg_of_three(self):
#         return (self.marks1+self.marks2+self.marks3)/3
    
# s1 = Student("Rachit", 90, 80, 70)
# print(s1.avg_of_three())

"""
now this, self is declared in non static def methods
how about some static methods?
they dont have a self parameter and they work on class level

class Student:
    @staticmethods #decorators = decorator allow us to wrap another function in order to extend the behavior of the wrappd function, without permanently modifying it
    def college():
        print("xyz college")

"""

#2 important pillars of oops
""" 1.Abstraction
2. Encapsulation
3. Inheritance
4. polymorphism



1. Abstraction = chhupa hua
basically, hiding the implementation details and only showing the user the essential features
2. Encapsulation = wrapping data and functions into a single unit(object) 
"""

#del keyword
# del s1.name
# del s1


#Private(like) attributes & methods
#private attributes are meant to be used only within the class and are not accessible outside the class
# to make an attribute private to the specific class, use the __ infront of the name
"""
example of private attribute
"""

# class Account:
#     def __init__(self, acc_num, acc_balance):
#         self.acc_no = acc_num
#         self.__balance = acc_balance

# acc_1 = Account(1024, "Rs. 120" )
# print(acc_1.acc_balance)

# Getters and Setters in Python

# In Python, getters and setters are used to access and modify private attributes of a class.
# The @property decorator is used to define a getter method, and @<property>.setter is used for the setter.

# class Account:
#     def __init__(self, acc_num, acc_balance):
#         self.acc_no = acc_num
#         self.__balance = acc_balance

#     @property
#     def balance(self):
#         # Getter method for __balance
#         return self.__balance

#     @balance.setter
#     def balance(self, amount):
#         # Setter method for __balance
#         if amount < 0:
#             raise ValueError("Balance cannot be negative") #valueError is raised when the type is correct but the value is invalid
#         self.__balance = amount

# acc_1 = Account(1024, 120)
# print(acc_1.balance)   # Access using getter
# acc_1.balance = 200    # Modify using setter
# print(acc_1.balance)
# acc_1.balance = -50  # This will raise ValueError


#Inheritance
# when one class(child/derived) derives the properties & methods of another class (parent/base)
# class Car:
#     ...

# class HyundaiCar(Car):
#     ...

# this is an example of single inheritance

#how about multi level inheritance?
# Base -> Derived -> Another Derived Class

#Multiple inheritance refers to 2 base classes giving their heritage to a derived class
# BaseClass1, BaseClass2 -> Derived Class


#Super method
# super() # lets us call the methods of the parent class

#Class methods
# a class method is bound to the class & receives the class as an implicit first argument.
#static methods are the methods used for methods that dont call any instance or class method


#basically, change attributes of the class.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print(self.radius * self.radius)

    def circum(self):
        print( 2* 3.14* self.radius)

circle1 = Circle(2)
circle1.area()
circle1.circum()
