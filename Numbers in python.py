# There are 3 main numeric data types in python

# 1. Integers (int) => Whole numbers, positive or negative, without decimals, of unlimited length.
# 2. Floating Point Numbers (float) => Numbers, positive or negative, containing one or more decimals.
# 3. Complex Numbers (complex) => Numbers, positive or negative, containing a real and imaginary part.

# eg.

x = 5 

y = 3.14

z = 2 + 3j

# or

z = 3j

# or

z = complex(2, 3)

"""Type conversion in python"""

a = float(x)

b = int(y)

c = complex(x)

# Note:- Complex numbers can not be converted another number type. 
# If you try to convert a complex number into another number type, it will raise an error.


"""Random Number Generation in python"""

# Python has a built-in module called random that can be used to generate random numbers.

import random

print(random.randrange(1, 10)) # Generates a random number between 1 and 10 (inclusive of 1, exclusive of 10)

