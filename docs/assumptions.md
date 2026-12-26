# Assumptions

**This is a running log, oldest first.** Early sections use old numbers and
designs that I later replaced. The final design is at the bottom, under
"FINAL DESIGN v3."

## First model: one temperature

- Whole satellite is one temperature (fixed in Phase 2)
- Tumbling randomly, so sun area = total area / 4
- Sun lies in the orbit plane (longest eclipse)
- alpha = 0.65: placeholder, needs a source
- eps = 0.49: chosen to center temps between 5 and 35 C
- No reflected sunlight yet: real temps would be hotter
- 2 W electronics counted twice: real temps would be colder

Result: 12.8 to 27.6 C
Why eps = 0.49: It centers the temperature range between the 5 and 35 C limits, leaving 7.8 C of margin on the cold side and 7.4 C on the hot side. Provisional: the known model errors are larger than this margin.

## Coating comparison

All runs: alpha = 0.65, 1.3 kg, 2 W, 400 km orbit, last of 10 orbits.
Target: stay between 5 and 35 C.

| eps  | Coldest (C) | Hottest (C) | Verdict               |
|------|------------:|------------:|-----------------------|
| 0.80 |       -13.8 |         0.9 | Too cold              |
| 0.49 |        12.8 |        27.6 | Chosen, centered      |
| 0.40 |        25.4 |        40.2 | Too hot, over 35 C    |

Lowering eps shifts the whole temperature range up but barely
changes the swing (about 15 C in every case).

## Two-node model: battery + shell

- Battery 0.2 kg, shell 1.1 kg (placeholders)
- 0.5 W of the 2 W is made inside the battery (placeholder)
- Goal: smallest battery swing with its hottest point at or below 30 C

| G (W/K) | Coldest (C) | Hottest (C) | Swing (C) |
|--------:|------------:|------------:|----------:|
|    0.02 |        44.6 |        46.0 |       1.4 |
|    0.05 |        28.9 |        32.1 |       3.2 |
|    0.06 |        26.9 |        30.8 |       3.9 |
|    0.07 |        25.4 |        29.9 |       4.5 |
|    0.10 |        22.6 |        28.5 |       5.9 |

Chosen: G = 0.07
Why not lower: at G = 0.06 the battery peaks at 30.8 C, over the 30 C limit.

## Three-node model: shell + battery + electronics

- Shell 0.8 kg, battery 0.2 kg, electronics 0.3 kg (placeholders)
- Heat: 0.5 W in battery, 1.5 W in electronics (placeholders)
- G_elec = 0.1 keeps electronics about 15 C hotter than the shell

| Part        | Coldest (C) | Hottest (C) |
|-------------|------------:|------------:|
| Shell       |         9.0 |        29.9 |
| Battery     |        23.5 |        29.9 |
| Electronics |        32.8 |        38.2 |

Chosen: G = 0.08. At 0.07 the battery peaks at 30.4 C, over the limit.
G went up from 0.07 because the lighter shell swings more.
Not done yet: separate radiator. The whole shell acts as one for now.

## Reflected sunlight (albedo) added

- Earth reflects 30% of sunlight (typical average; it really varies)
- Strongest over noon, fades as a cosine, zero past sunrise/sunset
- Peak: 5.27 W absorbed

| eps  | Battery hottest (C) | Verdict          |
|------|--------------------:|------------------|
| 0.49 |                40.2 | Old design fails |
| 0.57 |                30.8 | Fails            |
| 0.58 |                29.8 | Chosen           |

G could not fix this: the shell itself averaged about 30 C,
and the battery always averages hotter than the shell.
Replaces the earlier note "No reflected sunlight yet."

## Panel power fixed (no more double counting)

- Panels must make 2 W / 0.61 = 3.28 W in the sun to average 2 W
- That power is taken out of the shell's absorbed sunlight

| Part        | Coldest (C) | Hottest (C) |
|-------------|------------:|------------:|
| Shell       |         0.8 |        20.7 |
| Battery     |        14.6 |        21.4 |
| Electronics |        23.9 |        29.7 |

Chosen: eps = 0.55, G = 0.08, G_elec = 0.1
Battery has 9.6 C of room on the cold side and 8.6 C on the hot side.

Finding: at eps = 0.49, the missing albedo (+9 C) and the double-counted
power (-11 C) nearly canceled. The early model was close by luck.
Replaces the earlier note "2 W electronics counted twice."

## Earth-pointing satellite (no more tumbling)

- One face always points at Earth, Sun in the orbit plane
- Sun-facing area = 0.01 * (|cos| + |sin|), from 0.010 to 0.014 m^2
- Tumbling average was 0.015 m^2, so this one runs colder
- Earth's glow and bounced light still use the tumbling average

| eps  | Battery (C)  | Middle (C) | Verdict          |
|------|-------------:|-----------:|------------------|
| 0.55 |  7.0 to 13.0 |       10.0 | Too close to cold |
| 0.48 | 14.4 to 20.4 |       17.4 | Chosen, centered |

Predicted about 0.475 by hand before running it.
Replaces the earlier "Tumbling randomly" assumption for sunlight.

## Real surfaces and radiator size

- Top/bottom/front/back: 64% solar cells, 36% bare aluminum
  (64% = 3.28 W needed / 5.10 W if fully covered, 30% cells)
