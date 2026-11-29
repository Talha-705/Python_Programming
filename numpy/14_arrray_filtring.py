import numpy as np
# array filtring: getting some element out of existing array and creating a new array is called filtring

# a boolean index of list is a list of boolean corresponding to index in array (True, False)

b=np.array([42,43,44,45])
c=[True,False,True,False]
d=b[c]
print(d)
print("")

# boolean array to find elements greaterthan 43
b=np.array([42,43,44,45])
c=[]
for i in b:
    if (i>43):
        c.append(True)
    else:
        c.append(False)
d=b[c]
print(c)
print(d)
print("")

# boolean array to find elements that are even
b=np.array([1,2,3,4,5,6,7,8])
c=[]
for i in b:
    if (i%2==0):
        c.append(True)
    else:
        c.append(False)
d=b[c]
print(c)
print(d)
print("")

# can also create filter directly from array.instead of loop
# boolean array to find elements greaterthan 43
b=np.array([42,43,44,45])
c=b>43
d=b[c]
print(c)
print(d)
print("")

# can also create filter directly from array.instead of loop
# boolean array to find elements that are even
b=np.array([1,2,3,4,5,6,7,8])
c=b%2==0
d=b[c]
print(c)
print(d)
print("")