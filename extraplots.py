import numpy as np
import matplotlib.pyplot as plt

def f(t):
    return np.exp(-t)*np.cos(2*np.pi*t)

t1 = np.arange(0,5,0.1)
t2 = np.arange(0,5,0.02)
t3 = np.arange(1,11)

plt.figure()
plt.subplot(221)
plt.plot(t1, f(t1),"bo")

plt.subplot(224)
plt.plot(t2,np.cos(2*np.pi*t2))

plt.subplot(223)
plt.plot(t3)

plt.subplot(222)
plt.bar([1,2,3,4,5],[2,3,4,5,6],color = "b")

plt.show()