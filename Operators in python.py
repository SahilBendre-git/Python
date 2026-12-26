"Operators in python"

# Operators are used to perform operations on variables and values.

# eg.

print(10 + 5)

# Arithmetic Operators

"..rest are the same"

# Exponential

x = 2
y = 5

print(x ** y) #same as 2*2*2*2*2

# Division - returns a float

print(x / y)

# Floor division - returns an integer

print(x // y)

#the floor division // rounds the result down to the nearest whole number

# Assignment Operators

"""

=

+=

-=

*=

/=

%=

//= 

**=

&=

|=

^=

>>=

<<=

:=

"""

"The Walrus Operator"

# Python 3.8 introduced the := operator, known as the "walrus operator". It assigns values to variables as part of a larger expression:

numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")


"Python Ternary Operator"

# The ternary operator allows you to assign one value if a condition is true, and another if it is false:

# Example

num = 6

x = "Weekend" if num < 5 else "Workday"

print(x)

"Ternary Operator instead of elif"

num = 7

x = "Monday" if num == 1 else "Tuesday" if num == 2 else "Thursday" if num == 3 else "Other"

print(x)

"Python Logical Operators"

# Logical operators are used to combine conditional statements

# eg.

if num == 2 or num == 4:
    print("ok")
elif num == 9 or (num > 0 and num < 10):
    print("Number is 9 or between 0 and 10")

"Python Identity Operators"

# Identity operators are used to compare objects. Not if they are equal, but to check if both are the same objects.

"is" "is not"

# is returns true if both variables are the same objects

# is not returns true if both variables are not the same objects.


"Difference between is and =="

# is checks if both variables point to the same object in memory

# == checks if the values of both variables are equal.

"Python Membership opereators"

# Membership operators are used to test if a sequence is present in an object.

# in 

# not in

# Desc similar to is


# Not:- Membership operators also work with strings. Example-

x = "Hello World"

print("Hello" in x)

print("Sahil" not in x)

"Bitwise operators in python"

# Bitwise operators perform Binary operations between numbers

# 1] & - The AND Operator - performs binary AND between two numbers
# 2] | - The OR Operator - performs binary OR between two numbers
# 3] ^ - The XOR Operator - performs binary XOR between two numbers
# 4] ~ - The NOT Operator - Inverts the bits
# 5] << - The Binary left-shift operator
# 6] >> - The Binary Right-shift operator



