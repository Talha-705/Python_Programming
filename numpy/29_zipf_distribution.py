# # zipf_distribution
# # it describe situation where a few items are very common and many items are rare.
# # like, common words in englash has occour nearly 1/5 timees a a the most urdu words
# # parameter: a, size

# from numpy import random
# b=random.zipf(a=2,size=(2,3))
# print(b)

# # visualization
# b=random.zipf(a=2,size=1000)
# import matplotlib.pyplot as plt
# import seaborn as sns
# # sns.distplot((b),kde=False)
# # plt.show()


# sns.distplot((b[b<10]),kde=False)
# plt.show()