# linestyle or ls - is used to change the style of the plotted line

import matplotlib.pyplot as plt
import numpy as np

ypoint = np.array([3,8,1,10])
plt.plot(ypoint,linestyle='dotted')
plt.show()



# for line color  use - c

import matplotlib.pyplot as plt
import numpy as np

ypoint = np.array([3,8,1,10])
plt.plot(ypoint,color='r')
plt.show()



# for line width(lw)


import matplotlib.pyplot as plt
import numpy as np

ypoint = np.array([3,8,1,10])
plt.plot(ypoint,lw='20.5')
plt.show()


# example for multiple line


import matplotlib.pyplot as plt
import numpy as np
xpoint = np.array([6,2,7,11])
ypoint = np.array([3,8,1,10])
plt.plot(xpoint)
plt.plot(ypoint)
plt.show()
