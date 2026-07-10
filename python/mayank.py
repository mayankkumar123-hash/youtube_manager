# print("chai aur python")

# def chai(n):
#     print(n)

# chai("lemon tea")

# chai_one = "lemon tea"
# chai_two = "ginger tea"
# chai_three = "masal tea"

# chai = "Lemon Tea"
# first_char = chai[0]
# print(first_char)

# slice_chai = chai[0:4]
# >>> print(slice_chai)
# Lemo
# >>> chai[0:4]
# 'Lemo'
# >>> chai[-1]
# 'a'
# >>> num_list = "0123456789"
# >>> num_list[:]
# '0123456789'
# >>> num_list[:7]
# '0123456'
# >>> num_list[0:7:2]
# '0246'
# >>> num_list[0:7:3]
# '036'
# >>> num[0:7:3]
# Traceback (most recent call last):
#   File "<python-input-14>", line 1, in <module>
#     num[0:7:3]
#     ^^^
# NameError: name 'num' is not defined. Did you mean: 'sum'?
# >>> num_list[0:6:-1]
# ''

# chai = "Lemon Tea"
# print(chai.lower())
# print(chai.upper())

# chai = "Masala Tea    "
# striping is used in python just ti=o remove extra spaces from the string
# print(chai.strip())

# print(chai.replace("Masala", "Lemon"))

# print(chai)

# chai = "Lemon ,Ginger, Masala, Mint"
# print(chai.split())
# print(chai.split(" | "))

# chai = "Masala Tea"
# print(chai.find("chai"))
# print(chai.find("Tea"))

# chai = "Masala Chai Chai Chai Chai Chai"
# print(chai.count("Chai"))

# chai_Type = "Masala"
# quantity = 2
# order = "I ordered {} cups of {} chai"
# print(order)

# print(order.format(quantity, chai_Type))
# order.format is used to substitue blank strings to the order String

# chai_variety = ["Lemon","Masala","Ginger"]
# print(chai_variety)
# print("".join(chai_variety))
# print(" ".join(chai_variety))
# print("&".join(chai_variety))
# print("~".join(chai_variety))

# chai = "Lemon Tea"
# print(len(chai))
# for letter in chai:
#     print(letter)

# chai = "He said, \"Masala chai is awesome\" "
# print(chai)

# chai = "Masala\nChai"
# print(chai)
# \n is used to print anything in a string to its next line in a string

# chai = r"Masala\nchai" #r -> raw string is used to print string as usual
# print(chai)

# chai = "c:\user\pwd" #here not used r-> raw 
# so, error has occured
# print(chai)

# chai = r"c:\\user\\pwd\\"
# print(chai)

# chai = r"c:\user\pwd"
# print(chai)

# chai = "c:\\user\\pwd"
# print(chai)

# chai = "Masala chai"
# print("Masala" in chai)
# print("Lemon" in chai)

# lists in python
# tea_varieties = ["black","Green","Oolong","White"]
# print(tea_varieties)
# print(tea_varieties[0])
# print(tea_varieties[1])
# print(tea_varieties[-1])
# print(tea_varieties[1:3])
# print(tea_varieties[1:3])
# print(tea_varieties[:2])
# print(tea_varieties[2:])

# tea_varieties[3] = "Herbal"
# print(tea_varieties)
# tea_varieties.append("Lemon")
# # tea_varieties[1:2] = "Lemon"
# print(tea_varieties)

# tea_varieties[1:2] = ["Lemon"]
# print(tea_varieties)

# for loop in python
# for tea in tea_varieties:
#     print(tea , end="-")

# if "Oolong" in tea_varieties:
#     print("I have Oolong Tea")

#     tea_varieties.append("Oolong")


# print(tea_varieties)

# tea_varieties.remove("black")

# print(tea_varieties)

# tea_varieties.insert(1, "gravy")
# print(tea_varieties)

# tea_varieties_copy = tea_varieties   #it copies tea_varieites at the same location 
# print(tea_varieties)

# tea_varieties_copy = tea_varieties.copy() #can be mutable
# print(tea_varieties)

# print(tea_varieties_copy)

# squared_num = [x**2 for x in range(10)]
# print(squared_num)

# cube_num = [y**3 for y in range(5)]
# print(cube_num)

# print(range(10))

# dictionary in  python

# chai_types = {"Masala": "spicy", "Ginger": "Zesty","Green": "Mild"}
# print(chai_types)

# chai_types["Green"] = "Fresh"
# print(chai_types)

# for chai in chai_types:
#     print(chai, chai_types[chai])  #prints key value pairs 

# for chai in  chai_types:
#     print(chai)  #prints only key of dictionary

# for key, value in chai_types.items():
#     print(key, value)

# if "Masala" in chai_types:
#     print("I have masala chai")


