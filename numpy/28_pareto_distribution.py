# pareto Distribution
# 80:20 ratio. 20% factors cause 80% outcomes or result
# parameter: a(shape) , size

from numpy import random
b=random.pareto(a=2,size=(3,5))
print(b)

# visualization
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.pareto(a=2,size=2000), kde=False)
plt.show()