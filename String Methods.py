"String Methods"

# 1] Case Conversion 

"1. capitalize()"

# Turns first letter of the sentence capital

text = "hello world"
print(text.capitalize())

# Prints Hello world

"2. casefold()"

# Converts a string into lowercase. Mainly used for case-insensitive comparisons.

text = "HELLO SAHIL"
print(text.casefold())

# Prints hello sahil

"3. title()"

# Converts first letter of every word to uppercase.

text = "sahil manoj bendre"
print(text.title)

# Prints Sahil Manoj Bendre

"4. lower()"

# Converts all uppercase letters to lowercase

text = "PYtHON"
print(text.lower())

# Prints python

"5. upper()"

# Converts all lowercase letters to uppercase

text = "saHil"
print(text.upper())

# Prints SAHIL

"6. swapcase()"

# Converts each capital -> small & vice versa

text = "PyThOn"
print(text.swapcase())

# Prints pYtHoN

# 2] Searching Methods

"1. count()"

# Returns the no of occurences of a particular character or substring

text = 'banana'
print(text.count('a'))

# Prints 3

"2. find()"

# Returns the first index of the parameter passed. Returns -1 if not found

text = 'My Name Is Sahil'
print(text.find('S')) # Returns index of S
print(text.find('K'))  # Returns -1

"3. index()"

# Works just like find() but returns a ValueError if not found.

"4. rfind()"

# Searches for the occurence from right side and returns -1 if not found

"5. rindex()"

# WOrks just as rfind() but throws ValueError

"6. startswith()"

# Check whether the given string starts with a specified value.

# Returns True or False

text = "Python Programming"
print(text.startswith("Python"))

"7. endswith()"

# Checks whether the string ends with a specified value.

text = 'notes.py'
print(text.endswith('.py'))

# Returns true

# 3] String checking methods

"1. "