# chai_types["Earl Grey"] = "citrus"
# print(chai_types)

# chai_types.popitem()
# print(chai_types)

# del chai_types["Green"]
# print(chai_types)

# tea_shop = {
#     "chai": {"masala" : "spicy" , "Ginger":"Zesty"},
#     "Tea": {"Green":"Mild" ,"Black":"Strong"}
# }
# print(tea_shop)

# print(tea_shop["chai"])

# print(tea_shop["Tea"])
# print(tea_shop["Tea"]["Green"])

# squared_num = {x:x**2 for x in range(6)}
# print(squared_num)

# keys = ["Masala","Ginger","Lemon"]
# print(keys)

# default_value = "Delicious"
# new_dict = dict.fromkeys(keys, default_value)
# print(new_dict)

# new_dict = dict.fromkeys(keys,keys)
# print(new_dict)

#  tuples in python

# tea_types = ("Black","Green","Oolong")
# print(tea_types)

# print(tea_types[0])

# print(tea_types[-1])
# print(tea_types[1:2])

# tuples are immutable in python but there refernces can be change in it

# print(len(tea_types))

# more_tea = ("Herbal" , "EarlGrey")
# all_tea = more_tea + tea_types
# print(all_tea)

# if "Green" in all_tea:
#     print("I have green tea")

# more_tea = ("Herbal","Earl Grey","Herbal")
# print(more_tea.count("Herbal"))

# print(type(tea_types))

# problems solving in python

# userscore = input("Give me a score value :")
# print(userscore)

# # taking inout is taken as string value 
# userscore_in_int = int(userscore)
# print(userscore_in_int)

# question 1
# age = int(input("Enter age entered by user"))

# if age < 13:
#     print("Child")
# elif age < 20:
#     print("Teenager")
# elif age < 60:
#     print("Adult")
# else:
#     print("Senior")

# question 3
# age = int(input("Enter age of individual public"))
# day = "wednesday"

# price = 12 if age >= 18 else 8

# if day == "wednesday":
#     price = price - 2

# print("Ticket price for u is $", price)

# question 3
# score = int(input("Enter score by students:"))

# if score >= 101:
#     print("Please verify your grade again")
#     exit()

# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# elif score >= 60:
#     grade = "D"
# else:
#     grade = "F"
# print("Grade ", grade)

# question 4
# color = "pink"

# fruit = "Banana"

# if color == "Green":
#     print("Banana is Unripe")
# elif color == "Yellow":
#     print("Banana is Ripen")
# elif color == "Brown":
#     print("Banana is Overripe")
# else :
#     print("not a valid color of Banana")    

# question 4

# weather = input("Enter weather of ur area:")
# if weather == "Sunny":
#     print("Go for a walk")
# elif weather == "Rainy":
#     print("Better read a book")
# elif weather == "Snowy":
#     print("Build a snow")
# else :
#     print("Just Enjoy any Weather")

# question 6
# distance = int(input("Enter distance need to go: "))

# if distance < 3:
#     print("Better for Walk")

# elif 3 < distance < 15:
#     print("Better use a Bike")

# elif distance > 15:
#     print("Go via Car")
    
# question 7
# order_size = "Medium"
# extra_shot = True

# if extra_shot:
#     coffee = order_size + "Coffee with an extra shot"
# else:
#     coffee = order_size + "Coffee"
# print("Order: ", coffee)

# quetion 8
# password = "Secure3@Pass"
# password_length = len(password)

# if len(password) < 6:
#     strength = "Weak"
# elif len(password) <= 10:
#     strength = "Strong"
# else:
#     strength = "Strong"

# print("Password strngth is: ", strength)

# question 9
# pet_name = input("Enter pet name:")
# age = int(input("Enter age of ur pet:"))

# if (pet_name == "Dog" and age < 2):
#     print("Puppy food")
# elif (pet_name == "Cat" and age > 5):
#     print("Senior cat food")

# counting of postive numbers 
# numbers  = [1,-2,3,-4,5,-6,7,-8,9,-10]
# positive_number_count = 0
# for num in numbers:
#     if num > 0:
#         positive_number_count += 1
# print("Final count of a numbers is : ",positive_number_count);

# sum of even numbers
# n = 10
# sum_even = 0

# for i in range(1, n+1):
#     if i % 2 == 0:
#         sum_even += 1

# print("Sum of even number is :" ,sum_even)

# printing of multiplication of anumber
# number = 3

# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(number, 'x', i , '=' ,number *i)


# reverse a string using a loop
# input_str = "python"
# reversed_str = ""

# for char in input_str:
#     reversed_str = char + reversed_str

# print(reversed_str)

# find the non repeated character
# input_str = "teeter"

# for char in input_str:
#     print(char)
#     if input_str.count(char) == 1:
#         print("Char is: ",char)
#         break

