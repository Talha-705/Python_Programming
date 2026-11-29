import numpy as np
# 1-D iteration
b=np.array([1,2,3,4,5])
for i in b:
    print(i)

print(" ")

# 2-D iteration
b = np.array([[1, 2, 3],[4,5,6]])
for i in b:
    print(i)

print(" ")
# iteration of eaach scalar element
b = np.array([[1, 2, 3],[4,5,6]])
for i in b:
    for j in i:
        print(j)

print(" ")

# 3-D iteration
b = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
for i in b:
    for j in i:
        for k in j:
            print(k)

print(" ")

# nditer() function : used of scalar iterating instead of loops
b=np.array([[[1,2],[3,4],[5,6],[7,8]]])
for i in np.nditer(b):
    print(i)
print(" ")
# example 2
b = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
for i in np.nditer(b):
    print(i)

print(" ")

# iterate with different steps of size
b=np.array([[1,2,3,4],[5,6,7,8]])
for i in np.nditer(b[: ,::2]):
    print(i)
