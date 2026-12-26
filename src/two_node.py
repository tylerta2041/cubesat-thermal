import numpy as np
import matplotlib.pyplot as plt

# ---- same as lumped.py ----
SIGMA, MU, R_EARTH = 5.670e-8, 3.986e14, 6.378e6
S, Q_IR, P_int = 1361.0, 237.0, 1.5
alpha, eps, cp = 0.65, 0.49, 900.0

r = R_EARTH + 400e3
period = 2 * np.pi * np.sqrt(r**3 / MU)
eclipse_fraction = (2 * np.arcsin(R_EARTH / r)) / (2 * np.pi)
A_total = 6 * 0.10**2
Q_sun = S * alpha * A_total / 4
Q_earth = eps * Q_IR * A_total * 0.5 * (1 - np.sqrt(1 - (R_EARTH / r)**2))

def sunlit(t):
    return (t % period) / period < (1 - eclipse_fraction)

def Q_rad(T):
    return SIGMA * eps * A_total * T**4

# ---- new: two parts ----
# ---- new: two parts ----
m_shell = 1.1     # kg
m_batt = 0.2      # kg (placeholder)
G = 0.07           # W per degree (placeholder)
P_batt = 0.5   

def Q_cond(T_shell, T_batt):
    return G * (T_shell - T_batt)

def dT_shell(t, T_shell, T_batt):
    Q_in = Q_sun * sunlit(t) + Q_earth + P_int
    return (Q_in - Q_rad(T_shell) - Q_cond(T_shell, T_batt)) / (m_shell * cp)

def dT_batt(T_shell, T_batt):
    return (Q_cond(T_shell, T_batt) + P_batt) / (m_batt * cp)

print(f"Shell:   {dT_shell(4000, 303.15, 293.15):.5f} deg/s")
print(f"Battery: {dT_batt(303.15, 293.15):.5f} deg/s")

dt = 10.0
t = np.arange(0, 10 * period, dt)
Ts = np.zeros(len(t))      # shell temperatures
Tb = np.zeros(len(t))      # battery temperatures
Ts[0] = Tb[0] = 293.15     # both start at 20 C

for i in range(len(t) - 1):
    Ts[i + 1] = Ts[i] + dT_shell(t[i], Ts[i], Tb[i]) * dt
    Tb[i + 1] = Tb[i] + dT_batt(Ts[i], Tb[i]) * dt

last = t > t[-1] - period
print(f"Shell:   {Ts[last].min() - 273.15:.1f} to {Ts[last].max() - 273.15:.1f} C")
print(f"Battery: {Tb[last].min() - 273.15:.1f} to {Tb[last].max() - 273.15:.1f} C")

plt.plot(t / 60, Ts - 273.15, label="Shell")
plt.plot(t / 60, Tb - 273.15, label="Battery")
plt.xlabel("Time (min)")
plt.ylabel("Temperature (°C)")
plt.title(f"Two-node 1U CubeSat, G = {G} W/K")
plt.legend()
plt.grid(True)
plt.savefig(f"figures/two_node_heated_G_{G}.png", dpi=200)
plt.show()