# -----------------dispaly the multiplot with subplot. you can drawn multiple plot in one figure

import matplotlib.pyplot as plt
import numpy as np

# plot1]
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(1,2,1) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)


x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(1,2,2)
plt.plot(x,y)


plt.show()


# -----------------now we will draw 2 plot on top of each other

import matplotlib.pyplot as plt
import numpy as np

# plot1]
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,1,1) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)


x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,1,2)
plt.plot(x,y)


plt.show()


# ------------now we will draw a challange of 6 plot

import matplotlib.pyplot as plt
import numpy as np

# plot1]
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,1) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)

# plot2
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,2)
plt.plot(x,y)


# plot3
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,3)
plt.plot(x,y)

# plot4
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,4) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)

# plot5
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,5)
plt.plot(x,y)


# plot6
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,6) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)


plt.show()



#  -----------now we will give super title 


import matplotlib.pyplot as plt
import numpy as np

# plot1]
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,1)
plt.grid() #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)

# plot2
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,2)
plt.plot(x,y)


# plot3
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,3)
plt.plot(x,y)

# plot4
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,4) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)

# plot5
x = np.array([1,1,2,3])
y = np.array([10,20,30,40])
plt.subplot(2,3,5)
plt.plot(x,y)


# plot6
x = np.array([0,1,2,3])
y = np.array([3,8,1,10])
plt.subplot(2,3,6) #the figure has 1 row , 2 column and this plot is the 1 plot
plt.plot(x,y)

plt.suptitle("My Shop")


plt.show()



 