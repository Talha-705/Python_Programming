import numpy as np
#copy()
# change in coppy cant change in original
b=np.array([1,2,3,4,5])
b1=b.copy()
print(b)
print(b1)
print("")

# change in copy b1
b=np.array([1,2,3,4,5])
b1=b.copy()
b1[0]=32
print(b)
print("copy",b1)
print("")

# view()
# view create shellow copy.mean one array and two ways.
# change in view also change in origional

# change in copy b1
b=np.array([1,2,3,4,5])
b1=b.view()
b1[0]=20
print(b)
print("view",b1)
print("")