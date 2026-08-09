
#---------------- creates label for plot

# import matplotlib.pyplot as plt
# import numpy as np 

# xx = np.array([80,85,90,95,100,105,110,115,120,125])
# yy = np.array([240,250,260,270,280,290,300,310,320,330])

# plt.plot(xx,yy)
# plt.title("Health Monitor")
# plt.xlabel("Average Oxygen")
# plt.ylabel("Our calories")
# plt.show()


# --------------------Now we will set the font properties for title and labels

import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}

plt.plot(x,y)
plt.title("Health Monitor",fontdict=font1)
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)
plt.show()



# ----------------------------you can also change the location of titile by using (loc)

import matplotlib.pyplot as plt
import numpy as np 

x = np.array([80,85,90,95,100,105,110,115,120,125])
y = np.array([240,250,260,270,280,290,300,310,320,330])

font1 = {'family':'serif','color':"blue",'size':20}
font2 = {'family':'serif','color':"red",'size':15}

plt.plot(x,y)
plt.title("Health Monitor",fontdict=font1,loc='left')
plt.xlabel("Average Oxygen",fontdict=font2)
plt.ylabel("Our calories",fontdict=font2)
plt.show()

