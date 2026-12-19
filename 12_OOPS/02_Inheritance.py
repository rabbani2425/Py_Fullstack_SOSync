'''Inheritance'''

# => in this case a class is inherited by another class . 


# Real life example : ------------ 

# Grand Father : HP Petrol Pump

# Father : Family Restaurant

# Rohan :- 

# a child class can access each and every properties of Father class.


# Rohan has Brown eyes

# Rohan's child => Brown eyes

# ----------------------------------------------------------------- 


class Father():
                    restaurant = "Family Restaurant"
                    hotel = "Grand Hotel"

class Child():
                    child_first_assets = "KTM Bike"
                    child_second_assets = "Puma RS"

father_obj = Father()
child_obj = Child()

print(father_obj.restaurant)
# print(child_obj.restaurant)  ## it gives error

# ------------------------------------------------------------ 

# parent class 
class Father():
                    restaurant = "Family Restaurant"
                    hotel = "Grand Hotel"
# child class 
class Child(Father):
                    child_first_assets = "KTM Bike"
                    child_second_assets = "Puma RS"

child_obj = Child()

print(child_obj.restaurant)  ## Family Restaurant
print(child_obj.hotel)  ## Grand Hotel

# ------------------------------------------------------------ 

# Super class/ Parent class / Base class :- 
# => it is inherited by child class.


# sub classs / Child class / Derived class :- 
# => it inherits parnet class.


# ------------------------------------------------------------------------- 

'''Types of Inheritance:-'''
#  1. Single Inheritance
#  2. Multiple inheritance
#  3. Multilevel Inheritance 
#  4. Hierarchical inheritance
#  5. Hybrid Inheritance
# ____________________________________________ 

'''1.Single Inheritance:-'''
#  => in this case a sub class inherits only one super class.

'''Example :- '''

class parent():
                    restaurant = "Family Restaurant"
                    hotel = "Grand Hotel"

class Child(parent):
                    child_first_assets = "KTM Bike"
                    child_second_assets = "Puma RS"

child_obj = Child()

print(child_obj.restaurant)
print(child_obj.hotel)
print(child_obj.child_first_assets)
print(child_obj.child_second_assets)
# ____________________________________________ 




# Note:-  there are 2 types of classes :-
#  1. Super class / Base class / Parent class
#  2. Sub class / Derived class / Child class 


#  1. Super class => this is inherited by sub class.
#  2. sub class => it inherits the super class.

# ____________________________________________ 
'''2.Multiple Inheritance:-'''
#  => in this case a sub class inherits more than one super class.

'''Example :- '''

class Parent1():
                    Car = "Swift"
                    Bike = "Splendar"

class Parent2():
                    restaurant = "Family Restaurant"
                    hotel = "Grand Hotel"

class Child(Parent1, Parent2):
                    child_first_assets = "KTM Bike"
                    child_second_assets = "Puma RS"

child_obj = Child()

print(child_obj.restaurant) ## Family Restaurant
print(child_obj.hotel) ## Grand Hotel
print(child_obj.Car) ## 
print(child_obj.Bike) ## Splendar
# ____________________________________________ 
'''3.Multilevel Inheritance:-'''
class GrandFather():
                    Car = "Swift"
                    Bike = "Splendar"

class Father(GrandFather):
                    restaurant = "Family Restaurant"
                    hotel = "Grand Hotel"

class Child(Father):
                    child_first_assets = "KTM Bike"
                    child_second_assets = "Puma RS"

Child_obj = Child()
print(Child_obj.child_first_assets)
print(Child_obj.hotel)
print(Child_obj.Car)
# ____________________________________________ 
