# starter code
from enum import member

name  = "vansh"
age = 45
storage = 4.5

# print(name,age,storage)

# understand this
x = 10
y = x

x = 20
# print(x, y)

# Concept 2 (Data Types)
int_1 =  10

float_2 = 5.6

str_3 = "black square"

bool_4 = "True and False"

list_1 = [1,2,3,4,5]

tuples = (1,2,3,4,5)

sets = {1,2,3,4,5}

NoneType = type(None)

dict_1 = {"name": "vansh", "age": 19}

# Immutable: cannot be changed after creation
name = "Python"
name = name + " Mastery"
print(name)

# Mutable: can be change and modify after creation
files = ["a.txt", "b.txt"]
files.append("c.txt")
# print(files)

# an experiment
a = [1,2,3,4]
b = a

b.append(5)
print(a)
print(b)
# This is called aliasing

# New concept (Oprators)
arithmetic_operations = ["+", "-" , "*", "/"]
comparison_operations = ["==", "!=", ">", "<", ">=", "<="]
logical_operations = ["and", "or", "not"] # if both are true (AND) | if only one will be true use (OR) | not is easy-peasy
assignment_operations = ["=", "+=","-=", "*="]
membership_operations = ["in", "not in"]
identity_operations = ["is", "is not"]
bitwise_operations = ["and", "or", "not", "&", "|", "^", ">>", "<<", "~"]

# Type conversion
age = "20"
age= int(age)
print(age + 5)
