'''Encapsulation:-'''

# Encapsulation means wrapping data (variables) and methods (functions) into a single unit (class) and restricting direct access to some data. 

'''Usecase:-'''

# => by using this concept we can secure or protect our data. 

# there are three type of access specifier :-

# 1. Public  => FullName
# 2. Protected => Underscore ("_") => Example : _name
# 3. Private => Double Underscore ("__") => Example : __AtmPinNumber

# ------------------------------------------------------------------------- 


class Aman_info():
                    Aman_bank_acc_no = "12378"
                    Aman_ifsc_code = "PUNB8888"
                    __AmanBankBalance = "1000000"
                    __AmanAtmPin = "7777"
                    __AmanUpiPin = "7867"


Aman_obj = Aman_info()

print(Aman_obj.Aman_bank_acc_no)
print(Aman_obj.__AmanAtmPin)


# in Python protected access specifer does not support.

class Aman_info():
                    Aman_bank_acc_no = "12378"
                    Aman_ifsc_code = "PUNB8888"
                    __AmanBankBalance = "1000000"
                    __AmanAtmPin = "7777"
                    __AmanUpiPin = "7867"

                    def __AmanConfidentialData(self):
                                        print("this is confidential data")

Aman_obj = Aman_info()

print(Aman_obj.Aman_bank_acc_no)
# print(Aman_obj.__AmanAtmPin) ## it gives erro becs we can't access private member
Aman_obj.__AmanConfidentialData() ## it gives erro becs we can't access private member
