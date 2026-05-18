#Different types of sets in Python
#set of integers
my_set = {1,2,3}
print(my_set)

#set of mixed datatypes
my_set = {1.0, "Hello", 1, 2, 3}
print(my_set)

#No duplicates
my_set = {1,2,3,4,3,2}
print(my_set)

#set from a list
my_set = set([1,2,3,2,1])
print(my_set, "\n")

#remove a number
num_set = set([0,1,2,3,4,5])
print("Original set:")
print(num_set)
num_set.pop()
print("After removing one element from said set:")
print(num_set, "\n")