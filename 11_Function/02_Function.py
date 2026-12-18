'''Types of Function'''
#  1.Function With Parameters

# a. Default arguments
# b. Positional arguments

# 2.Function Without Parameters
# ____________________________________________ 
'''1. Function Without Parameter'''

# A function that does not take any input values.

'''Example'''
def print_all_std_name():
                    print("Neha")
                    print("ANkit")
                    print("Vivek")
                    print("Ashish")

print_all_std_name()
# ____________________________________________
'''2. Function With Parameter/Positional Argument'''
# A function that takes input values (parameters) and works on them.

'''Example'''
def sum_of_two_number(a,b):
                    print("the sum of a and b : ", a + b)
sum_of_two_number(20,28)
sum_of_two_number(20,280)
# ____________________________________________ 
'''Default Argument'''
# A parameter that has a default value.
# If no value is passed, the default value is used.

'''Example 1:-'''
def sum_of_two_number(a, b = 50):
                    print("the sum of a and b: ", a + b)

sum_of_two_number(20)
'''Example 2:-'''
def sum_of_two_number(a, b = 50):
                    print("the sum of a and b: ", a + b)

sum_of_two_number(20,89)
# ____________________________________________ 
