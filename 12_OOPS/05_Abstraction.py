'''Abstraction:-'''

# => it is used for security purpose.

'''Abstract class :-'''
# => it is necessary to exist at least one abstract method in the Abstract class.

'''Abstract Method :-'''
# => it has no definition , the definition of abstract method is defined in another class.

## pass => Do nothing

'''Example :- '''

from abc import ABC, abstractmethod

class Ankit_bank_info():

                    @abstractmethod
                    def payment_method(self):
                                        pass

class Ankit_pay_functionality(Ankit_bank_info):

                    def payment_method(self):
                        print("He is using Paytm")

Ankit_obj = Ankit_pay_functionality()
Ankit_obj.payment_method()

# _____________________________________
