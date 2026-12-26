# Thermal Optimization of a 1U CubeSat

A Python simulation and CAD model of a 10 cm satellite, designed to keep its battery between 5 and 30 °C without using any power or moving parts.

**[Read the full report (PDF)](docs/CubeSat%20Thermal%20Report.pdf)**

![CAD model of the satellite](figures/cad_outside.png)

## The problem

In low Earth orbit, a satellite goes from direct sunlight to total darkness every 92.6 minutes, with no air to even out the temperature. This project uses white paint radiators and thin steel mounting posts to protect the battery from those swings.

## Results

| Case                          | Battery temperature (°C) |
|-------------------------------|-------------------------:|
| Normal day                    |             13.1 to 20.1 |
| Worst cold case (coldest)     |                      7.3 |
| Worst hot case (hottest)      |                     26.9 |
| Worst hot case, no radiators  |                     34.0 |

![Temperatures over 10 orbits](figures/final_design.png)

## How to run it

```bash
git clone https://github.com/tylerta2041/cubesat-thermal.git
cd cubesat-thermal
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/final.py
```

Run the files from the main project folder. Graphs are saved in `figures/`.

## What each file does

**Final results**

| File | What it does |
|------|--------------|
| `src/final.py` | Temperatures of all three parts in the final design |
| `src/worst_cases.py` | Which radiator sizes survive the worst cases |
| `src/sensitivity.py` | How much each assumption changes the battery temperature |
| `src/sweep.py` | Tests radiator sizes from 0% to 40% on a normal day |

**How the model grew**

These are earlier steps, so some of them use older numbers.

| File | What it added |
|------|---------------|
| `src/lumped.py` | The whole satellite as one temperature |
| `src/two_node.py` | Separate shell and battery |
| `src/three_node.py` | Separate electronics |
| `src/three_node_albedo.py` | Sunlight reflected off Earth |
| `src/three_node_facing.py` | A satellite that always faces Earth |
| `src/three_node_surfaces.py` | Real surface materials and the radiators |

`docs/assumptions.md` is my running log of assumptions, mistakes, and design changes.

## Limitations

This is a simplified model that has not been tested against real hardware, and the design is not ready to fly. The report covers the assumptions in detail.

## Acknowledgments

I used Claude, an AI assistant, as a mentor for this project. It helped with code, checking my work, and editing the report.
