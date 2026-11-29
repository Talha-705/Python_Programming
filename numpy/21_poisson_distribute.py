# # piosson distributes:
# # it astemate how many time an event can happen
# # Parameter : lem(number of occourance or event), size
#
# #generate a random 1*10 distribute occourance 2
#
from numpy import random
# b=random.poisson(lam=2,size=10)
# print(b)
#
# # visualization
import matplotlib.pyplot as plt
import seaborn as sns
# sns.distplot(random.poisson(lam=2,size=1000),kde=False)
# plt.show()

# plot same fig both normal and poisson

sns.distplot(random.normal(loc=50,scale=7,size=1000),hist=False,label="Normal")
sns.distplot(random.poisson(lam=50,size=1000),hist=False,label="Normal")
plt.show()

# n*p==lam