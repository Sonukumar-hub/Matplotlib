#---------- now in this section we will create vertical barchat using - bar()

import matplotlib.pyplot as plt 
import numpy as np

x = np.array(["A","B","C","D"])
y = np.array([3,8,1,10]);

plt.bar(x,y)
plt.show()



#--------- now in this section we will create horizontal barchat using - barh()

import matplotlib.pyplot as plt 
import numpy as np

x = np.array(["A","B","C","D"])
y = np.array([3,8,1,10]);

plt.barh(x,y)
plt.show()



# ------now we will see color of the bar() and barh()

import matplotlib.pyplot as plt 
import numpy as np

x = np.array(["A","B","C","D"])
y = np.array([3,8,1,10]);

plt.bar(x,y,color="red")
plt.show()


# now we can change the bar width using (width)

import matplotlib.pyplot as plt 
import numpy as np

x = np.array(["A","B","C","D"])
y = np.array([3,8,1,10]);

plt.bar(x,y,width=0.1)
plt.show()


# for horizontal bar we have to use height insted of width

import matplotlib.pyplot as plt 
import numpy as np

x = np.array(["A","B","C","D"])
y = np.array([3,8,1,10]);

plt.barh(x,y,height=0.5)
plt.show()