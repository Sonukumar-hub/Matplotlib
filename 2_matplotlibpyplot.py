
# plotting x and y
# plot function is used to draw points or markes in a diagram


import matplotlib.pyplot as plt  #now the pyplot package can be reffered as plt
import numpy as np

xpoint = np.array([1,8]) 
ypoint = np.array([3,10])

plt.plot(xpoint,ypoint)

plt.show()


#---------------- plotting without line

import matplotlib.pyplot as plt
import numpy as np
xpoint = np.array([1,8]) 
ypoint = np.array([3,10])

plt.plot(xpoint,ypoint,'0')

plt.show()
 

# --------------it creates pattern like zig zag
import matplotlib.pyplot as plt
import numpy as np

xpoint = np.array([1,2,6,8])
ypoint = np.array([3,8,1,5])
plt.plot(xpoint,ypoint)
plt.show()

# --------------------------------default x-points
# if we do not specify point in x-axis then the default value 0,1,2,3,4,5........are apply
import matplotlib.pyplot as plt
import numpy as np

ypoint = np.array([1,5,3,7,9])

plt.plot(ypoint)
plt.show()