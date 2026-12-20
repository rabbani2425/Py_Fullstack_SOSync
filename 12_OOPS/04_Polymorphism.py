'''Polymorphism:-'''


# Polymorphism is a greek word => POLY & MORPH , 

# Poly => Many 
# Morph => Forms

# Polymorphism => Many Forms 

# => There are 2 types of Polymorphism 
# a. Method Overriding / Runtime Polymorphism
# b. Method Overloading / Compile time Polymorphism

# NOte: Python does not support Method Overloading 

# a. Method Overriding / Runtime Polymorphism
# => it can be achieved by Method Overriding.
# ____________________________________________ 

'''Example :-'''

class Dog():
                    def sound(self):
                        print("Dog Voice")

class Cat():
                    def sound(self):
                        print("Cat Voice")

dog_obj = Dog()
dog_obj.sound()

# ------------------------------------------------------ 


class Gulam():
                    def Ankit_info(self):
                        print("He is my Bro")

class Vivek():
                    def Ankit_info(self):
                        print("He is my frnd")

Neha_obj = Gulam()
Neha_obj.Ankit_info()

Vivek_obj = Vivek()
Vivek_obj.Ankit_info()

# Note : Function or Method both are same thing.
# _____________________________________
