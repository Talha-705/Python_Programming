# exponentional_distribution
# used for describing the time till next event that is like failure or succcess
# parameter: scale(inverse of rate(see lam position)),size

# sample of exponentional with 2.0 scale and 2*3 size
from numpy import random
b=random.exponential(scale=2,size=(2,3))
print(b)

# visualization
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.exponential(size=1000),hist=False)
plt.show()

# difference between exponential and poission
# poission desl with number of occourance n. how much for time?
# exponentional find probability of time between two events
