import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


data=sns.load_dataset("tips")
print(data)
# sns.pairplot(data)
# plt.show()

# hue
# sns.pairplot(data,hue="day")
# plt.show()

# diag_kind
# sns.pairplot(data,hue="day",diag_kind="hist")
# plt.show()


# data=sns.load_dataset("titanic")
# print(data)

#corner
# sns.pairplot(data,hue="sex",markers="*",corner=True)
# plt.show()
