import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from numpy.ma.core import inner

data=sns.load_dataset("tips")
print(data)
# sns.violinplot(data,x="total_bill")
# plt.show()

# sns.violinplot(data,x="sex")
# plt.show()

# Fill
# sns.violinplot(data,x="total_bill",fill=False)
# plt.show()

#linecolor
# sns.violinplot(data,x="total_bill",linecolor="red")
# plt.show()


# # inner(box,point,stick,quart,None)
# sns.violinplot(data,x="total_bill",inner="point")
# plt.show()

# hue
# sns.violinplot(data,x="total_bill",hue="sex")
# plt.show()