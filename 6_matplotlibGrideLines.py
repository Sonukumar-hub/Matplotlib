# ----------------- Adding the grid lines to a plot via "grid()"

import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}


plt.title("Health Monitor",fontdict=font1)
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)

plt.plot(x,y)
plt.grid()


plt.show()


# ---------------------now we will specify which grid item to display via x-axis or y-axis

# --------------# x-axis
import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}


plt.title("Health Monitor",fontdict=font1,loc='left')
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)
plt.plot(x,y)
plt.grid(axis='x')
plt.show()


# ------------- y-axis

import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}


plt.title("Health Monitor",fontdict=font1,loc='left')
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)
plt.plot(x,y)
plt.grid(axis='y')
plt.show()


# ------------------setting up the line properties for the grid
import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}


plt.title("Health Monitor",fontdict=font1,loc='left')
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)
plt.plot(x,y)
plt.grid(color='green',ls='--',lw='0.5')
plt.show()


