import matplotlib.pyplot as plt
from pylab import *
from scipy.integrate import odeint

m = 1
k = 10
mu = .2
A = 2
omega = 3
x0 = 0.5

time = linspace(0, 20, 1000)

y = zeros([2])
y[0] = x0


def pendulum(y, time):
    g = zeros([2])
    g[0] = y[1]
    g[1] = (A * cos(omega * time) - mu * y[1] - k * y[0]) / m
    return g


answer = odeint(pendulum, y, time)

xdata = time
ydata = answer[:, 0]
plot(xdata, ydata, 'r-')
xlabel('time')
ylabel('Y')
show()


13. Решение задачи простейшего преобразования Фурье
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------
# Дискретное преобразование Фурье
# --------------------------------------------------------

def dft(signal):
    N = len(signal)
    spectrum = np.zeros(N, dtype=complex)

    for k in range(N):
        for n in range(N):
            spectrum[k] += signal[n] * np.exp(-2j * np.pi * k * n / N)

    return spectrum


# --------------------------------------------------------
# Обратное преобразование Фурье
# --------------------------------------------------------

def idft(spectrum):
    N = len(spectrum)
    signal = np.zeros(N, dtype=complex)

    for n in range(N):
        for k in range(N):
            signal[n] += spectrum[k] * np.exp(2j * np.pi * k * n / N)

    return signal / N


# --------------------------------------------------------
# Исходный сигнал
# --------------------------------------------------------

N = 256

t = np.linspace(0, 2*np.pi, N, endpoint=False)

omega = 1

signal = (
    5*np.sin(omega*t)
    +2*np.cos(3*omega*t)
    +np.sin(5*omega*t)
)

# --------------------------------------------------------
# Преобразование Фурье
# --------------------------------------------------------

Y = dft(signal)

# Амплитуды

amplitude = 2*np.abs(Y)/N

# Частоты

frequency = np.arange(N)

# --------------------------------------------------------
# Поиск гармоник
# --------------------------------------------------------

threshold = 0.5

print("Найденные гармоники:\n")

components = []

for k in range(N//2):

    if amplitude[k] > threshold:

        print(f"ω = {k:2d} рад/с"
              f"   A = {amplitude[k]:.2f}")

        components.append(amplitude[k])

# --------------------------------------------------------
# Проверка действительности
# --------------------------------------------------------

print("\nМаксимальная мнимая часть:")

print(np.max(np.abs(Y.imag)))

# --------------------------------------------------------
# Отношение амплитуд
# --------------------------------------------------------

components = np.sort(components)[::-1]

ratio = components/components[-1]

print("\nОтношение амплитуд")

for value in ratio:
    print(f"{value:.2f}")

# --------------------------------------------------------
# Проверка частот
# --------------------------------------------------------

print("\nЧастоты конечны:")

print(np.all(np.isfinite(frequency)))

# --------------------------------------------------------
# Обратное преобразование
# --------------------------------------------------------

signal_rec = idft(Y).real

error = np.max(np.abs(signal-signal_rec))

print("\nМаксимальная ошибка восстановления:")

print(error)

# --------------------------------------------------------
# Графики
# --------------------------------------------------------

plt.figure(figsize=(10,4))

plt.plot(t, signal,
         label="Исходный сигнал")

plt.plot(t,
         signal_rec,
         "--",
         label="После обратного ДПФ")

plt.xlabel("t")
plt.ylabel("y")
plt.grid(True)
plt.legend()

plt.show()

plt.figure(figsize=(8,4))

plt.stem(
    frequency[:N//2],
    amplitude[:N//2],
    basefmt=" "
)

plt.xlabel("Угловая частота ω")
plt.ylabel("Амплитуда")

plt.grid(True)

plt.show()
