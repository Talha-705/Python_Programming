# KDE Plot (Kernel Density Estimate)
# Use: Smooth estimate of the distribution of a variable.
# •	Similar to histogram but smoothed.
# •	Helps find peaks and valleys in data.
# ✅ Use for detailed analysis of probability distributions.

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)
# sns.kdeplot(data,x="total_bill")
# plt.show()

# # hue
# sns.kdeplot(data,x="total_bill",hue="day")
# plt.show()

# multiplle:(layer,stack,fill)
# sns.kdeplot(data,x="total_bill",hue="day",multiple="stack")
# plt.show()

#  
# sns.kdeplot(data,x="total_bill",hue="day",multiple="fill")
# plt.show()


