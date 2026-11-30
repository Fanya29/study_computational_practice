import numpy as np
from matplotlib import pyplot as plt
import pandas as pd
from scipy.optimize import curve_fit
import openpyxl


def function(x, a, b):
    return a * np.exp(b / x)


data = pd.read_excel('viscosity.xlsx', sheet_name=1)
data = data.to_numpy()
temperature = data[:, 0]
viscosity = data[:, 1]
p0 = [1, 1e-2]
param, param_cov = curve_fit(function, temperature, viscosity, p0=p0)
print(param, param_cov)

temperature_smooth = np.arange(temperature[0], temperature[-1], 1)
ans = function(temperature_smooth, param[0], param[1])

fig, ax = plt.subplots()
xerr = 2
yerr = 0.1
ax.plot(temperature_smooth, ans, 'b-', linewidth=3, label='Andrade equation')
ax.errorbar(temperature, viscosity, xerr=xerr, yerr=yerr, capsize=4, fmt = 'ro', label='Experiment')
plt.xlabel('Temperature, K', fontname='Times New Roman', fontsize=14)
plt.ylabel(r'Viscosity, Pa * s', fontname='Times New Roman', fontsize=14)
ax.plot()
ax.legend()
ax.grid(True)
ax.set_xlim(xmin=295, xmax=340)
plt.show()
