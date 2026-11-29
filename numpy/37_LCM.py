
# LCM
# loweaat common multiple

import numpy as np
# LCM of two numbers
a=4
b=6
c=np.lcm(a,b)
print(c)
print("")

# LCM ion arrays
a=np.array([3,6,9])
b=np.lcm.reduce(a)  # reduce() method will use the ufunc, in this case the LCM functtion each element it reduce in 1_D
print(b)
print("")


# find LCM of all array where the array contain all integer from 1 to 10

a=np.arange(1,11)
b=np.lcm.reduce(a)
print(b)
