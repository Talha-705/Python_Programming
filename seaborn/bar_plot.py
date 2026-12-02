import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
# to load dataset of seaborn:
data1=sns.load_dataset("tips")
print(data1)
#
# data={"days":[1,2,3,4,5],"nop":[43,65,12,89,56]}
# df=pd.DataFrame(data)
# # sns.barplot(data=data,x="days",y="nop",estimator="sum")
# # plt.show()
#
# data=pd.read_csv("D:\\python  1\\seaborn\\text9.csv")
# print(data)
# # sns.barplot(data=data,x="City",y="cgpa",hue="Status",palette="GnBu") #palette(viridis,GnBu,spring)
# # plt.show()
#
# # # order: change order in bar
# sns.barplot(data=data,x="City",y="cgpa",hue="Status",palette="GnBu",order=["DIK","fqd","pkptan",'skp',"bakhr","lhr","multan","fsd","Jaranwala","bwp","kalkta"]) #palette(viridis,GnBu,spring)
# plt.show()
#
#
# #  to remove error bar
# sns.barplot(data=data,x="City",y="cgpa",hue="Status",palette="GnBu",order=["DIK","fqd","pkptan",'skp',"bakhr","lhr","multan","fsd","Jaranwala","bwp","kalkta"],errorbar=("ci",0)) #palette(viridis,GnBu,spring)
# plt.show()
#
#
