# multinomial_ditributiion
# it is generalization of binomial
#parameter: n(number of possiblities or outcomes), pvals(list of possibilities or outcomes), size(shape of returned array)

# draw out a ample for dice roll

from numpy import random
b=random.multinomial(n=6,pvals=[1/6,1/6,1/6,1/6,1/6,1/6])
print(b)

# note: multinomial samples will not produce a single value, they will produce value for each pvals
# visualization is same as binomial.
