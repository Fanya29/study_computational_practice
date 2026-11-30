import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 200)

plt.figure(figsize=(7, 5))
plt.plot(x, x, "b-", linewidth=2, label=r"$y=x$")
plt.plot(x, x**2, "r--", linewidth=2, label=r"$y=x^2$")

# точки
plt.plot(x[::10], x[::10], "bo")
plt.plot(x[::10], x[::10]**2, "rs")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Графики функций")
plt.grid(True)
plt.legend()

plt.savefig("linear_quadratic.png", dpi=300)
plt.show()
