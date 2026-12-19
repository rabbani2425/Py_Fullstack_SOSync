'''How To check the Even and Odd Number(Using Function)'''

# Modulus ("%") => it gives the remainder after performing the division operation.

'''Examples'''

# 17 % 2 => 1 
# 18 % 2 => 0   => this is even number
# 20 % 2 => 0   => this is even number
# 77 % 2 => 1

'''Condition :- '''
# N % 2 => if output == 0 , then this is even number otherwise this is an odd no.
'''Example:'''
def check_even_odd(my_num):
                    if (my_num % 2 == 0):
                                        print("this is even number :", my_num)
                    else: 
                                        print("this is odd number :", my_num)

check_even_odd(88)

check_even_odd(99)
check_even_odd(90)
# ____________________________________________
