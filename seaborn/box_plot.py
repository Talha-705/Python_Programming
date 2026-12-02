import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)
# sns.boxplot(data)
# plt.show()

# sns.boxplot(data,x="tip")
# plt.show()

# sns.boxplot(data,x="sex",y="tip",orient="vertical")
# plt.show()

# sns.boxplot(data,x="day",y="tip",orient="vertical")
# plt.show()

# # flitersize: incease size of outliers
# sns.boxplot(data,x="day",y="tip",orient="vertical",fliersize=8)
# plt.show()