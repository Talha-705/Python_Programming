# import numpy as np
# # searching an array : can search an array for a bcertain element that get an index of value,
# # by using where()
# b=np.array([1,2,3,4,5,4,4])
# b1=np.where(b==4)
# print(b1)
# print("")

# # to find even value
# b=np.array([1,2,3,4,5,4,4])
# b1=np.where(b%2==0)
# print(b1)
# print("")

# # to find odd value
# b=np.array([1,2,3,4,5,4,4])
# b1=np.where(b%2==1)
# print(b1)
# print("")

# # search sorted(): perform binary search in array
# # find index where 7 can be insearted
# b=np.array([5,6,7,8,9])
# b1=np.searchsorted(b,7)
# print(b1)
# print("")
# # searach from right side
# b=np.array([5,6,7,8,9,10])
# b1=np.searchsorted(b,7,side='right')
# print(b1)
# print("")

# # how to search multiple values
# b=np.array([1,3,5,7,9])
# b1=np.searchsorted(b,[1,5,7])
# print(b1)
# print("")

# # how to search or inseart multiple values
# b=np.array([1,3,3,5,7,9])
# b1=np.searchsorted(b,[2,4,6])
# print(b1)
# print("")

