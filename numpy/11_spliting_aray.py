# import numpy as np
# #array splitiong : opposite to joining breeks the array
# #
# # split 1-D into 3 parts
# b=np.array([1,2,3,4,5,6])
# b1=np.array_split(b,3)
# print(b1)
# print(" ")

# # split 1-D into 4 parts
# b=np.array([1,2,3,4,5,6])
# b1=np.array_split(b,4)
# print(b1)
# print(" ")

# # split into aray
# b=np.array([1,2,3,4,5,6])
# b1=np.array_split(b,3)
# print(b1[0])
# print(b1[1])
# print(b1[2])
# print(" ")
# #
# # spliting 2-D
# b=np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12],[13,14],[15,16]])
# b1=np.array_split(b,3)
# print(b1)
# #
# #spliting 2-D into three 2-D along with diagonals
# b=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
# b1=np.array_split(b,3,axis=1)
# print(b1)
# print(" ")

# # iterate solution using the hsplit:
# b=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
# b1=np.hsplit(b,3)
# print(b1)
# print(" ")