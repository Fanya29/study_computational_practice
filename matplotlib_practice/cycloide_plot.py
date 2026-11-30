import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(0, 10*np.pi, 1000)

R = 1

x = R * (phi - np.sin(phi))
y = R * (1 - np.cos(phi))

plt.figure(figsize=(8,4))
plt.plot(x, y, 'g', linewidth=2)

plt.title("Циклоида")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)

plt.savefig("cycloid.png", dpi=300)
plt.show()
