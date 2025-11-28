import numpy as np
import matplotlib.pyplot as plt
import time

def solve_wave_equation():
    # 1. Параметры задачи [cite: 36]
    L = 1.0          # Длина (l)
    a = 1.0          # Фазовая скорость (a)
    N = 50           # Число пространственных шагов (рекомендовано 25-100)
    h = L / N        # Шаг по пространству (dx)
    
    c_courant = 0.5  # Число Куранта (c)
    tau = c_courant * h / a  # Шаг по времени (dt)
    
    T_max = 2.0      # Длительность счета (T) [cite: 36]
    max_steps = int(T_max / tau)

    x = np.linspace(0, L, N+1)
    u_prev = np.zeros(N+1)
    u_curr = np.zeros(N+1)
    u_next = np.zeros(N+1)

    u_prev[:] = 0.0

    for j in range(1, N):
        mu2 = (np.pi * a / L) * np.sin(np.pi * x[j] / L)
        u_curr[j] = tau * mu2
    
    u_curr[0] = 0
    u_curr[N] = 0

    plt.figure(figsize=(10, 6))
    plt.ion() 
  
    c2 = c_courant**2 # c^2
    
    for k in range(max_steps):
        for j in range(1, N):
            val = 2 * (1 - c2) * u_curr[j] - u_prev[j] + \
                  c2 * (u_curr[j+1] + u_curr[j-1])
            u_next[j] = val
        
        u_next[0] = 0.0
        u_next[N] = 0.0

        t_current = (k + 2) * tau # +2 так как мы уже рассчитали 0 и 1 шаги
        u_exact = np.sin(np.pi * x / L) * np.sin(np.pi * a * t_current / L)

        if k % 10 == 0:
            plt.clf()
            plt.title(f"Волновое уравнение: t = {t_current:.3f}")
            plt.plot(x, u_next, 'b-', label='Численное решение')
            plt.plot(x, u_exact, 'r--', label='Точное решение ')
            plt.ylim(-1.5, 1.5)
            plt.legend()
            plt.grid(True)
            plt.draw()
            plt.pause(0.01)

        u_prev[:] = u_curr[:]
        u_curr[:] = u_next[:]

    plt.ioff()
    plt.show()

if __name__ == "__main__":
    solve_wave_equation()
