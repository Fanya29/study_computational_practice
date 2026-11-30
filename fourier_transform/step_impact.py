import numpy as np
import matplotlib.pyplot as plt


def fourier_sum(x, n):

    s = np.zeros_like(x)

    for k in range(1, n + 1):
        s += 2 * (-1) ** (k + 1) / k * np.sin(k * x)

    return s


h_values = [0.2, 0.05, 0.01]

plt.figure(figsize=(10,6))

for h in h_values:

    x = np.arange(-2*np.pi,
                  2*np.pi,
                  h)

    plt.plot(x,
             fourier_sum(x,20),
             label=f"h={h}")

plt.grid(True)
plt.legend()
plt.show()
