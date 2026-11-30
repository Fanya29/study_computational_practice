import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------
# Пилообразная функция
# ---------------------------------------

def sawtooth(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


# ---------------------------------------
# Частичная сумма ряда Фурье
# ---------------------------------------

def fourier_sum(x, n):

    s = np.zeros_like(x)

    for k in range(1, n + 1):
        s += 2 * (-1) ** (k + 1) / k * np.sin(k * x)

    return s


# ---------------------------------------
# Два периода
# ---------------------------------------

x = np.linspace(-2 * np.pi,
                2 * np.pi,
                3000)

orders = [2, 4, 10, 20]

fig, ax = plt.subplots(2, 2, figsize=(12, 8))

for axes, n in zip(ax.ravel(), orders):

    axes.plot(x,
              sawtooth(x),
              'k',
              linewidth=2,
              label='Исходная функция')

    axes.plot(x,
              fourier_sum(x, n),
              'r',
              label=f'n={n}')

    axes.grid(True)
    axes.legend()

plt.tight_layout()
plt.show()
