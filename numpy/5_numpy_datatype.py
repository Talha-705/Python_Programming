import numpy as np
# for check integer datatype
b=np.array([1,2,3,4,5,6,7])
print(b.dtype)
# for check sttring datatype
b=np.array(["banana",'mango','apple'])
print(b.dtype)

# creating a array defined a datatype
b=np.array([1,2,3,4,5,6,7], dtype="S")
print(b)
print(b.dtype)

# create an array with datatype and 4 byte
b=np.array([1,2,3,4,5,6,7], dtype="i4")
print(b  )
print(b.dtype)

# if a tyoe is given in which the element cant be casted then error generate.
# b=np.array(['a',1,2],dtype='i')
# print(b.dtype)

# astype() : used to convert data type
b=np.array([3.4,1.1,2.99])
c=b.astype('i')
print(c.dtype)

# astype() : used to convert data type
b=np.array([1,0,3])
c=b.astype('bool')
print(c)
print(c.dtype)

