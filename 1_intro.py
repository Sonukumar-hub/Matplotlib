import matplotlib
print(matplotlib.__version__)

# pyplot is submodule of matplotlib

# now we will draw a line in a diagram from a certain position

import matplotlib.pyplot as plt
import numpy as np

xpoint = np.array([0,6])
ypoint = np.array([0,250])

plt.plot(xpoint,ypoint)
plt.show()