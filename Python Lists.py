"Lists in python"

# Lists are used to store multiple items in a single variable

# Example

mylist = [10, 20, 30, 40, 50]

# Lists are one of the four built-in data types that are used to store a collection
# of data in a single variable.

# Create a list

thislist = ['apple', 'mango', 'banana']

"List Items"

# List Items are ordered, changable and allow duplicate values.
# List items are indexed with the first item at the 0th index
# Lists are ordered, meaning that they have a definite order
# Newly appended items will go at the last position of the list.

# There are some list methods that might change the order of the list, but in general the order doesn't change.

# We can add, change or remove items from the list after it has been created.

# Since lists are indexed, they can contain duplicate values (items with same value).

thislist = ['apple', 'mango', 'banana', 'mango', 'apple']

print(thislist)

"list Length"

# To get the length of a list (no of items), use the len() function

print(len(thislist))

# list items can be of any data type

list1 = ['abc', 1, True, 30]

# By python's perspective, list items are stored as objects with list data type

print(type(list1))


"Python Collections (Arrays)"

# There are four collection data types in python

# List
# Tuple
# Set
# Dict

"Accessing List Items"

# We can refer to an item in a list using []

# eg.

print(mylist[2]) # prints 3rd item of mylist

# While refereing, negative index means to start from the end.

"⚠️" # Note that in negative indexing, last item is at [-1] th position.
# 0 and -0 are same

print(mylist) # mylist = [10, 20, 30, 40, 50]
print(mylist[-0]) # Prints 10 
print(mylist[-1]) # Prints 50

# Range of indexes

# We can specify the range of the index to start and end by using [start:end] (end is exclusive)

print(mylist[1:4])

# Reverse indexing can be used in this case too

# Check if an item exists in a list

# To determine if an item is present in a list, we use the in keyword

thislist = ['apple', 'banana', 'kiwi']

if 'apple' in thislist:
    print("Yes! apple is there in the fruits list")


"Change list items"

# we can use the list item at the given index by directly accessing it by using it's index

# eg.

print(thislist)
thislist[0] = 'Mango'
print(thislist)

# With the help of range-indexing, we can even change a group of items

# eg.

thislist = ['Sahil', 'Tuffy', 'Pintu']

thislist[1:2] = ['Gattu', 'Sheru'] # The end index is not included.

print(thislist)

# Note: The length of the list will change when the number of items inserted does not match the number of items replaced.

# To insert new items without replacing any, we can use the insert() function

thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)

# Now watermelon will be inserted to second position, and the following items will be shifted 1 pos to right


# Append items to list - Appending means to add an item at the end of the list

print(thislist)
thislist.append("Orange")
print(thislist)

# .append inserts the new item at the end of the list.

# To add a new list at the end of one list, use extend() function

thislist.extend(mylist)

print(thislist)

# The extend() method not only does append lists, but tuples, sets and dicts work too. Any iterable object can be added

# Remove list items 

# The remove() function removes the specified list item from a list

thislist.remove('cherry')
print(thislist)


# if there are more than one occurences of the specified item, it removes the first occurence only

# If the item to be removed is not found, Python throws a ValueError: list.remove(x): x is not in list

# To remove the item at a specified index, we use the pop() function

thislist.pop(0) # Remove 0th index item

print(thislist)

# If index is not specified in the pop() function, it removes the last item of the list by default

# Alternatively, the del keyword also deletes the given item

# eg.

del thislist[0] # removes banana

# by writing only the name of the list, del can delete the entire list

del thislist

# Alternatively, to clear all the items from a list, we use the clear() method

print(list1)
list1.clear()
print(list1)


"Loop Through lists"

# We can iterate over a list by using the for-in loop

# Ex

print(mylist) # mylist contains numbers 10-50

for x in mylist: # Loop to print every item of the list individually
    print(x)

# In the loop, x is not the index, but the item of the list iteself.

# We can also loop by indexing using the for loop itself.

# while loop too can be used to iterate over the list. 


# Looping through lists using the List Comprehension

thislist = ['apple', 'banana', 'cherry']
[print(x) for x in thislist]

"List Comprehension"

# List comprehension offers a shorter syntax when we want to create a new list based on the values of an existing list.

# --> TO BE CONTINUED