# Thermal Optimization of a 1U CubeSat
Tyler Ta
 
## Abstract
 
A satellite's battery goes through extreme temperature swings, because it moves between direct sunlight and darkness every orbit with no air to even things out. I built a Python simulation and a CAD model of a 1U CubeSat to design a passive way to keep its battery between 5 and 30 °C. The final design uses white paint radiators on two faces and thin steel posts that slow the heat reaching the battery, which keeps it between 13.1 and 20.1 °C on a normal day. In the worst cases I tested, the battery stayed between 7.3 and 26.9 °C, while without the radiators it reached 34 °C.
 
## Introduction
 
My satellite's battery would overheat in sunlight, but would also become extremely cold when out of the sun. My goal was to keep it between 5 and 30 °C.
 
Two white squares dump heat into space. They're on the left and right faces because no direct sunlight hits them there. The battery sits on four 304 stainless steel posts that control how quickly heat moves into and out of it. Four solar panels are sized to make enough power for the satellite.
 
I first left out albedo, which is sunlight that Earth reflects toward the satellite. Adding it raised the battery's peak from 29.9 to 40.2 °C, so I redesigned the outside to release more heat, which later became the two white squares.
 
## How it works
 
### The main idea
 
The satellite's temperature depends on how much heat comes in and how much goes out. Heat comes in from four places: direct sunlight, sunlight that Earth reflects (albedo), Earth's own infrared glow, and the electronics and battery inside. Heat only leaves one way, by glowing, because there is no air in space to carry it off.
 
temperature change per second = (heat in - heat out) / (m * c)
 
The bottom of the equation is there because an object with more mass (m) heats up slower, since there is more material to warm. The c is the specific heat, which is how hard that material is to heat up.
 
### The equations
 
**Heat through the posts.** The heat moving between two parts is
 
heat = G * (temperature difference)
 
and G depends on the posts:
 
G = k * A / L
 
k is how well the material conducts heat (about 16 W/m/K for stainless steel [4]), A is the cross-section area of the post, and L is its length. Thicker posts carry more heat, and longer posts carry less. I chose the G I needed first, then worked backward to find the post size:
 
| Posts       | Width  | Length | G, all four (W per degree) |
|-------------|-------:|-------:|---------------------------:|
| Battery     | 4 mm   | 16 mm  |                       0.05 |
| Electronics | 4.5 mm | 10 mm  |                       0.10 |
 
**Sunlight.** The absorbed sunlight is
 
sunlight = S * alpha * A_sun
 
S is 1361 W/m^2, alpha is the fraction of sunlight the surface absorbs, and A_sun is only the area facing the Sun, since sunlight only hits part of the satellite at a time. As the satellite goes around, one face turns away while the next turns toward the Sun:
 
A_sun = 0.01 m^2 * (|cos(angle)| + |sin(angle)|)
 
where the angle is measured from noon.
 
**Glow.** The heat the satellite gives off is
 
glow = eps * sigma * A_total * T^4
 
eps is how well the surface glows, sigma is a constant (5.67e-8 W/m^2/K^4), T is in kelvin, and A_total is all six faces, since the whole satellite is always glowing. Because of the T^4, it glows a lot more as it heats up. Going from 20 to 40 °C raises the glow by about 30%. This helps keep it from overheating.
 
**Heat from Earth.** Earth fills a fraction F = 0.33 of the satellite's view from 400 km.
 
reflected sunlight = 0.30 * S * alpha * A_total * F * cos(angle) 
 
Earth's glow = eps * 237 W/m^2 * A_total * F
 
The reflected sunlight is strongest at noon and zero past sunset.
 
In all of these equations, alpha and eps are averages, weighted by how much of the area each surface covers.
 
**Power from the solar cells.** The satellite uses 2 W all the time, but the cells only make power during the sunny 61% of the orbit, so they have to make extra to cover the dark part:
 
2 W / 0.61 = 3.28 W
 
The code subtracts this 3.28 W from the sunlight heating the shell. That energy leaves as electricity and turns into heat in the electronics and battery, so without subtracting it, the same heat would be counted twice.
 
### The three parts
 
I split the satellite into a shell, a battery, and electronics, each with its own temperature. The battery has to stay within a certain range, so I needed to track it separately. The shell also swings much more than the parts inside it, because it's the only part in direct sunlight, and the only part that loses heat to space.
 
Four stainless steel posts connect the battery to the shell, and four more hang the electronics from the lid. All the heat between the parts moves through these posts.
 
How easily heat gets through a connection is called G. A bigger G means more heat flows through for each degree of difference. The battery's posts have G = 0.05 W per degree, and the electronics' posts have G = 0.1.
 
### The orbit
 
The satellite orbits 400 km above Earth. One lap takes 92.6 minutes, and 36.1 of those (39%) are in Earth's shadow. The bottom always points at Earth, the top points away from it, and the front and back face along the path of the orbit.
 
I assumed the Sun is in the same plane as the orbit, which gives the longest possible time in the dark. It also means the left and right faces never get direct sunlight. I did not test tilted orbits.
 
### The surfaces
 
The top, bottom, front, and back faces each have an 82 x 82 mm solar cell, covering about 67% of the face. The left and right faces each have a 40 x 40 mm square of white paint, covering 16%. The rest is bare aluminum.
 
Each surface has two important numbers. Alpha is how much sunlight the surface absorbs, and eps is how well it glows to get rid of heat.
 
