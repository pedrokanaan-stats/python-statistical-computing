# VARIABLES

# In Python, a variable is an opaque pointer (reference) to an object; we cannot use pointer arithmetic,
# and reassigning a variable simply points it to a new object rather than modifying the original one in memory.

x = 10
y = x
y += 10

# y copies the x's reference to 10, and not the object.


# DATA TYPES

# int: 28 bytes

# float: 24 bytes

# bool: 28 bytes

# str: 49 bytes

# None: 16 bytes


# OPERATORS

# +

print(5 + 3)

# -

print(5 - 3)

# *

print(5 * 3)

# /

print(5 / 3)

# //

print(5 // 3)

# %

print(5 % 3)

# **

print(5 ** 3)


# PEP 8

# Variable	snake_case	count_lines
# Function	snake_case	mean_calc
# Method	snake_case	list.append
# Class	    PascalCase	BankAccount
# Constant	UPPER_SNAKE_CASE	MAX_TRIES
# Module	snake_case short	utils, parser
# Package	snake_case short,   numpy
# Private variable	        prefix _	_internal_cache
# Very private variable 	prefix __	secret
# Magical variable 	        __name__	__init__, __name__