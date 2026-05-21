import numpy as np
import matplotlib.pyplot as plt
import pandas as pd 

a = [99,86,87,88,111,86,103,87,94,78,77,85,86]
print("Mean",np.mean(a))
print("Median",np.median(a))


from scipy import stats
print("Mode",stats.mode(a))

print("STD:",np.std(a))
print("VAR:", np.var(a))

#array = np.random.uniform(0.0,1.0,50)
array = np.random.normal(0.0,1.0,50)
print(array)
plt.hist(array,10)
plt.show()




