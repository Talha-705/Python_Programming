# create own ufunc
# to create your own ufunc u have to define a fun like u do in normal function. then add it in numpy function with frompyfun()
# arguments: function, input,output

# own function for addition
import numpy as np
def myadd(x,y):
    return(x+y)
myadd=np.frompyfunc(myadd,2,1)
print(myadd([1,2,3,4],[5,6,7,8]))

# checkn is this ufunc or not
print(type(np.add))

# concate()
print(type(np.concat))

# use an if statement to check if the funcrion a ufunc oor not
if type(np.add)==np.ufunc:
    print("this is  a ufunc")
else:
    print("this is not a ufunc ")
