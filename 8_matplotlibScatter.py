# scatter - the scatter function plots one dot for each observation

import matplotlib.pyplot as plt 
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])

plt.scatter(x,y)

plt.show()

# ----------now we will compare 2 plot on same figure

import matplotlib.pyplot as plt 
import numpy as np

# plot 1

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])

plt.scatter(x,y)


# plot 2
x = np.array([2,6,9,3,5,7,4])
y = np.array([103,68,19,58,60,18,96])

plt.scatter(x,y)

plt.show()


# ----------------------mow we will set our own color of markers 


import matplotlib.pyplot as plt 
import numpy as np

# plot 1

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])

plt.scatter(x,y,color="hotpink")


# plot 2
x = np.array([2,6,9,3,5,7,4])
y = np.array([103,68,19,58,60,18,96])

plt.scatter(x,y,color='green')

plt.show()


# -----now we will change the color of each dot

import matplotlib.pyplot as plt 
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])
colors=(['red','green','blue','yellow','pink','black','orange','purple','beige','grey','cyan','magenta','brown'])

plt.scatter(x,y,color=colors)

plt.show()



# ------------------now we will create color array and specify a colormap in scatter plot using (cmap)

import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])

colors = [0,10,20,30,40,50,60,70,80,90,100,45,55]

plt.scatter(x, y, c=colors, cmap='viridis')

plt.show()




# -------------you can also inculde color bar into the plot


import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])

colors = [0,10,20,30,40,50,60,70,80,90,100,45,55]

plt.scatter(x, y, c=colors, cmap='viridis')
plt.colorbar()

plt.show()



# ----------------you can also change the size of dot


import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])


sizes=np.array([20,50,100,200,500,1000,600,800,40,250,156,75,959])
plt.scatter(x, y,s=sizes)


plt.show()




# -------alpha - you can adjest the transparency of the dots


import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,98,103,68,19,58,60,18,96])


sizes=np.array([20,50,100,200,500,1000,600,800,40,250,156,75,959])
plt.scatter(x, y,s=sizes,alpha=0.5)


plt.show()



# -------------now we will combine color,size and alpha




import matplotlib.pyplot as plt
import numpy as np

x = np.random.randint(100,size=(100))
y = np.random.randint(100,size=(100))

colors = np.random.randint(100,size=(100))

sizes =10*np.random.randint(100,size=(100))


plt.scatter(x,y,c=colors,s=sizes,alpha=0.5,cmap='nipy_spectral')
plt.colorbar()
plt.show()