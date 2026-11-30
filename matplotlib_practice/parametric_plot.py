import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(0, 6*np.pi, 1000)
r = phi

x = r * np.cos(phi)
y = r * np.sin(phi)

plt.figure(figsize=(6, 6))
plt.plot(x, y)

plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.axis("equal")

plt.savefig("parametric.png", dpi=300)
plt.show()plt.title("Графики функций")
plt.grid(True)
plt.legend()

plt.savefig("linear_quadratic.png", dpi=300)
plt.show()