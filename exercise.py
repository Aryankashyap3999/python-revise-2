# # Exercise 1

# first_input = int(input("Enter the first number: "))
# second_input = int(input("Enter the second number: "))

# print("The sum of the two numbers is:", first_input + second_input)
# print("The difference of the two numbers is:", first_input - second_input)
# print("The product of the two numbers is:", first_input * second_input)
# if second_input != 0:
#     print("The quotient of the two numbers is:", first_input / second_input)
# else:
#     print("Cannot divide by zero.")
# print("The remainder of the two numbers is:", first_input % second_input)

# # Exercise 2

# input_string = input("Enter a string: ")
# print("First character of the string is:", input_string[0])
# print("Last character of the string is:", input_string[-1])
# print("Length of the string is:", len(input_string))
# print("reversed string is:", input_string[::-1])

# # Exercise 3

# """
#     What will this Python code print?

#     x = 10
#     x = "20"

#     print(x + "5") -> "205"
# """

# # Exercise 4

# mark = int(input("Enter your mark: "))

# if mark >= 90 and mark <= 100:
#     print("Grade: A")
# elif mark >= 80 and mark < 90:
#     print("Grade: B")
# elif mark >= 70 and mark < 80:      
#     print("Grade: C")
# elif mark >= 60 and mark < 70:
#     print("Grade: D")
# elif mark < 0 or mark > 100:
#     print("Invalid mark")
# else:
#     print("Grade: F")   


# # Exercise 5

# age = int(input("Enter your age: "))

# if age < 0:
#     print("Invalid age")
# elif age < 13:  
#     print("You are a child.")
# elif age < 18:
#     print("You are a teenager.")
# elif age < 60:
#     print("You are an adult.")
# else:
#     print("You are a senior citizen.")

# # Exercise 6

# """
#     values = [0, 1, "", "hello", [], [1, 2], None, False, True]

# for value in values:
#     if value:
#         print("Truthy:", value)
#     else:
#         print("Falsy:", value)

#     output: Falsy: 0
#     Truthy: 1
#     Falsy:
#     Truthy: hello
#     Falsy: []
#     Truthy: [1, 2]
#     Falsy: None
#     Falsy: False
#     Truthy: True
# """

# # Exercise 7

# custom_number = int(input("Enter a number: "))

# sum = 0

# for i in range(1, custom_number + 1):
#     sum += i
#     print(i)

# print("The sum of numbers from 1 to", custom_number, "is:", sum)

# Exercise 8

# users = [
#     {"name": "Aryan", "age": 22, "role": "developer"},
#     {"name": "Rahul", "age": 25, "role": "admin"},
#     {"name": "Neha", "age": 21, "role": "developer"},
#     {"name": "Aman", "age": 30, "role": "manager"},
# ]

# for user in users:
#     if user["role"] == "developer":
#         print(f"{user.get('name')}")

# highest_age = 0

# for user in users:
#     if user["age"] > highest_age:
#         highest_age = user["age"]
# print(f"The highest age is: {highest_age}")

# new_dict = {}

# for user in users:
#     new_dict[user["name"]] = user["role"]

# print(new_dict)

# developer_names = [user["name"] for user in users if user["role"] == "developer"]
# user_ages={user["name"]: user["age"] for user in users}

#Exercise 9

# users = [
#     {"name": "Aryan", "age": 22},
#     {"name": "Rahul", "age": 25}
# ]

# def get_user_info(*users):
#     print("User Information:", users)
#     for user in users:
#         print(f"Name: {user['name']}, Age: {user['age']}")

# get_user_info(*users)

# def divide(a, b):
#     try:
#         result = a/b
#         print(f"The result of {a} divided by {b} is: {result}")
#     except ZeroDivisionError:
#         print("Error: Cannot divide by zero.")
#     except TypeError:
#         print("Error: Invalid input type. Please provide numbers.")


#  Exercise 10

# from functools import wraps
# import time

# def timer(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         start_time = time.time()
#         func(*args, **kwargs)
#         end_time = time.time()
#         execution_time = end_time - start_time
#         print(f"Execution time of {func.__name__}: {execution_time:.6f} seconds")
#     return wrapper

# Exercise 11

def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i


