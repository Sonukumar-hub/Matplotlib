# you can use argument marker to emphesize each point with specified  marker.

import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,marker='s')
plt.show()

#------------- formate string "fmt" - marker\line\color

# line reference
# - solid line
# : dotted line
#  -- dashed line
# -. dashline/dotted line


import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,'o:r ')
plt.show()




# marker size (we can increase)-denoted by (ms)

import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,marker='o',ms = 20)
plt.show()


# marker color - mec(marker edge color) to change color of edge

import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,marker='o',ms = 20,mec='r')
plt.show()


# mar(marker face color) - mfc

import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3,8,1,10])
plt.plot(ypoints,marker='o',ms = 20,mfc='r')
plt.show()
