import numpy as np
import matplotlib.pyplot as plt

# ---- same as lumped.py ----
SIGMA, MU, R_EARTH = 5.670e-8, 3.986e14, 6.378e6
S, Q_IR = 1361.0, 237.0
cp = 900.0
cells = 0.64      # fraction of top/bottom/front/back covered in solar cells
paint = 0.13      # fraction of left/right painted white (the radiator)

# top, bottom, front, back: solar cells + bare aluminum
alpha = cells * 0.90 + (1 - cells) * 0.15
eps_body = cells * 0.85 + (1 - cells) * 0.08

# left and right: white paint + bare aluminum
alpha_side = paint * 0.20 + (1 - paint) * 0.15
eps_side = paint * 0.85 + (1 - paint) * 0.08

# averages over all six faces
eps = (4 * eps_body + 2 * eps_side) / 6
alpha_all = (4 * alpha + 2 * alpha_side) / 6
print(f"eps: {eps:.3f}")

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

noon_phase = (1 - eclipse_fraction) / 2       # where in the lap (0 to 1) the satellite is over noon

def albedo_factor(t):
    phase = (t % period) / period
    angle = 2 * np.pi * (phase - noon_phase)
    return max(0, np.cos(angle))

for minutes in [0, 10, 28, 45, 60]:
    print(minutes, f"{albedo_factor(minutes * 60):.2f}")

ALBEDO = 0.30     # fraction of sunlight Earth reflects (typical average)
F_earth = 0.5 * (1 - np.sqrt(1 - (R_EARTH / r)**2))    # how much of its view is Earth

def Q_albedo(t):
    return ALBEDO * S * alpha_all * A_total * F_earth * albedo_factor(t)

def sun_area(t):
    phase = (t % period) / period
    angle = 2 * np.pi * (phase - noon_phase)
    return 0.01 * (abs(np.cos(angle)) + abs(np.sin(angle)))

for minutes in [10, 28, 45]:
    print(minutes, f"{sun_area(minutes * 60):.4f} m^2")

print(f"Peak bounced light: {Q_albedo(noon_phase * period):.2f} W")

# ---- three parts ----
m_shell, m_batt, m_elec = 0.8, 0.2, 0.3 # kg (placeholders)
G = 0.08      # shell-battery, W per degree
G_elec = 0.1  # shell-electronics, W per degree
P_batt = 0.5  # heat made in the battery, W
P_elec = 1.5  # heat made in the electronics, W
P_panels = (P_batt + P_elec) / (1 - eclipse_fraction) # power the panels make in the sun, W
print(f"Panels: {P_panels:.2f} W")

def Q_cond(T_shell, T_batt):
    return G * (T_shell - T_batt)

def Q_elec(T_shell, T_elec):
    return G_elec * (T_shell - T_elec)

def dT_shell(t, T_shell, T_batt, T_elec):
    Q_in = (S * alpha * sun_area(t) - P_panels) * sunlit(t) + Q_earth + Q_albedo(t)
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
plt.savefig(f"figures/surfaces_paint_{paint}.png", dpi=200)
plt.show()