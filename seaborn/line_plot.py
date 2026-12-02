import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# data={"days":[1,2,3,4,5],"nop":[43,65,12,89,56]}
# df=pd.DataFrame(data)
# sns.lineplot(data=data,x="days",y="nop")
# plt.show()

# Sample data
data=pd.read_csv("D:\\python  1\\seaborn\\text9.csv")
print(data)
# sns.lineplot(data=data,x="City",y="cgpa",hue="Status")
# plt.show()

# # Style
# sns.lineplot(data=data,x="City",y="cgpa",hue="Status",style="name")
# plt.show()

color=sns.color_palette("viridis")
sns.lineplot(data=data,x="City",y="cgpa",hue="Status",palette=color)
plt.show()
