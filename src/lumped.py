import numpy as np
import matplotlib.pyplot as plt

MU = 3.986e14        # Earth's gravity parameter, m^3/s^2
R_EARTH = 6.378e6    # Earth's radius, m
altitude = 400e3     # orbit altitude, m

r = R_EARTH + altitude
period = 2 * np.pi * np.sqrt(r**3 / MU)

print(f"Orbital period: {period / 60:.1f} min")

theta = np.arcsin(R_EARTH / r)      # shadow half-angle, in radians
eclipse_fraction = (2 * theta) / (2 * np.pi)             # fraction of the orbit in the dark

print(f"Half-angle: {np.degrees(theta):.1f} deg")
print(f"Eclipse: {eclipse_fraction * period / 60:.1f} min")

def sunlit(t):
    phase = (t % period) / period
    return phase < (1-eclipse_fraction)

for minutes in [0, 50, 60, 100]:
    print(minutes, sunlit(minutes * 60))

    S = 1361.0       # sunlight strength, W/m^2
alpha = 0.65     # fraction of sunlight absorbed (placeholder)
side = 0.10      # cube side, m

A_total = 6 * side**2     # all six faces, m^2
A_sun = A_total / 4       # average shadow area, m^2

Q_sun = A_sun*S*alpha              # absorbed sunlight, W
print(f"Absorbed sunlight: {Q_sun:.2f} W")
SIGMA = 5.670e-8     # Stefan-Boltzmann constant, W/m^2/K^4
eps = 0.49           # how well it glows (placeholder)

def Q_rad(T):
    return SIGMA * eps * A_total * T**4

for celsius in [-20, 0, 20]:
    print(celsius, f"{Q_rad(celsius + 273.15):.2f} W")

    m = 1.3          # mass, kg
cp = 900.0       # specific heat, J/kg/K
P_int = 2.0      # electronics heat, W
Q_IR = 237.0     # Earth's infrared glow, W/m^2

F_earth = 0.5 * (1 - np.sqrt(1 - (R_EARTH / r)**2))   # how much of its view is Earth
Q_earth = eps * Q_IR * A_total * F_earth

def dTdt(t, T):
    Q_in = Q_sun * sunlit(t) + Q_earth + P_int
    return (Q_in - Q_rad(T)) / (m * cp)

print(f"Earth glow: {Q_earth:.2f} W")
print(f"In sun:  {dTdt(0, 293.15):.5f} deg/s")
print(f"In dark: {dTdt(4000, 293.15):.5f} deg/s")

dt = 10.0                               # step size, s
t = np.arange(0, 10 * period, dt)       # 10 orbits of time
T = np.zeros(len(t))                    # empty list of temperatures
T[0] = 293.15                           # start at 20 C

for i in range(len(t) - 1):
    speed = dTdt(t[i], T[i])
    T[i + 1] = T[i]+speed*dt

last = t > t[-1] - period               # just the final orbit
print(f"Coldest: {T[last].min() - 273.15:.1f} C")
print(f"Hottest: {T[last].max() - 273.15:.1f} C")

plt.plot(t / 60, T - 273.15)
plt.xlabel("Time (min)")
plt.ylabel("Temperature (°C)")
plt.title(f"Single-node 1U CubeSat, 400 km, eps = {eps}")
plt.savefig(f"figures/single_node_eps_{eps}.png", dpi=200)
plt.grid(True)
plt.show()