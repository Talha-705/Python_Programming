# logistic Distribution:
# represente growth. it is basically very important in regression and neural network
# parameter: loc(mean- 0), scale(standard daviation 1), size


# generatr 2*3 of mean 1 and standard daviation 2
from numpy import random
b=random.logistic(loc=1,scale=2,size=(2,3))
print(b)

# visualization
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.logistic(size=1000), hist=False)
plt.show()

# both normal and logisic are identical same but area of logistic is same.
# prbability of logistic is very high. scale of both is almost same.