# factorial calculator
# number = 5
# factorial = 1

# while number > 0:
#     factorial = factorial * number
#     number=  number - 1

# print("Fcatorial of naumber is : " ,factorial)
# while True:
#     number = int(input("Enter value b/w 1 and 10: "))
#     if 1 <= number <= 10:
#         print("Thanks")
#         break
#     else:
#         print("Invalid number Try again!")

# prime number checker
# number = 31

# is_prime = True

# if number > 1:
#     for i in range(2, number):
#         if number % i == 0:
#             is_prime = False
#             break

# print(is_prime)

# Check if all elements in alist are unique. If dulplicate is found,exit the loop and print the duplicate

# items = ["apple","banana","Orange","apple","mango"]

# unique_item = set()

# for item in items:
#     if item in unique_item:
#         print("Duplicate: ", item)
#         break
#     unique_item.add(item)

# Exponential backoff strategy
# implement an exponential backoff startegy that doubles the wait time between retries ,starting from 1 second,but stop after 5 seconds

# import time

# wait_time = 1
# max_retries = 5
# attempts = 0

# while attempts < max_retries:  #attempts < max_tries
#     print("Attempt", attempts, +1,"-wait time",wait_time)
#     time.sleep(wait_time)
#     wait_time *= 2
#     attempts += 1

# functions in python

# def square(number):
#     return number ** 2

# result = square(4)
# print(result)
# print(square(4))


# def  add(numOne,numTwo):
#     return numOne + numTwo

# print(add(9,3))

# polymorphism in python
# def multiply(p1,p2):
#     return p1*p2

# print(multiply(9,8))
# print(multiply(8,5))
# print(multiply(2,4))

# import math

# def circle_stats(radius):
#     area = math.pi * radius ** 2
#     perimeter = 2 * math.pi * radius
#     return area, perimeter

# a, c = circle_stats(3)
# print("Area: ",round(a,3),"Circumference: ",round(c,3))

# print(circle_stats(2))

# waf to greet a user .if no name is provided,it should greet with a default name

# def greet(name = "User"):
#     return "Hello, " + name + " !"

# print(greet("chai"))
# print(greet())

# lambda function in python
# cube = lambda x: x ** 3
# print(cube(9))

# waf that takes variable number of arguements and returns their sum
# def sum_all(*args): #in place of args we can place any word
#     print(*args) #returns as simple argument
#     print(args) #returns in the form of tuple in round braces
#     for i in args:
#         print(i * 2) 
#     return sum(args)

# print(sum_all(1,2))
# print(sum_all(1,2,3,4,5))
# print(sum_all(1,2,3,4,5,6,7,8))

# create a function that takes any number of keyword arguments and prints them in the format of key:value
# handling of key value pairs 


# def print_kwargs(**kwargs) :
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# print_kwargs(name="shaktiman", power="lazer")
# print_kwargs(name="shaktiman")
# print_kwargs(name="shaktiman",power="lazer",enemy="faglu")
# print_kwargs(rno=78,wconomy=90,name="faglsd")  #can take any arguements with key and value pairs


#  write a generator function that yields even numbers upto a specified limits

# def even_generator(limit):
#     for i in range(2,limit+1,2):
#         return i

# print(even_generator(10))

# def even_generator(limit):
#     li = [] 
#     for i in range(2, limit + 1, 2):
#         li.append(i)
#     return li
    

# print(even_generator(10))

# with yield keyword we can get each of its value pairs

# def even_generator(limit):
#     for i in range(2, limit + 1, 2): # 2->start ,limit+1 -> final value,2 -> jump value
#         yield i

# for num in even_generator(10):
#     print(num)

# create factorial of a no. using recursion
 
# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n-1)
    
# print(factorial(5))

# scopes in python/namespaces
# username = "chaiaurcode"

# def func():
#     # username = "chai"
#     print(username)

# print(username)
# func()

# x = 99

# def func2(y):
#     z = x + y
#     return z

# result = func2(1)
# print(result)

# def func3():
#     global x 
#     x = 88

# print(func3())

# print(x)

# def f1():
#     x = 88
#     def f2():
#         print(x)
#     return f2
# myResult = f1()
# myResult()

# def chaicoder(num):
#     def actual(x):
#         return x ** num
#     return actual

# f = chaicoder(2) #2 is passed as a reference to num
# g = chaicoder(3) #3 is passed as areference to num


# print(f(3)) #3 is passed as refernce to actual
# print(g(3)) #3 is passed as reference to actual

# print(f)
# print(g)

# oops 

# class Car:
#     brand = None
#     model = None

# my_car = Car()
# print(my_car)

# Create a Car classs with attributes like brand an dmodel.Then creates an instance of this class 

# class Car:
#     def __init__(self, brand,model):
#         self.brand = brand
#         self.model = model


