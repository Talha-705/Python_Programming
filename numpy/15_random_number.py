from numpy import random
# Random numer: it generate a random number that can't  be predicted by logically

# generate a random integer number from 0 to 100
b=random.randint(100)
print(b)
print(" ")

# generate a random float number via rand()
b=random.rand()
print(b)
print(" ")

# generate a 1-D integer array 0 to 100
b=random.randint(100, size=(5))
print(b)
print(" ")

# generate a 1-D float array 0 to 100
b=random.rand(5)
print(b)
print(" ")

# generate a 2-D integer array 0 to 100
b=random.randint(100, size=(3,5))
print(b)
print(" ")

# generate a 2-D float array 0 to 100
b=random.rand(3,5)
print(b)
print(" ")

# choice()
# generate a  random number from a given array
# 1-D
b=random.choice([3,5,2,8,9,7,6,1])
print(b)
print(" ")

#generate a random number from 2-D arraay
b=random.choice([3,5,2,8,9,7,6,1],size=(3,5))
print(b)
print(" ")

