"""Simulation of the 5 V / 500 mA linear supply: transformer -> bridge -> 4700 uF -> 7805.
This is a simple numerical model (ideal diodes with 0.7 V drop, ideal 7805 with 2 V dropout),
not a measurement. Run:  pip install numpy matplotlib   then   python psu_simulation.py
"""
import numpy as np
import matplotlib.pyplot as plt

f, Vrms, Vd = 50.0, 9.0, 0.7          # mains frequency, secondary RMS, diode drop
C, I = 4700e-6, 0.5                    # filter capacitor, load current
Vout_reg, dropout = 5.0, 2.0
dt = 1e-5
t = np.arange(0, 0.2, dt)
vin = np.abs(Vrms * np.sqrt(2) * np.sin(2 * np.pi * f * t)) - 2 * Vd  # after bridge

vc = np.zeros_like(t)
v = 0.0
for k, src in enumerate(vin):
    v -= I * dt / C                    # capacitor discharges into the load
    if src > v:                        # bridge conducts and recharges the capacitor
        v = src
    vc[k] = max(v, 0)

vout = np.where(vc > Vout_reg + dropout, Vout_reg, vc - dropout)
steady = t > 0.1
ripple = vc[steady].max() - vc[steady].min()
print(f"Filter capacitor ripple : {ripple:.2f} V p-p")
print(f"Minimum regulator input : {vc[steady].min():.2f} V (needs >= 7 V)")
print(f"Average regulator input : {vc[steady].mean():.2f} V")
print(f"Regulator dissipation   : {(vc[steady].mean() - Vout_reg) * I:.2f} W")
print(f"Output                  : {vout[steady].min():.2f} V to {vout[steady].max():.2f} V")

plt.figure(figsize=(8, 4))
plt.plot(t * 1000, vin, label="Rectified (unfiltered)", alpha=0.4)
plt.plot(t * 1000, vc, label="After 4700 uF filter")
plt.plot(t * 1000, vout, label="7805 output")
plt.xlabel("Time (ms)"); plt.ylabel("Voltage (V)"); plt.grid(True); plt.legend()
plt.title("Simulated 5 V supply at 500 mA load")
plt.tight_layout(); plt.savefig("psu_simulation.png", dpi=150)
