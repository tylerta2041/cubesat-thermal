import numpy as np
import matplotlib.pyplot as plt

# ---- constants and orbit (same as before) ----
SIGMA, MU, R_EARTH = 5.670e-8, 3.986e14, 6.378e6
S, Q_IR, ALBEDO, cp = 1361.0, 237.0, 0.30, 900.0
r = R_EARTH + 400e3
period = 2 * np.pi * np.sqrt(r**3 / MU)
eclipse_fraction = (2 * np.arcsin(R_EARTH / r)) / (2 * np.pi)
noon_phase = (1 - eclipse_fraction) / 2
A_total = 0.06
F_earth = 0.5 * (1 - np.sqrt(1 - (R_EARTH / r)**2))

# ---- satellite (same as before) ----
m_shell, m_batt, m_elec = 0.347, 0.2, 0.3
G, G_elec = 0.05, 0.1
P_batt, P_elec = 0.1, 1.9
P_panels = (P_batt + P_elec) / (1 - eclipse_fraction)
cells = 0.67

# measured values: NASA RP-1121 (cells' 0.90 absorption is from AZUR SPACE)
CELL_EPS = 0.82
WHITE_ALPHA, WHITE_EPS = 0.20, 0.92
ALUM_ALPHA, ALUM_EPS = 0.16, 0.03

# ---- the whole simulation, in one machine ----
def simulate(paint):
    alpha = cells * 0.90 + (1 - cells) * ALUM_ALPHA
    eps_body = cells * CELL_EPS + (1 - cells) * ALUM_EPS
    alpha_side = paint * WHITE_ALPHA + (1 - paint) * ALUM_ALPHA
    eps_side = paint * WHITE_EPS + (1 - paint) * ALUM_EPS
    eps = (4 * eps_body + 2 * eps_side) / 6
    alpha_all = (4 * alpha + 2 * alpha_side) / 6

    dt = 10.0
    t = np.arange(0, 10 * period, dt)
    Ts, Tb, Te = np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t))
    Ts[0] = Tb[0] = Te[0] = 293.15

    for i in range(len(t) - 1):
        phase = (t[i] % period) / period
        angle = 2 * np.pi * (phase - noon_phase)
        sunlit = phase < (1 - eclipse_fraction)
        sun_area = 0.01 * (abs(np.cos(angle)) + abs(np.sin(angle)))

        Q_sun = (S * alpha * sun_area - P_panels) * sunlit
        Q_earth = eps * Q_IR * A_total * F_earth
        Q_albedo = ALBEDO * S * alpha_all * A_total * F_earth * max(0, np.cos(angle))
        Q_rad = eps * SIGMA * A_total * Ts[i]**4
        Q_cond = G * (Ts[i] - Tb[i])
        Q_elec = G_elec * (Ts[i] - Te[i])

        Ts[i + 1] = Ts[i] + (Q_sun + Q_earth + Q_albedo - Q_rad - Q_cond - Q_elec) / (m_shell * cp) * dt
        Tb[i + 1] = Tb[i] + (Q_cond + P_batt) / (m_batt * cp) * dt
        Te[i + 1] = Te[i] + (Q_elec + P_elec) / (m_elec * cp) * dt

    last = t > t[-1] - period
    return Tb[last].min() - 273.15, Tb[last].max() - 273.15

# ---- try lots of radiator sizes ----
paints = np.arange(0, 0.41, 0.01)      # 0% to 40%, in steps of 1%
colds, hots, middles = [], [], []

for p in paints:
    cold, hot = simulate(p)
    middle = (cold + hot) / 2
    colds.append(cold)
    hots.append(hot)
    middles.append(middle)

best = np.argmin(abs(np.array(middles) - 17.5))     # closest to the target
print(f"Best paint: {paints[best]:.2f}")
print(f"Battery: {colds[best]:.1f} to {hots[best]:.1f} C")

plt.fill_between(paints * 100, colds, hots, alpha=0.3, label="Battery range")
plt.plot(paints * 100, middles, label="Middle")
plt.axhline(5, color="red", linestyle="--", label="Limits (5 and 30 °C)")
plt.axhline(30, color="red", linestyle="--")
plt.axvline(paints[best] * 100, color="black", linestyle=":", label="Best")
plt.xlabel("White paint on left/right faces (%)")
plt.ylabel("Battery temperature (°C)")
plt.title("Battery temperature vs. radiator size")
plt.ylim(0, 42)
plt.legend(ncol=2, loc="upper right")
plt.grid(True)
plt.savefig("figures/radiator_sweep.png", dpi=200)
plt.show()