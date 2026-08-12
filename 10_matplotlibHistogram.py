# Histogram - a histogram is a graph showing the frequency distribution

#  example say you ask for height of 250 people then how will you make a histogram- hist()

import matplotlib.pyplot as plt 
import numpy as np

x = np.random.normal(170,10,250)
plt.hist(x)
plt.show()

