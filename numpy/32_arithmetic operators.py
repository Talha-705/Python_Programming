# arithmetic operators
# by using ufunc additional arguent like where,dtype, and out
import numpy as np
#use add()
b=np.array([3,4,5,6,7,8])
c=np.array([4,5,6,7,8,2])
d=np.add(b,c)
print(d)
print(" ")

#use subtact()
b=np.array([3,4,5,6,7,8])
c=np.array([4,5,6,7,8,2])
d=np.subtract(b,c)
print(d)
print(" ")

#use multiply()
b=np.array([3,4,5,6,7,8])
c=np.array([4,5,6,7,8,2])
d=np.multiply(b,c)
print(d)
print(" ")

#use divide()
b=np.array([3,4,5,6,7,8])
c=np.array([4,5,6,7,8,2])
d=np.divide(b,c)
print(d)
print(" ")


#use power(): raise the value form 1st to power of 2nd
b=np.array([3,4,5,6,7,8])
c=np.array([4,5,6,7,8,2])
d=np.power(b,c)
print(d)
print(" ")

#use reminder() or mod(): return remiderof 1st corrosponding to the 2nd
b=np.array([15,17,19,49,65,9])
c=np.array([4,5,6,7,8,2])
d=np.remainder(b,c)
print(d)
print(" ")
# or
b=np.array([15,17,19,49,65,9])
c=np.array([4,5,6,7,8,2])
d=np.mod(b,c)
print(d)
print(" ")

# quotient and reminder: the divmod() return both quotient and remainder
b=np.array([15,17,19,49,65,9])
c=np.array([4,5,6,7,8,2])
d=np.divmod(b,c)
print(d)
print(" ")

#absolute() or abs()
b=np.array([-15,-17,-19,-49,-65,-9
            ])
d=np.absolute(b)
print(d)
print(" ")
