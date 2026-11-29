import numpy as np
# slicing in python means taking element from one given index to another index
# [start:end],[start:end:stop]

# for 1-D
# from 1 to  5
x=np.array([1,2,3,4,5,6,7,8,9])
# from 1 to  5
print(x[1:5])
# from 4 to end
print(x[4: ])
print(x[-4: ])
# step: you will use step value to determine the step of the slicing
print(x[2:8:2])
print(x[::2])
print(x[::3])
print(x[::-2])


# slicing of 2-D
x=np.array([[1,2,3,4,5],[6,7,8,9,10]])
#to print 7,8,9
print(x[1,1:4])
# gto access in both list
print(x[0:2 ,2])
# 2-D print from both, index 1:4
print(x[0:2 ,1:4])

# ellips(...,): used for string slicin/
# 3-D array
b=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(b[...,1]) # equal to b[::,1]
