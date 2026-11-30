import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 20)

y = 2*x + 1

noise = np.random.normal(0, 0.8, len(x))
y_exp = y + noise

xerr = 0.2
yerr = 0.8

plt.figure(figsize=(7,5))

plt.errorbar(
    x,
    y_exp,
    xerr=xerr,
    yerr=yerr,
    fmt="o",
    capsize=5,
    label="Эксперимент"
)

plt.plot(x, y, "r-", label="Теоретическая зависимость")

plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()

plt.savefig("errors.png", dpi=300)
plt.show()