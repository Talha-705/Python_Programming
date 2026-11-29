# # Binomial Distribution
# #  discreate dist- binary output
# # parameter: n(number of trails), p(probability), size=(shape returned array)
#
#
# # given 10 trails for a coin which will generate 10 data point
from numpy import random
b=random.binomial(n=10,p=0.5,size=10)
print(b)

# # visualization of binomial
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.binomial(n=10,p=0.5,size=1000), hist=True,kde=False)
plt.show()

# differene between normal and binomial
# normal(continuous), binomial(discreate)

# use 500 for bbinomial and under 100 size for normal

sns.distplot(random.normal(loc=50,scale=5,size=1000), hist=False,label="binomial")
sns.distplot(random.binomial(n=100,p=0.5,size=1000), hist=False,label="binomial")
plt.show()

sns.distplot(random.normal(loc=50,scale=5,size=78), hist=False,label="binomial")
sns.distplot(random.binomial(n=100,p=0.5,size=500), hist=False,label="binomial")
plt.show()