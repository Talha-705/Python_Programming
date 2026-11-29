# GCD or HCF
# GCD (greater common denominator) HCF(highest common factor)

import numpy as np
 # HCF of below 2 numbers
a=6
b=9
c=np.gcd(a,b)
print(c)
print("")
# answer will be 3 because thah highest number  and both can be divided by (6/3=2 and 9/3=3)

# GCD of an array
a=np.array([20,8,16,32,36])
b=np.gcd.reduce(a)
print(b)