'''If-elif'''


# Whenever you have to apply conditions for more than two scenarios , in that case you can use the if - elif statement. 
# Example:
a = int(input("Enter your Number: "))
b = int(input("Enter another number: "))

if (a > b):
    print("a is bigger than b", a)
elif (b > a):
    print("b is bigger than a", b)
else:
    print("Both Values are equal")
# ____________________________________________
'''Grade Example:'''
a = int(input("Enter Student Marks"))

print("Student Grade")

if(a > 90):
    print("Grade A+")
elif(80 < a < 89):
    print("grade A")
elif(70 < a < 79):
    print("grade B+")
elif(60 < a < 69):
    print("grade B")
else:
    print("Grade F")

