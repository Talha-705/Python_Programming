# normal/gussian distribution
# random.normal()
# methods: loc()(mean), scale()(standard devoation , size

from numpy import random
import matplotlib.pyplot as plt
import  seaborn as sns

# generate normal size 2*3
b=random.normal(size=(2,3))
print(b)
print(" ")

# generate a random normal distribution of size 2*3 mean=1 and standard deviation 2

b=random.normal(size=(2,3),loc=1,scale=2)
print(b)
print(" ")

# visualization of normal distribution
# the curve of normal plot is also called bell curve
sns.distplot(random.normal(size=100),hist=False)
plt.show()