| Surface       | alpha | eps  | Source           |
|---------------|------:|-----:|------------------|
| Solar cells   |  0.90 | 0.82 | alpha [2], eps [3] |
| White paint   |  0.20 | 0.92 | [3]              |
| Bare aluminum |  0.16 | 0.03 | [3]              |
 
White paint works well as a radiator because it absorbs little sunlight but glows very well. Bare aluminum barely glows at all.
 
### The simulation
 
I wrote the simulation in Python. At each step, the code uses the current temperatures to find how fast each part is heating up or cooling down. It multiplies that speed by the 10-second step and adds it to the current temperature. This is called Euler's method.
 
Each run covers 10 orbits, or about 5,500 steps. Every part starts at 20 °C, which is only a guess. After about 5 orbits, that guess stops mattering and the temperatures repeat the same pattern every lap, so I only used the last orbit for my results.
 
### Assumptions
 
- Each part has one uniform temperature (isothermal). In reality, the sunny side of the shell would be warmer than the shady side.
- All three parts use the same specific heat, 900 J/kg/K, even though they are different materials.
- The Sun is lined up with the orbit, and its strength does not change during a run.
- The posts touch the other parts perfectly. Real joints have tiny gaps, so they would carry less heat.
- The battery's heat (0.1 W) and the masses of the battery and electronics are estimates, not real parts.
- For Earth's glow and reflected light, I used the average for a tumbling satellite, even though mine always faces Earth.
 
## Results
 
### Temperatures in the final design
 
![Final design](../figures/final_design.png)
 
The shell swings 31 °C every orbit, from -1.9 to 29.1 °C. The battery only swings 7 °C, from 13.1 to 20.1 °C, which is less than a quarter as much. It stays inside its 5 to 30 °C limits the whole time, because the steel posts slow down the heat moving between it and the shell.
 
The electronics stay the hottest because they make the most heat (1.9 W), and it can only leave through four thin steel posts. On average they sit about 19 °C hotter than the shell, which matches the hand calculation: 1.9 W / 0.1 W per degree = 19 °C.
 
### Why it needs a radiator
 
![Worst cases](../figures/worst_cases.png)
 
I tested the design with three assumptions at their worst at the same time: how much light the solar cells absorb (0.85 to 0.95), how much sunlight Earth reflects (25% to 35%), and the strength of the Sun (3.5% weaker to 3.5% stronger) [1].
 
With less than 9% white paint, the battery gets too hot in the worst hot case. With more than 22%, it gets too cold in the worst cold case. Without any radiator, it reaches 34 °C, which is over the limit.
 
Anything from 9% to 22% passes, but I chose 16% for design margin. It leaves 2.3 °C of room on the cold side and 3.1 °C on the hot side, so the design still works if my numbers are a little off.
 
### The CAD model
 
![Outside](../figures/cad_outside.png)
 
*Outside: solar cells (blue) and a white paint radiator on bare aluminum. The other side has a matching radiator.*
 
![Inside](../figures/cad_inside.png)
 
*Inside, with the shell and lid hidden. The battery (bottom) sits on four 16 mm steel posts, and the electronics (top) hang from the lid on four 10 mm posts. They never touch each other.*
 
The CAD model and the solar cell datasheet gave me a better shell mass, 0.347 kg, which I used in the simulation instead of my earlier guess of 0.8 kg. It does not include screws or wiring.
 
## Limitations and next steps
 
The part of my model I trust least is the assumption that the steel posts make perfect contact. Real joints have tiny gaps that let less heat through, so the electronics would probably run hotter than my model says. The battery's heat and the masses of the battery and electronics are also estimates, since I have not picked real parts.
 
I only tested an orbit lined up with the Sun. In a tilted orbit, sunlight could hit the radiators, and the solar cells would catch less light. The model also has not been checked against real hardware, so this design is not ready to fly.
 
With another month, I would build a small prototype with the same materials and posts, put temperature sensors on each part, and test it in a vacuum chamber, since air would cool it in a way space doesn't. Comparing those temperatures to my simulation would show whether my assumptions about contact and heat flow are right.
 
 ## Acknowledgments

I used Claude, an AI assistant, as a mentor for this project. It helped with code, checking my work, and editing this report.

## Sources
 
1. NASA Goddard Space Flight Center, "Earth Orbit Environmental Heating," Guideline GD-AP-2301. Used for: Earth reflection 0.30 +/- 0.05, seasonal change in sunlight about +/- 3.5%. <https://extapps.ksc.nasa.gov/Reliability/Documents/Preferred_Practices/2301.pdf>
2. AZUR SPACE, "TJ 3G30-Advanced (6x12)" datasheet, DB 00010893-02. Used for: cell absorptivity (max 0.91, I used 0.90), assembly efficiency 28.8%, weight (up to 123 mg per square cm). <https://www.azurspace.com/media/uploads/file_links/file/bdb_00010893-02-00_3g30-advanced_6x12.pdf>
3. J. H. Henninger, "Solar Absorptance and Thermal Emittance of Some Common Spacecraft Thermal-Control Coatings," NASA RP-1121, 1984. Used for: solar cell glow (0.82, average of 21), white paint NS-43-C (0.20 / 0.92), buffed aluminum (0.16 / 0.03). <https://ntrs.nasa.gov/api/citations/19840015630/downloads/19840015630.pdf>
4. Aalco, "1.4301 (304) Bar and Section" datasheet. Used for: stainless steel thermal conductivity (16.2 W/m/K, I used 16). <https://aalco.co.uk/datasheets/Stainless-Steel-14301-Bar-and-Section_34.ashx>