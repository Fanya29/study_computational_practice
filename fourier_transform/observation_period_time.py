import numpy as np
import matplotlib.pyplot as plt


def fourier_sum(x, n):

    s = np.zeros_like(x)

    for k in range(1, n + 1):
        s += 2*(-1)**(k+1)/k*np.sin(k*x)

    return s


T_values = [2*np.pi,
            4*np.pi,
            8*np.pi]

plt.figure(figsize=(10,6))

for T in T_values:

    x = np.linspace(-T/2,
                    T/2,
                    3000)

    plt.plot(x,
             fourier_sum(x,20),
             label=f"T={T:.1f}")

plt.grid(True)
plt.legend()
plt.show()
