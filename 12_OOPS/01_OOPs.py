'''Python OOPs Concepts:-'''
# it stands for Object Oriented Programming Language. 
# it uses class and object. 
# C Language does not support OOPS programming.
# C++, java, Python, Javascript, and PHP support OOPS programming

# ____________________________________________
'''There are 4 pillars in OOPS:-'''

''' 1. Inheritance
    2. Polymorphism
    3. Abstraction
    4. Encapsulation'''
# ____________________________________________
'''What is class?'''
# it's a collection of some instance variable or instance Function.
# it's a collection of instance vairble and instance member.
'''Example: '''
my_name = "RIshi"
roll_no = 12

print(my_name)
# ____________________________________________
''' Example 1: '''

class Btech():
                    branch_name = "CSE"
                    strength = "110"


# print(branch_name)
print(Btech.branch_name)
# ____________________________________________

class Btech():
                    branch_name = "CSE"
                    strength = "110"

btech_obj = Btech()

# here btech_obj is an object of Btech() class .

print(btech_obj.branch_name)
# ____________________________________________

class Btech():
                    branch_name = "CSE"
                    strength = "110"

btech_obj = Btech()


print(btech_obj.branch_name)
print(btech_obj.strength)
# ____________________________________________

class Btech():
                branch_name = "CSE"
                strength = "110"

                def btech_function(self):
                    print("this is the best degree for Engineers")

btech_obj = Btech()

print(btech_obj.branch_name)
print(btech_obj.strength)

# btech_function()  ## it gives error 
# ____________________________________________

class Btech():
                branch_name = "CSE"
                strength = "110"

                def btech_function(self):
                    print("this is the best degree for Engineers")

btech_obj = Btech()

print(btech_obj.branch_name)
print(btech_obj.strength)

btech_obj.btech_function() 
# ____________________________________________ 
