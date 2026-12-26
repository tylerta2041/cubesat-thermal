import numpy as np
import matplotlib.pyplot as plt

# ---- same as lumped.py ----
SIGMA, MU, R_EARTH = 5.670e-8, 3.986e14, 6.378e6
S, Q_IR = 1361.0, 237.0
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

# ---- three parts ----
m_shell, m_batt, m_elec = 0.8, 0.2, 0.3     # kg (placeholders)
G = 0.08          # shell-battery, W per degree
G_elec = 0.1      # shell-electronics, W per degree
P_batt = 0.5      # heat made in the battery, W
P_elec = 1.5      # heat made in the electronics, W

def Q_cond(T_shell, T_batt):
    return G * (T_shell - T_batt)

def Q_elec(T_shell, T_elec):
    return G_elec * (T_shell - T_elec)

def dT_shell(t, T_shell, T_batt, T_elec):
    Q_in = Q_sun * sunlit(t) + Q_earth
    Q_out = Q_rad(T_shell) + Q_cond(T_shell, T_batt) + Q_elec(T_shell, T_elec)
    return (Q_in - Q_out) / (m_shell * cp)

def dT_batt(T_shell, T_batt):
    return (Q_cond(T_shell, T_batt) + P_batt) / (m_batt * cp)

def dT_elec(T_shell, T_elec):
    return (Q_elec(T_shell, T_elec) + P_elec) / (m_elec * cp)

dt = 10.0
t = np.arange(0, 10 * period, dt)
Ts, Tb, Te = np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t))
Ts[0] = Tb[0] = Te[0] = 293.15

for i in range(len(t) - 1):
    Ts[i + 1] = Ts[i] + dT_shell(t[i], Ts[i], Tb[i], Te[i]) * dt
    Tb[i + 1] = Tb[i] + dT_batt(Ts[i], Tb[i]) * dt
    Te[i + 1] = Te[i] + dT_elec(Ts[i], Te[i]) * dt

last = t > t[-1] - period
for name, T in [("Shell", Ts), ("Battery", Tb), ("Electronics", Te)]:
    print(f"{name}: {T[last].min() - 273.15:.1f} to {T[last].max() - 273.15:.1f} C")
    plt.plot(t / 60, T - 273.15, label=name)

plt.xlabel("Time (min)")
plt.ylabel("Temperature (°C)")
plt.title(f"Three-node 1U CubeSat, G = {G}, G_elec = {G_elec}")
plt.legend()
plt.grid(True)
plt.savefig(f"figures/three_node_G_{G}_Gelec_{G_elec}.png", dpi=200)
plt.show()