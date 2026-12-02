
# Swarm plot: swarm plot is like as sceter and strip plot but difference is that it cant overlap the points on eachother
# it is used for better visualization
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)

# sns.swarmplot(data,x="day",y="total_bill")
# plt.show()

# # hue
# sns.swarmplot(data,x="day",y="total_bill",hue="sex")
# plt.show()

# # dodge
# sns.swarmplot(data,x="day",y="total_bill",hue="sex",dodge=True,)
# plt.show()