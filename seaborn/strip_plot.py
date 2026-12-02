# Strip_plot: work as sceterplot but in it we take numeric snd sting dsta
# used instead of bar graph for better visualization of points

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)
#
# sns.stripplot(data,x="day",y="total_bill")
# plt.show()

# sns.stripplot(data,x="day",y="total_bill",hue="sex")
# plt.show()

# # dodge=True: separate the values of hue like mail and femail
# sns.stripplot(data,x="day",y="total_bill",hue="sex",dodge=True)
# plt.show()

# # jitter=value: shift the point left or right from actual point
# sns.stripplot(data,x="day",y="total_bill",hue="sex",dodge=True,jitter=0.3)
# plt.show()
