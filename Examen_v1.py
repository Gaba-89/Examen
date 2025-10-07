import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

a = 20
b = 0.2
c = 2*np.pi

def f(x, y):
    return -a*np.exp(-b * np.sqrt((0.5 * ( x**2 + y**2)))) + a + np.exp(1) - np.exp( (0.5 * (np.cos(c*x) + np.cos(c*y))) )


x = np.linspace(-15, 30, 1000)
y = np.linspace(-15, 30, 1000)
X, Y = np.meshgrid(x, y)

Z = f(X, Y)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis')
ax.set_title("Función Ackley")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
plt.show()

