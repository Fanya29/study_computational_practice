import numpy as np
from matplotlib import pyplot as plt

x = np.linspace(-5, 5)
y1 = np.cosh(x)
y2 = np.sinh(x)
y3 = np.tanh(x)
y4 = np.sin(x)

fig, ax = plt.subplots(2, 2)
ax[0, 0].plot(x, y1, "--r", label="Hyperbolic cosine")
ax[0, 1].plot(x, y2, "--g", label="Hyperbolic sine")
ax[1, 0].plot(x, y3, "--b", label="Hyperbolic tangent")
ax[1, 1].plot(x, y4, "--k", label="Sine")
for i in range(2):
    for j in range(2):
        ax[i, j].set_ylabel("$y$")
        ax[i, j].set_xlabel("$x$")
        ax[i, j].grid(True, linestyle="-")
        ax[i, j].legend(loc="lower left")
fig.savefig("my_fig.png", dpi=600)
