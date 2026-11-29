import numpy as np
# reshaping array: means changing the array of an array. increase or decreaase dimensions
# like 1_D to 2-D or 3-D to 2-D
# 1-D to 2-D
b=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
b1=b.reshape(4,3)
print(b1)
print(" ")
b1=b.reshape(3,4)
print(b1)
print(" ")

# 1-D to 3-D
b=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
b1=b.reshape(2,2,3)
print(b1)
print(" ")
# when not know depth apply -1 for depth
b1=b.reshape(2,3,-1)
print(b1)
print(" ")

# reshape as coppy or view: it act as view
b=np.array([1,2,3,4,5,6,7,8])
print(b.reshape(2,4).base)
print(" ")

# flattening the array by converting in to 1-D
b=np.array([[1,2,3],[4,5,6]])
print(b.reshape(-1))
print(" ")

# 3-D in 1-D
b=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(b.reshape(-1))
