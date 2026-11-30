import numpy as np
import matplotlib as mpl
from matplotlib import pyplot as plt
import pandas as pd
from scipy.optimize import curve_fit
from scipy.stats import t
import os
import openpyxl
import jinja2


mpl.rcParams["text.usetex"] = True
mpl.rcParams["font.family"] = "serif"
mpl.rcParams["font.serif"] = ["Times New Roman"]


def function(x, k, b):
    return k * x + b


H = 0.535
m = 8.80e-3
dm = 0.26e-3
d = 20e-3
D = 14e-3
S = 0.25 * np.pi * D * D
p = 101325
d_nu = 0.5
for i in range(2):
    data = pd.read_excel(r'data\data.xlsx', sheet_name=i)
    data = data.to_numpy()
    h = data[:, 0]
    nu = data[:, 1]
    x = 1 / (h * (H - d - h))
    y = nu ** 2
    param, param_cov = curve_fit(function, x, y)

    table = pd.DataFrame({
        "№": np.arange(1, len(h) + 1),
        r"\multicolumn{1}{c}{$h$, \si{\meter}}": h,
        r"\multicolumn{1}{c}{$\frac{1}{h(H-d-h)}$, \si{\per\square\meter}}": x,
        r"\multicolumn{1}{c}{$\nu$, \si{\hertz}}": nu.astype(int),
        r"\multicolumn{1}{c}{$\nu^2$, \si{\per\square\second}}": y.astype(int)
    })

    print(table)

    latex = table.to_latex(
        index=False,
        escape=False,
        float_format="%.3f",
        column_format="cSSSS"
    )

    latex = latex.replace(
        "{cSSSS}",
        """{
c
S[
table-format=1.3,
round-mode=places,
round-precision=3]
S[
table-format=2.1,
round-mode=places,
round-precision=1]
S[
table-format=2.0]
S[
table-format=4.0]
}"""
    )

    with open(rf"report\tables\table{i + 1}.tex", "w", encoding="utf-8") as f:
        f.write(latex)
        f.write("\n")

    x_smooth = np.linspace(np.min(x), np.max(x), 300)
    ans = function(x_smooth, param[0], param[1])

    N = len(x)
    r = len(param)
    dof = N - r

    k, b = param
    sigma_k = np.sqrt(param_cov[0, 0])
    sigma_b = np.sqrt(param_cov[1, 1])

    t95 = t.ppf(0.95, dof)
    dk = t95 * sigma_k
    gamma = 4 * np.pi ** 2 * m * k / (p * S * (H - d))
    print(k)
    print(S)
    print(gamma)
    d_gamma = gamma * np.sqrt((dm / m) ** 2 + (dk / k) ** 2)
    dof = 2 / (gamma - 1)
    d_dof = 0.5 * dof ** 2 * d_gamma
    os.makedirs("report/results", exist_ok=True)
    with open(rf"report/results/results{i + 1}.tex", "w", encoding="utf-8") as f:
        f.write(rf"""
Угловой коэффициент:
\[
k = ({k:.1f} \pm {dk:.1f})\,\si{{\hertz\squared\meter\squared}}
\]

Постоянная адиабаты:
\[
\gamma = {gamma:.2f} \pm {d_gamma:.2f}
\]

Количество степеней свободы:
\[
i = {dof:.1f} \pm {d_dof:.1f}
\]
""")
        f.write("\n")
    print(f"k = {k:.1f} ± {t95 * sigma_k:.1f}")
    print(f"b = {b:.2f} ± {t95 * sigma_b:.2f}")

    fig, ax = plt.subplots()
    yerr = 2 * nu * d_nu
    ax.plot(x_smooth, ans, 'g-', linewidth=3, label='Linear approximation')
    ax.errorbar(x, y, yerr=yerr, capsize=4, fmt='ko', label='Experiment')
    plt.xlabel(r"$\frac{1}{h(H-d-h)},\ \mathrm{m^{-2}}$", fontname='Times New Roman', fontsize=14)
    plt.ylabel(r"$\nu^2,\ \mathrm{s^{-2}}$", fontname='Times New Roman', fontsize=14)
    ax.plot()
    ax.legend()
    ax.grid(True)
    fig.savefig(
        rf"report/figures/graph{i + 1}.pdf",
        bbox_inches="tight"
    )
    plt.show()
