# SUMMATION
# LIKE addition but difference is adition is done between 2 Rargument where summation hapeen over n element
import numpy as np
# sum()
a=np.array([1,2,3])
b=np.array([1,2,3])
c=np.sum([a,b])
print(c)
print(" ")

# summation over axis: if specify axis=1, numpy will be sum the number in each array
a=np.array([1,2,3])
b=np.array([1,2,3])
c=np.sum([a,b],axis=1)
print(c)
print(" ")

# cummutative sum: cumsum(): means partially adding their element in array
# example [1,2,3,5] would be [1,1+2,1+2+3,1+2+3+4], [1,3,6,10]

a=np.array([1,2,3])
b=np.cumsum(a)
print(b)