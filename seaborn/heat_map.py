import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
data=sns.load_dataset("tips")
print(data)
gb=data.groupby("day").agg({"tip":"mean"})
# sns.heatmap(gb)
# plt.show()

sns.heatmap(gb,cmap="spring",)
plt.show()