- Left/right never see direct sun, so the radiator goes there
- Property values are typical ballparks and STILL NEED SOURCES

| Paint on left/right | Battery (C)  | Middle (C) |
|--------------------:|-------------:|-----------:|
|                 28% | 10.3 to 15.5 |       12.9 |
|                 18% | 13.2 to 18.5 |       15.9 |
|                 13% | 14.8 to 20.1 |       17.4 |
|                 10% | 15.8 to 21.1 |       18.4 |

Chosen: 13% white paint (about 13 cm^2 per side)
Limit: the radiator is assumed to be the same temperature as the shell.

## Radiator sweep (automated)

- Tested 0% to 40% white paint in 1% steps
- Best: 13%, battery 14.8 to 20.1 C
- With no paint the battery still passes (peak about 24.5 C)
- So the radiator adds margin; it isn't strictly required
- Paint shifts the average but barely changes the swing (about 5 C)

## Sensitivity and worst cases (13% paint)

| Changed                          | Battery moves (C) |
|----------------------------------|------------------:|
| Earth reflects 20% to 40%        |               5.8 |
| Cells absorb 0.85 to 0.95        |               5.5 |
| Sun -3.5% to +3.5%               |               3.9 |
| Electronics 1 to 2 W             |               0.0 |

Electronics: no effect, because their power is sunlight the panels
already absorbed. This assumes panels make exactly what is used.

All three at their worst together:

| Paint | Coldest (C) | Hottest (C) | Passes 5 to 30 C? |
|------:|------------:|------------:|-------------------|
|    0% |        11.9 |        31.3 | No, too hot       |
|   13% |         7.8 |        26.7 | Yes               |

Conclusion: the radiator is needed once uncertainty is included.

## Sources

1. NASA Goddard Space Flight Center, "Earth Orbit Environmental Heating,"
   Guideline GD-AP-2301. Used for: Earth reflection 0.30 +/- 0.05,
   seasonal change in sunlight about +/- 3.5%.
2. AZUR SPACE, "TJ 3G30-Advanced (6x12)" datasheet, DB 00010893-02.
   Used for: cell absorptivity (max 0.91), assembly efficiency 28.8%.
3. J. H. Henninger, "Solar Absorptance and Thermal Emittance of Some
   Common Spacecraft Thermal-Control Coatings," NASA RP-1121, 1984.
   Used for: solar cell glow (0.82, average of 21), white paint NS-43-C
   (0.20 / 0.92), buffed aluminum (0.16 / 0.03).

   ## FINAL DESIGN (this version of the model)

- 26% white paint on left/right faces (about 26 cm^2 per side)
- 67% solar cells on the other four faces, rest bare aluminum
- G = 0.08, G_elec = 0.1 W/K

| Case             | Battery, no paint (C) | Battery, 26% paint (C) |
|------------------|----------------------:|-----------------------:|
| Normal           |          25.3 to 30.9 |           14.7 to 20.3 |
| Worst cold (min) |                  19.1 |                    9.0 |
| Worst hot (max)  |                  37.9 |                   26.9 |

Limits: 5 to 30 C. Without a radiator it fails even on a normal day.
Replaces the 13% result, which used guessed surface values.

Still placeholders: part masses, G values, battery heat, specific heat.
Not flight-ready: simplified model, not tested against hardware.

## FINAL DESIGN v2 (matches the CAD)

Replaces the earlier final design (26% paint, G = 0.08, 0.8 kg shell).

- Shell 0.347 kg from CAD: 2 mm aluminum box + lid (313.5 g)
  + four solar squares (33.1 g)
- Solar cells: 82 x 82 mm on top, bottom, front, back (67%)
- Radiators: 61 x 61 mm white paint on left and right (37%)
- Battery: four 4 mm steel posts, 16 mm long, G = 0.05
- Electronics: four 4.5 mm steel posts, 10 mm long, G = 0.1

| Case                    | Battery (C)  |
|-------------------------|-------------:|
| Normal day              | 13.5 to 20.5 |
| Worst cold (min)        |          8.1 |
| Worst hot (max)         |         27.0 |
| Worst hot, no radiator  |         42.0 |

Finding: the lighter CAD shell doubled the battery's swing. Longer
posts cut it back without adding meaningful mass.

Limits: battery heat (0.5 W), battery and electronics size and mass
are placeholders. Steel k = 16 needs a source. Heat lost at the
joints between parts is ignored.

Replaced: battery heat was too high

## FINAL DESIGN v3

Replaces v2: the battery heat guess (0.5 W) was too high.

- Battery heat: 0.1 W (about 5% of the 2 W it supplies; needs a source)
- Electronics heat: 1.9 W, so the total is still 2 W
- Radiators: 40 x 40 mm white paint on left and right (16%)
- Everything else is the same as v2

| Case                                 | Battery (C)  |
|--------------------------------------|-------------:|
| Normal day                           | 13.1 to 20.1 |
| Worst cold / worst hot               |   7.3 / 26.9 |
| Same, battery heat from 0.05 to 0.2 W |  6.3 / 28.9 |
| Worst hot, no radiator               |         34.0 |

Limits: 5 to 30 C. Passes every case tested with the radiator.