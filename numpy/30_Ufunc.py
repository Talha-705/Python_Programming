# ufunc
# stands for universal function and theey are actually numpy function that operates on the ndarray object
# ufunc also takes additional arguments like where, dtype and out

#vectorization: convert iterative statement into  a vector based statement.

# exxamlple without ufunc  we will use python built on function zip()
a=[1,2,3,4]
b=[5,6,7,8]
c=[]
for i,j in zip(a,b):
    c.append((i+j))
print(c)


# now with the ufunc
import numpy as np
a=[1,2,3,4]
b=[5,6,7,8]
c=np.add(a,b)
print(c)