# my_car = Car("Toyota", "Corolla")
# print(my_car.model)
# print(my_car.brand)

# my_car = Car("Tata","Harrier")
# print(my_car.model)
# print(my_car.brand)

# add a method to the Car class that displays the fulle name of the car (brand and model)

# class Car:
#     total_car = 0

#     def __init__(self, brand, model):
#         # self.brand = brand
#         self.__brand = brand #creates a private attributs with 2 underscores
#         self.__model = model
#         Car.total_car += 1

#     def get_brand(self):
#         return self.__brand + " !"

# # modify the Car class to encapsulates the brand attributes ,making it private ,and provides a getter method for it


#     def full_name(self): #method of class return fullname
#         return f"{self.__brand} {self.__model}"

#     def fuel_type(self):
#         return "Petrol or diesel"
    
#     # static methods are used to access through Class withour self paramter
#     @staticmethod 
#     def general_description():
#         return "Cars are means of transport"
    
#     #property decorators used to not change any attributes of class -> is used to fix property of attributes
#     @property 
#     def model(self):
#         return self.__model
    
    
# # create an electric car class that inherits from the car class and has an additional attribut batter_size(inheritance)

# class ElectricCar(Car):
#     def __init__(self,brand,model,battery_size):
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def fuel_type(self):
#         return "Electric charge"

# # Create two classes battery and engine,and let the electric Car class inherit from both ,demonstarting multiple inheritance

# class Battery:
#     def battery_info(self):
#         return "This is Battery"

# class Engine:
#     def engine_info(self):
#         return "This is engine"

# class ElectricCarTwo(Battery, Engine, Car):
#     pass

# my_new_Tesla = ElectricCarTwo("Tesla","Model S")
# print(my_new_Tesla.engine_info())
# print(my_new_Tesla.battery_info())



# my_Tesla = ElectricCar("Tesla","Model s","85kwh")

# # class inheritance and instance() function 
# # -> demonstarte the use of instance() to check if my_tesla is an u-instance of car and Electric Car

# # print(isinstance(my_Tesla, Car))
# # print(isinstance(my_Tesla, ElectricCar))


# # print(my_Tesla.model)
# # print(my_Tesla.full_name())
# # print(my_Tesla.__brand)
# # print(my_Tesla.get_brand())
# # print(my_Tesla.get_brand()) 
# # print(my_Tesla.fuel_type())

# # safari = Car("Tata","Safari")
# # safariThree = Car("Tata","Nexon")
# # print(safari.fuel_type())

# my_car = Car("Tata","safari")
# # my_car.model = "city"
# Car("Tata" , "Nexon")
 
# # print(my_car.model)
# # print(my_car.model())

 
# # print(Car.total_car)


# # my_car = Car("Toyota", "Corolla")
# # print(my_car.brand)
# # print(my_car.model)
# # print(my_car.full_name())
# # print(my_car.general_decription())

# print(Car.general_description())

# my_new_car = Car("Tata", "Safari")
# print(my_new_car.model)

# Timing function execution
# write a decorator that measures the time a function takes to execute
# import time

# def timer(func):
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"{func.__name__} ran in {end-start} time")
#         return result
#     return wrapper


# @timer
# def example_function(n):
#     time.sleep(n)

# example_function(2)
# Create a decorator to print the function name and the values of its arguements every time the function is called

# def debug(func):
#     def wrapper(*args, **kwargs):
#         args_value = ', '.join(str(arg) for arg in args)
#         kwargs_value =', '.join(f"{k}={v}" for k, v in kwargs.items())
#         print(f"caliing: {function.__name__} with args {args_value} and kwargs {kwargs_value}")

#         func(*args, **kwargs)

#     return wrapper

# @debug
# def hello():
#     print("hello")

# @debug
# def greet(name, greeting="Hello"):
#     print(f"{greeting}, {name}")

# greet("chai", greeting="hanji ")

# cache return values
# implement a decorator that caches the return values of a fuction,so that it's called with the same arguments ,the cached value is returned instead of re-executing the function

# import time

# def cache(func):
#     cache_value = {}
#     print(cache_value)
#     def wrapper(*args):
#         if args in cache_value:
#             return cache_value[args]
#         result = func(*args)
#         cache_value[args] = result
#         return result
#     return wrapper

# @cache
# def long_running_function(a, b):
#     time.sleep(4)
#     return a + b

# print(long_running_function(2, 3))
# print(long_running_function(2, 3))
# print(long_running_function(4, 3))






















# basic decorators
# def debug(func):
#     def wrapper():
#         func()
#         return func()
    
#     return wrapper

# @debug
# def hello():
#     print("hello")
# hello()
# returns arguments function as 
# hello(),#hello()





































 





 










     

















 






      





















































