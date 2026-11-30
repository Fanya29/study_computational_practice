import matplotlib.pyplot as plt
from pylab import *
from scipy.integrate import odeint

y = zeros([4])
L0 = 1.0
L = 1.1
theta = 0.3
y[0] = L
y[2] = theta

N = 1000
time = linspace(0, 25, N)
k = 10
m = 5
gravity = 9.8


def spring_pendulum(y, time):
    g0 = y[1]
    g1 = 1 / (L0 + y[0]) * y[3] * y[3] - k / m * y[0] + gravity * cos(y[2])
    g2 = y[3]
    g3 = -1 / (L0 + y[0]) * (gravity * sin(y[2]) + 2 * y[1] * y[3])
    return array([g0, g1, g2, g3])


answer = odeint(spring_pendulum, y, time)

xdata = (L0 + answer[:, 0]) * sin(answer[:, 2])
ydata = -(L0 + answer[:, 0]) * cos(answer[:, 2])
plot(xdata, ydata, 'r-')
xlabel('X')
ylabel('Y')
show()
