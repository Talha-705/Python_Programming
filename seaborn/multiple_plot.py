import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data=sns.load_dataset("tips")
print(data)

# a=sns.FacetGrid(data,col="day")
# plt.show()

# #hight
# a=sns.FacetGrid(data,col="day",height=2)
# plt.show()

# map the data
# a=sns.FacetGrid(data,col="smoker",height=2)
# a.map(sns.barplot,"day","tip")
# plt.show()

# a=sns.FacetGrid(data,col="time",height=2)
# a.map(sns.scatterplot,"day","tip")
# plt.show()

# hue
a=sns.FacetGrid(data,col="time",height=2,hue="sex")
a.map(sns.barplot,"day","tip")
plt.legend()
plt.show()