# uniform distribution:
# only made for probability(p)
# parameters: a(lower boundry 0.0), b(upper boundries- 1.0), size

from numpy import random
b=random.uniform(size=(2,3))
print(b)

# visualization

import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.uniform(size=1000),hist=False)
plt.show()