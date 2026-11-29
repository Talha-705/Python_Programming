# rayleigh distribution
# it is used in signal processing
#parameter: scale(S.D, how flat the distributation is default 1.0), size

from numpy import random
b=random.rayleigh(scale=2,size=(2,3))
print(b)

# visualzation

import matplotlib.pyplot as plt
import seaborn as sns

# sns.distplot(random.rayleigh(size=1000),hist=False)
# plt.show()

sns.distplot(random.rayleigh(scale=2,size=1000),hist=False)
plt.show()

# by default scale is 1

# chart will be same if df of chisquare and scale of rayleigh is same