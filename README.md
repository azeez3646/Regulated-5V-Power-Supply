# Regulated 5 V / 500 mA Power Supply with Crowbar Protection

Block diagram: 230 V AC -> fuse -> transformer -> bridge rectifier -> filter capacitor -> LM7805 -> 5 V output (with zener + SCR crowbar across the output).

## Files
- `README.md`: this design and test sheet
- `psu_simulation.py`: numerical simulation of the supply (run it to get `psu_simulation.png`)
- `psu_simulation.png`: simulated waveforms (a simulation, not a measurement)

## Design calculations (targets: 5 V, 500 mA, ripple <= ~1 V p-p before the regulator)

| Item | Calculation | Choice |
|---|---|---|
| Transformer | 230 V / 9 V AC, >= 1 A | 9 V, 1 A |
| Peak voltage | 9 x 1.414 = 12.73 V | |
| After bridge (2 diode drops, ~1.4 V) | 12.73 - 1.4 = 11.33 V | 4 x 1N4007 (or one KBPC bridge) |
| Filter capacitor (full wave, f = 50 Hz) | C = I / (2 f Vr) = 0.5 / (2 x 50 x 1) = 5000 uF | 4700 uF / 25 V electrolytic |
| Actual ripple with 4700 uF | Vr = I / (2 f C) = 1.06 V p-p | |
| Minimum regulator input | 11.33 - 1.06 = 10.27 V (needs >= ~7 V) | OK |
| Regulator power loss | (Vavg - 5) x I = (10.8 - 5) x 0.5 = 2.9 W | LM7805 on a heat sink |
| Heat sink | (125 C - 40 C) / 2.9 W = 29 C/W total; heat sink must be well below this | <= 15 C/W |
| Input / output capacitors | datasheet recommendation | 0.33 uF in, 0.1 uF out |
| Over-voltage crowbar | trip ~ Vz + Vgt = 5.6 + ~0.7 = ~6.3 V | 5.6 V zener, 100 ohm gate resistor, SCR (2N5064 / C106) across output |
| Fuse | protects transformer and wiring if the crowbar fires | 1 A fuse on the AC side |

The calculated figures above are design estimates. Replace them with your measured values below.

## Bench test sheet (fill in from your own measurements)

| Test | Condition | Measured |
|---|---|---|
| Transformer secondary | no load, multimeter AC | ____ V |
| Unregulated DC | no load / 500 mA load | ____ V / ____ V |
| Ripple at filter capacitor | 500 mA load, oscilloscope | ____ V p-p |
| Regulated output | no load | ____ V |
| Regulated output | 500 mA load (10 ohm, 5 W resistor) | ____ V |
| Load regulation | (V no-load - V full-load) / V full-load x 100 | ____ % |
| Line regulation | vary input using a variac, 200 V to 250 V | ____ V change |
| Crowbar test | raise output with an external supply through a current limiter; note trip voltage | ____ V |
| Regulator temperature | 15 min at full load | ____ C |

## Safety
Mains voltage is dangerous. Build the AC side inside an enclosure, fuse the primary, and have a trained person check the build before first power-up.
