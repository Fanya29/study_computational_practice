import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(0, 2*np.pi, 500)

a = 2
r = a * (1 + np.cos(phi))

x = r * np.cos(phi)
y = r * np.sin(phi)

plt.figure(figsize=(6,6))
plt.plot(x, y, 'r', linewidth=2)

plt.title("Кардиоида")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.axis("equal")

plt.savefig("cardioid.png", dpi=300)
plt.show()
