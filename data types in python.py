"""Data types in python"""

# Numeric type

"""
    1] int
    2] float
    3] complex
"""

# Text Type - str

# Sequence type

"""
    1] list
    2] tuple
    3] range
"""

# Mapping type - dict

# Set type - set, frozenset

# Boolean type - bool

# binary type - bytes, bytearray, memoryview

# None type - NoneType

# List taken from W3Schools python guide #

"""Syntax of data types in python"""

name = "Sahil Bendre" # string data type

age = 18 # integer data type

temperature = 36.6 # float data type

comp = 2 + 3j # complex data type

fruits_list = ["apple", "banana", "cherry"] # list data type

fruits_tuple = ("apple", "banana", "cherry") # tuple data type

fruits_range = range(6) # range data type

fruits_dict = {"name": "apple", "color": "red"} # dictionary data type

fruits_set = {"apple", "banana", "cherry"} # set data type

fruits_frozenset = frozenset({"apple", "banana", "cherry"}) # frozenset data type

flag = True # boolean data type

x = None # None data type



"""IMPORTANT POINTS TO BE COVERED"""

'''

1] Remember all the grouped data types in python

2] Difference between grouped data types in python

'''



# Declaring the data types in python


x = str("Hello World") # str

x = int(20) # int

x = float(20.5) # float

x = complex(1j) # complex

x = list(("apple", "banana", "cherry")) # list

x = tuple(("apple", "banana", "cherry")) # tuple

x = range(6) # range

x = dict(name="John", age=36) # dict

x = set(("apple", "banana", "cherry")) # set

x = frozenset(("apple", "banana", "cherry")) # frozenset



# Note

# There are 6 group data types in python

'''
    1. list
    2. Tuple
    3. range
    4. dict
    5. set
    6. frozenset
'''

"""

1] List

- List is an ordered, mutable collection of data that allows duplicate values.

eg. list = [1, 2, 3, 4, 5]

2] Tuple

- A tuple is an ordered, immutable collection that allows duplicate values.

eg. tuple = (1, 2, 3, 4, 5)

3] Range

- Range represents an immutable sequence of integers, commonly used in loops.

- Generates numbers based on start, stop, and step values. range(start, stop, step)

i = range(1, 10) # generates numbers from 1 to 9

eg. i = range(1, 10, 2) # generates numbers from 1 to 9 with a step of 2

4] dict

- A dictionary stores data in key-value pairs, where each key is unique and maps to a specific value.

- It is mutable and unordered.

eg. student = {
    "name": "Sahil",
    "Age": 18,
    "Occupation": "Student",
    "branch": "Computer Science"
}

5] Set

- A set is a mutable unordered collection of unique elements.

- Elements cannot be repeated.

- Does not support indexing or slicing.

- Supports mathematical operations like union, intersection, difference, and symmetric difference.

eg. numbers = {1, 2, 3, 4, 5}

6] frozenset

- Frozenset is an immutable version of a set.

number = frozenset({1, 2, 3, 4, 5})

"""