import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(0, 8*np.pi, 1000)
r = 2 * phi

plt.figure(figsize=(6, 6))
plt.polar(phi, r)

plt.title(r"$r=2\varphi$")
plt.savefig("polar.png", dpi=300)
plt.show()