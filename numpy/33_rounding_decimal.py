# # Rounding  decimal
# # there are 5 ways of rounding off the decimal, truncate, fix,round, floor,fix

# import numpy as np
# # truncate: trunc(): rempove decimal and returns float number closest to zero
# print(np.trunc([-3.1666 ,3.6667]))
# print(" ")

# # fix() : same as trunc
# print(np.fix([-3.1666 ,3.6667]))
# print(" ")

# # rounding: around(): increment preceding digit or decimal by near to 1. if n>5=1, or n<5=0
# print(np.around(-3.16666,3))
# print(" ")

# # floor(): round off decimal to lower integer
# print(np.floor([-3.1666 ,3.6667]))
# print(" ")

# # ceil(): round off decimal to upper integer
# print(np.ceil([-3.1666 ,3.6667]))
# print(" ")
# # 