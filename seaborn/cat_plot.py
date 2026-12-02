# Cat plot: it is plot throgh which can plot gragh of different kind parameter. by default is strip plot

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)
# sns.catplot(data,x="day",y="tip")
# plt.show()

# sns.catplot(data,x="day",y="tip",hue="sex")
# plt.show()

# sns.catplot(data,x="day",y="tip",hue="sex", kind="violin")
# # plt.show()

# # kind=box
# sns.catplot(data,x="day",y="tip",hue="sex", kind="box")
# plt.show()

# # kind=count
# sns.catplot(data,x="day",hue="sex", kind="count")
# plt.show()

# # kind=swarm
# sns.catplot(data,x="day",y="tip",hue="sex", kind="swarm")
# plt.show()

# # kind=point
# sns.catplot(data,x="day",y="tip",hue="sex", kind="point")
# plt.show()

