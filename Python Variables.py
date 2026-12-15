"""
Variables in Python are used to store data values. A variable is created the moment you first assign a value to it.
Python has no command to declare a variable.
"""

name = "Sahil"

age = 18

qualification = "B.Tech"

"""CASTING IN PYTHON"""

# Casting Functions => We use the dataType(variable_to_convert) to cast a variable
# From one data type to another

print(str(age)) # int to str - prints 18

# To get the type of a variable , we use type() function

print(type(name)) # prints <class 'str'>

# Variable names are case-sensitive


"""NAMING RULES TO DEFINE VARIABLE"""

# 1] Variable names can only start with an alphabet or an underscore
# 2] Names can only contain A-Z, a-z, 0-9 or _
# 3] Variable names are case-sensitive

"""Assigning Multiple Values to Multiple Variables"""

name, age, qualification = "Sahil", 18, "B.Tech"


'''Assign one value to multiple variables'''
x = y = z = "Sahil"

"""Unpacking a Collection"""

# A collection can be a list, tuple or set. We can unpack the values of a collection into variables.

fruits = ["Apple", "Banana", "Mango"]

a, b, c = fruits

