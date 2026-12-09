# # permutatiion: permutation refers to an arrangement of element like [3,2,1] is a permutation of [1,2,3] & vice versa

# # the numppy random module provides 2 methods: shuffle() and permutation()

# # shuffle(): makes changing on original array
# import numpy as np
# from numpy import random
# b=np.array([1,2,3,4,5])
# random.shuffle(b)
# print(b)
# print(" ")

# # permutaion(): leave the original array unchanged
# b=np.array([1,2,3,4,5])
# print(random.permutation(b))