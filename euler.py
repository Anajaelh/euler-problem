import numpy as np
import matplotlib.pyplot as plt

# Ecuación diferencial: dy/dt = -3y
def f(t, y):
    return -3 * y

# Método de Euler
def euler(f, t0, y0, t_end, h):
    t_values = [t0]
    y_values = [y0]

    t = t0
    y = y0

    while t < t_end:
        y = y + h * f(t, y)
        t = t + h
        t_values.append(t)
        y_values.append(y)

    return np.array(t_values), np.array(y_values)

# Solución exacta
def exact_solution(t):
    return 2 * np.exp(-3 * t)

# Parámetros
t0 = 0
y0 = 2
t_end = 1
h = 0.2

# Cálculo
t_vals, y_euler = euler(f, t0, y0, t_end, h)
y_exact = exact_solution(t_vals)

# Gráfica
plt.plot(t_vals, y_euler, 'o-', label="Euler")
plt.plot(t_vals, y_exact, '--', label="Exacta")
plt.xlabel("t")
plt.ylabel("y")
plt.title("Método de Euler vs Solución Exacta")
plt.legend()
plt.grid()
plt.show()
