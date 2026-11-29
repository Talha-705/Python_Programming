import numpy as np
# for 1-D
#a arry indexing is same as accessing an array element. start with 0 and second 1
x=np.array([1,2,3,4])
print(x[2])

# add third and fourth elemnt by indexing
x=np.array([1,2,3,4])
print(x[2]+x[3])

# 2-D
# accesing 2-D : it just as rows and columns
x=np.array([[1,2,3,4],[5,6,7,8]])
print("access 2nd element of first row",x[0,1])

print("access 3rd element of 2nd row",x[1][2])

# 3-D
x=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print("to print 6 element",x[0,1,2])
# to print 11
print("to access 11:",x[1][1][1])

