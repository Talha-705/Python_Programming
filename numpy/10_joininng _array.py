import numpy as np
# array joining
# 1-D array joining with the use of concatenation
b=np.array([1,2,3,4])
b1=np.array([5,6,7,8])
c=np.concatenate((b,b1))
print(c)
print(" ")

# 2-D array joining with the use of concatenation on row(axis=1)
b=np.array([[1,2,3],[4,5,6]])
b1=np.array([[7,8,9],[10,11,12]])
c=np.concatenate((b,b1),axis=1)
print(c)
print(" ")
#
# 1-D array joining with the use of stack
b=np.array([1,2,3,4])
b1=np.array([5,6,7,8])
c=np.stack((b,b1),axis=1)
print(c)
print(" ")
# #
# #
# 2-D array joining with the use of stack
b=np.array([[1,2,3],[4,5,6]])
b1=np.array([[7,8,9],[10,11,12]])
c=np.stack((b,b1),axis=1)
print(c)
print(" ")
# #
# 1-D array joining with the use of hstack along with row:
b=np.array([1,2,3,4])
b1=np.array([5,6,7,8])
c=np.hstack((b,b1))
print(c)
print(" ")
# #
# 2-D array joining with the use of hstack along with row:
b=np.array([[1,2,3],[4,5,6]])
b1=np.array([[7,8,9],[10,11,12]])
c=np.hstack((b,b1))
print(c)
print(" ")

# 1-D array joining with the use of vstack along with column:
b=np.array([1,2,3,4])
b1=np.array([5,6,7,8])
c=np.vstack((b,b1))
print(c)
print(" ")
#
# 2-D array joining with the use of vstack along with column:
b=np.array([[1,2,3],[4,5,6]])
b1=np.array([[7,8,9],[10,11,12]])
c=np.vstack((b,b1))
print(c)
print(" ")
#
# 1-D array joining with the use of dstack along with hight(depth):
b=np.array([1,2,3,4])
b1=np.array([5,6,7,8])
c=np.dstack((b,b1))
print(c)
print(" ")


