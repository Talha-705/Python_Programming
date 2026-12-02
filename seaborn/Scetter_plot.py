import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
data=sns.load_dataset("tips")
print(data)

# sns.scatterplot(data,x="total_bill",y="tip")
# plt.show()

# sns.scatterplot(data,x="total_bill",y="tip",hue="smoker")
# plt.show()

# hue
# sns.scatterplot(data,x="total_bill",y="tip",hue="time")
# plt.show()

# # Size
# sns.scatterplot(data,x="total_bill",y="tip",hue="day",size="size")
# plt.show()


# # marker
# sns.scatterplot(data,x="total_bill",y="tip",hue="day",size="size",marker="D")
# plt.show()

# # palets
# sns.scatterplot(data,x="total_bill",y="tip",hue="day",size="size",marker="D",palette="viridis")
# # plt.show()

# # to write legend outsude the graph
# sns.scatterplot(data,x="total_bill",y="tip",hue="day",size="size",marker="D",palette="viridis")
# plt.legend(bbox_to_anchor=(0.2,-0,1,1))  # (x-axizs,y-axis,width ,hight)
# plt.show()