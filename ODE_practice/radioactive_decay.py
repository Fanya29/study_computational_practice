import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# -----------------------------
# Начальные данные
# -----------------------------

N_sr0 = 1_000_000     # количество ядер Sr-90
N_y0 = 0              # первоначально иттрия нет

# Периоды полураспада (в секундах)
T_sr = 28.78 * 365.25 * 24 * 3600
T_y = 2.67 * 24 * 3600

# Константы распада
lambda_sr = np.log(2) / T_sr
lambda_y = np.log(2) / T_y

# Интервал моделирования (200 суток)
time = np.linspace(0, 100 * 365 * 24 * 3600, 1000)

# -----------------------------
# Система дифференциальных уравнений
# -----------------------------

def radioactive_decay(y, t):
    N_sr, N_y = y

    dN_sr = -lambda_sr * N_sr
    dN_y = lambda_sr * N_sr - lambda_y * N_y

    return [dN_sr, dN_y]

# -----------------------------
# Решение системы
# -----------------------------

y0 = [N_sr0, N_y0]

solution = odeint(radioactive_decay, y0, time)

N_sr = solution[:, 0]
N_y = solution[:, 1]

# Перевод времени в сутки
time_days = time / (24 * 3600)

# -----------------------------
# Построение графика
# -----------------------------

plt.figure(figsize=(8, 5))

plt.plot(time_days, N_sr, label=r"$^{90}$Sr", linewidth=2)
plt.plot(time_days, N_y, label=r"$^{90}$Y", linewidth=2)

plt.xlabel("Время, сутки")
plt.ylabel("Количество ядер")
plt.title("Цепной радиоактивный распад")
plt.grid(True)
plt.legend()

plt.show()
