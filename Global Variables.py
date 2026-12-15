"""
    Global variables are the variables that are created outside of a function
"""

x = "Sahil" # This is a global variable

def myfunc():
    print("Hello " + x) # This will print the global variable x

myfunc() # Calling the function to print the global variable x

# Note
'''
    If we create a variable with the same name inside a function, it will be local and can only be used 
    inside that function. The global variable with the same name will remain unchanged.
'''

# To access a global variable inside a function, we can use the global keyword.

# eg.

def func():
    global x
    x = "SAHIL BENDRE"

# This function will change the value of the global variable x to "SAHIL BENDRE"

func() # Calling the function to change the value of the global variable x