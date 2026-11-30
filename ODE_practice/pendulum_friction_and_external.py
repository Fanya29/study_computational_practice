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