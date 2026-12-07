# import numpy as np
# # to check numpy version
# print(np.__version__)

# # create ndarray object
# #aaray object in numpy is called n
# darray
# # array()
# x=np.array([1,2,3,4,5])
# print(x)
# print(type(x))

# # create array with the use of tuple
# x=np.array((1,2,3,4,5))
# print(x)
# print(type(x))
# # create array with the use bdnof seet
# x=np.array({1,2,3,4,5})
# print(x)
# print(type(x))

# # dimensions in array
# #a dimensions in a array is a level of array depth (nested aray)
# # 0-D array: scalar, are the element in/ an array each balur in an array is a 0_D array
# a=np.array(42)
# print(a)
# # 1-D array
# # an aray that has 0-D as element is called uni_directional or 1-D
# b=np.array([4,5,6,7,8,9])
# print(b)

# # 2-D arrays: create 2-D array containing 2 arrays with certain values.
# c=np.array([[1,2,3],[1,2,3]])
# print(c)
# # 3-D
# # crate 3-D with the use of two 2-D arrays
# d=np.array([[[1,2,3,4],[5,6,7,8]],[[9,10,11,12],[13,14,15,16]]])
# print(d)
# print(d.ndim)

# # check dimension : ndim attribute
# print(d.ndim)

# # 5-D: create a dimension with 5 dimension and verify it is 5 dimension
# e=np.array([1,2,3,4,5],ndmin=5)
# print(e)
# print(e.ndim)


