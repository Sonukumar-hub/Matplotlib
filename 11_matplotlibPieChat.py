# ---------------creating the pie chat using - pie()

import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])

plt.pie(y)
plt.show()

# ----------------------now we will label the  pie chat

import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]

plt.pie(y,labels=mylabel)
plt.show()


# ----------------------startangle paramenter :- the default start angle is at the x axis but you can change the start angle by spr=ecifying startangle parameter


import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]

plt.pie(y,labels=mylabel,startangle=90)
plt.show()



# ----------------------------how to explode the pie chart by a value using :- explode


import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]

myExplode = [0.1,0,0,0]
plt.pie(y,labels=mylabel,explode=myExplode)
plt.show()


# --------------------------------now the shadow parameter for creativity



import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]

myExplode = [0.1,0,0,0]
plt.pie(y,labels=mylabel,explode=myExplode,shadow=True)
plt.show()


# -----------------------you can also specify the color for each wedges



import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]

myColor = ['black','hotpink','blue','yellow']

plt.pie(y,labels=mylabel,shadow=True,colors=myColor)
plt.show()


# ------------------------------  we can also add the legend(list of explanation)


import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]



plt.pie(y,labels=mylabel)

plt.legend()
plt.show()



# ------------------------ now we will add legend with header


import matplotlib.pyplot as plt  
import numpy as np
y = np.array([35,25,25,15])
mylabel = ["apple","banana","cherry","mango"]



plt.pie(y,labels=mylabel)

plt.legend(title="Fruits")
plt.show()