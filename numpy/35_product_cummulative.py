# Cummulative product
# product by prod()
import numpy as np
b=np.array([1,2,3,4])
print(np.prod(b))
print("")

# product of two arrays
b=np.array([1,2,3,4])
c=np.array([5,6,7,8])
print(np.prod([b,c]))
print("")

# product on axis
b=np.array([1,2,3,4])
c=np.array([5,6,7,8])
print(np.prod([b,c],axis=1))
print("")

# cummulative product: cumprod()
b=np.array([1,2,3,4])
print(np.cumprod(b))
print("")