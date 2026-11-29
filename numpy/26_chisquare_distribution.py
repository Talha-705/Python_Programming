# chisquare_ distribution.py
 # used as a basis to verify hypothesis
 # parameter: df(ddegree of freedom),size

from numpy import random
b=random.chisquare(df=2,size=(2,3))
print(b)

# visualization
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.chisquare(df=1,size=(2,3)),hist=False)
plt.show()