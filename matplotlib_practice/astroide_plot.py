import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(0, 2*np.pi, 500)

x = np.cos(phi)**3
y = np.sin(phi)**3

plt.figure(figsize=(6,6))
plt.plot(x, y, 'b', linewidth=2)

plt.title("Астроида")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.axis("equal")

plt.savefig("astroid.png", dpi=300)
plt.show()
