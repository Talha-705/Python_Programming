 # Difference
 # use of diff() function
 # {1,2,3,4] would be [2-1,3-2,4-3]=[1,1,1]
import numpy as np
b=np.array([10,15,24,3,5])
print(np.diff(b))
print("")


b=np.array([10,15,24,3,5])
c=np.array([2,3,4,5,6])
print(np.diff([b,c]))
print("")

