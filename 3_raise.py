# Exercise 3: Using raise to create a custom error
# ------------------------------------------------
# Define a function check_age(age) that:
# - verifies if age is a positive integer
# - if not, raises ValueError("Age must be a positive integer!")
# - if valid, returns True
#
# Then, inside a try block, ask the user for an age,
# convert it to an integer, and validate it using check_age().


# Sample Input:
# Enter your age: 25
#
# Sample Output:
# Age accepted.
#
# Sample Input (Error):
# Enter your age: -5
#
# Sample Output:
# Error: Age must be a positive integer!

# write your code here:

# Sample Input:
# Please type in a number: seven
# Please type in a number: -3
# Please type in a number: 8
#
# Sample Output:
# You must type in an integer between 5 and 10
# Attempt processed.
# You must type in an integer between 5 and 10
# Attempt processed.
# Attempt processed.
# You typed in: 8

# write your code here