import numpy as np
import matplotlib.pyplot as plt
import scipy as sp
from define_experiment import experiment2

# defining experiment conditions
experiment, end_event = experiment2()
# terrain angle interpolation
alpha_fun = sp.interpolate.CubicSpline(experiment['alpha_dist'], experiment['alpha_deg'], extrapolate=True)
x = np.linspace(0,1000,101)
Y = np.zeros_like(x)
for i in range(len(x)):
    Y[i] = np.trapezoid(alpha_fun(x[0:i]),x[0:i])
# plotting
plt.plot(x, Y, '*-')
plt.xlabel('Position (m)')
plt.ylabel('Height (m)')
plt.show()