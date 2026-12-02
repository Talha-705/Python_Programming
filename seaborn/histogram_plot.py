
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
# to load dataset of seaborn:
# data=sns.load_dataset("tips")
# print(data)

# sns.histplot(data=data,x="day")
# plt.show()

# hue: another
# sns.histplot(data=data,x="day",hue="sex")
# plt.show()
#
# kde: draw line with bins
# sns.histplot(data=data,x="day",hue="sex",kde=True)
# plt.show()

data1=sns.load_dataset("titanic")
print(data1)
# sns.histplot(data1,x="age",hue="who",kde=True)
# plt.show()

# bins: control no of bars
# sns.histplot(data1,x="age",hue="who",kde=True,bins=7)
# plt.show()

# descrete: to create more bins
# sns.histplot(data1,x="age",hue="who",kde=True,discrete=True)
# plt.show()

