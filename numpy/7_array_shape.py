import numpy as np
# Array shape: the shape of array is the number of element in each dimension
# create 1-D array and check dimension
b=np.array([1,2,3,4])
print(b.shape)
print("  ")

# create 2-D array and check dimension
b=np.array([[1,2,3,4],[5,6,7,8]])
print(b.shape)
# (2,4) here 2 is dimensions and 4 is element
print("  ")

# create 3-D array and check dimension
b=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(b)
print(b.shape)
print(b.ndim)
print("  ")

# create 5-D array and check dimension
b=np.array([1,2,3,4,5],ndmin=5)
print(b)
print(b.shape)
print(b.ndim)
