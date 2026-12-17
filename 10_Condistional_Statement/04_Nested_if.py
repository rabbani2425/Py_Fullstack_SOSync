'''Nested if'''
# If a box inside another box = This box is called Nested if 
# ____________________________________________

'''Example 1:-'''
a = int(input("Enter Your age"))

if (a > 17):
    print("You are An adult and you are capable for voting")

    b = input("Enter your state: ")
    if (b == "Delhi"):
        print("You are capable for vote")
    else:
        print("You are not from Delhi")
else:
    print("You are not capable for vote")
# ____________________________________________

'''Example 2:-'''
age = 25
salary = 30000

if age >= 18:
    print("Age criteria satisfied")

else:
    print("Loan Rejected: Age must be 18 or above")
# ____________________________________________
'''Example 3:-'''

age = 25
salary = 30000

if age >= 18:
    print("Age criteria satisfied")

    if salary >= 25000:
        print("Loan Approved")
    else:
        print("Loan Rejected: Salary is too low")

else:
    print("Loan Rejected: Age must be 18 or above")

# ____________________________________________
'''Example 4:-'''

age = int(input("Hii ANkit! please enter your age: "))

if age >= 18:
    print("Age criteria satisfied")

    salary = int(input("Hii Ankit! please enter your salary:  "))

    if salary >= 25000:
        print("Loan Approved")
    else:
        print("Loan Rejected: Salary is too low")

else:
    print("Loan Rejected: Age must be 18 or above")
# ____________________________________________

age = 20
citizen = "INDIAN"

if age >= 18:
    print("Age criteria satisfied")

    if citizen == "INDIAN":
        print("You are eligible to vote in INDIA")
    else:
        print("You must be INDIAN  to vote ")

else:
    print("You are not eligible to vote because your age is below 18")
# ____________________________________________
'''Example 5:-'''
age = int(input("hii, please enter your age : "))


if age >= 18:
    print("Age criteria satisfied")
     
    citizen = input('hii, please type your citizenship: ')
    if citizen == "INDIAN":
        print("You are eligible to vote in INDIA")
    else:
        print("You must be INDIAN  to vote ")

else:
    print("You are not eligible to vote because your age is below 18")
# ____________________________________________
