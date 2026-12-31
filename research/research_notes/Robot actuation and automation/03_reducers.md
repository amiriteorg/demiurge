# Rotary speed reducers for robot joints

Pages were read on 31 December 2026. Every number carries one of these labels:

- **[M]** measured by someone other than the maker (or by the people who built a prototype, where stated)
- **[MC]** maker's claim or catalogue value
- **[R]** taken from a review or trade article that reports someone else's figure
- **[C]** computed here, with the formula shown
- **[E]** estimate or judgement made here

Two limits on this work. The shared web-search allowance ran out after the first round, so later material came from pages reached directly or linked from documents already found. And several sites refused or did not answer (NASA's NTRS server timed out, StepperOnline and Engineers Edge refused automated reading, and many maker catalogue links were dead). What that cost is listed under each "Gaps" heading.

## 1. How does each type work, what limits its torque, and what sets its efficiency?

### Takeaway
Gear types that reach 30:1 to 160:1 in one stage (strain wave, cycloidal, Wolfrom) pay for it in friction: their teeth or rollers do far more internal work than the output sees. Types that stay at about 10:1 or less per stage (planetary, belt, capstan) are 90 to 96% efficient and easy to back-drive, but leave more torque for the motor to make.

### Cited Findings

**The common rule: "latent power".** Losses in a geared reducer scale with the power circulating through its meshes, not just the power passing through. The latent power ratio at about 100:1 is roughly 3.6 to 4.7 for two- and three-stage planetary gearheads, 29 to 37 for RV-type and one Wolfrom drive, and about 101 for strain wave and pure cycloidal [R] — [Garcia et al., Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full). A Wolfrom drive with a ratio of 50 between circulating and transmitted power and 99% efficient meshes ends up at only about 55 to 60% overall [R] — [same](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full).

**Strain wave (harmonic).**
- A wave generator (an elliptical plug in a thin bearing) bends a thin-walled toothed cup, the flexspline, so that it meshes with a rigid ring in two places. The cup has two fewer teeth, so it creeps back two teeth per input turn — [Wikipedia](https://en.wikipedia.org/wiki/Strain_wave_gearing). More than 30% of the teeth are engaged at once [MC] — [Harmonic Drive Systems corporate guide 2026](https://www.hds.co.jp/Portals/0/files/english/ir/Corporate%20Guide/HarmonicDriveSystemsCorporateGuide_Eng.ver_2026.pdf).
- Four limits, from low load to high: wave generator bearing life, flexspline fatigue, ratcheting (teeth jumping, at about 8 to 9 times rated torque), and buckling of the cup (16 to 17 times rated) [MC, the maker's rule of thumb; its own table for size 20 runs from 5.5 to 10 times and about 14 to 22 times, C] — [Harmonic Drive CSF/CSG catalogue, p. 12-13](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). A NASA/JPL-led paper gives the same order of failure modes — [Hofmann et al., Scientific Reports 2016](https://www.nature.com/articles/srep37773).
- After one ratcheting event the cup may sit off-centre ("dedoidal"), teeth wear fast and the ratcheting torque falls [MC] — [catalogue p. 13](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf).
- Efficiency depends on ratio, speed, load, temperature and grease [MC] — [catalogue p. 46](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). In vacuum life tests the critical rubbing contact was between flexspline bore and wave generator, not the teeth [M] — [Roberts et al., ESMATS 2015](https://esrtechnology.com/wp-content/uploads/2026/06/ESMATS-16-2015-Roberts-The-Performance-and-Life-of-Fluid-Lubricated-Harmonic-Drive-Gears.pdf).

**Cycloidal and RV.**
- An eccentric makes a lobed disc wobble inside a ring of pins; the disc has fewer lobes than there are pins, so it turns slowly backwards, and output pins through oversized holes pick off that rotation — [Wikipedia](https://en.wikipedia.org/wiki/Cycloidal_drive). RV types add a spur stage in front and use several crankshafts, which slows the cycloid stage and lets one disc design serve many ratios — [Lopez Garcia et al., VUB 2022](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).
- Limits: contact stress on pins and rollers, plus crank bearing life. Small centre-distance errors raise both contact stress and transmission error [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). In plastic versions the disc yields first [M] — [Volbeda, U. Twente 2024](https://essay.utwente.nl/fileshare/file/103595/103595_Volbeda_MA_EEMCS.pdf).
- Efficiency comes from rolling contact, but preload and grease drag make no-load friction high [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).

**Planetary.** A sun gear drives planets inside a fixed ring, sharing load between planets. One stage is practical from 3:1 to about 8:1 (12:1 is the geometric limit); beyond that the sun's contact stress forces a big gearbox [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). Preloading to remove backlash costs efficiency [R] — [Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full).

**Compound planetary, Wolfrom, 3K.** Planets mesh with two rings of slightly different size, one fixed and one the output; the small difference gives a very large ratio in a flat package. The cost is circulating power and "surprisingly low" efficiency unless the teeth are specially shaped [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).

**Worm.** A screw drags a wheel round; contact is sliding, so friction sets both efficiency and heat. KHK gives a general range of 30 to 60% [MC] — [KHK](https://khkgears.net/new/worm_gear.html). Self-locking depends on friction, so vibration, speed or smooth teeth can defeat it; KHK advises not relying on it — [KHK](https://khkgears.net/new/worm_gear.html).

**Spur and servo gear trains.** Simple meshes with one pair of teeth carrying the load, limited by tooth bending and pitting. A 6:1, 150 N·m steel pair designed to AGMA rules came to 1.0 kg of gears [C, by the authors] — [Mazumdar et al., Sandia 2017](https://www.osti.gov/pages/servlets/purl/1340266).

**Timing belt.** A toothed belt on two pulleys. Limited by belt tension and tooth jump; an equivalent 6:1, 150 N·m design needs a 40 mm wide belt and full round pulleys [C, by the authors] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266).

**Capstan and cable.** Rope wrapped in a figure of eight around a small sheave and a large pulley carries torque by friction and tension. No teeth means no backlash; travel is limited (about 270 degrees). The rope fails by bending fatigue near the point of peak load, or at the termination [M] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266).

**Magnetic gear.** Magnets replace teeth, so nothing touches except bearings. It slips rather than breaking when overloaded, and couples like a spring — [Wikipedia](https://en.wikipedia.org/wiki/Magnetic_gear). Losses are eddy currents, which grow with speed, not load [M] — [Perez-Diaz et al., Machines 2015](https://www.mdpi.com/2075-1702/3/3/138). Mesh stiffness is lower than steel gears [R] — [Energies 2023 review](https://www.mdpi.com/1996-1073/16/4/1721).

**Traction drive.** Hard rollers pressed together carry torque by friction or a sheared lubricant film. Too little pressure slips, too much costs efficiency and life; there is always a small creep, so an output encoder is required [MC] — [IMSystems](https://imsystems.nl/what-is-a-traction-drive-speed-reducer/), [IMSystems overtorque page](https://imsystems.nl/overtorque/). IMSystems uses hollow rollers whose own springiness supplies the pressure in a Wolfrom-type layout — [IMSystems](https://imsystems.nl/what-is-a-traction-drive-speed-reducer/).

### Inferences
- **Back-driving rule [C].** If losses are proportional to load and equal in both directions, backward efficiency is about 2 − 1/(forward efficiency). So 95% forward gives 95% back, 80% gives 75%, 70% gives 57%, 60% gives 33%, and 50% or less self-locks. This is why a harmonic drive that is fine at full load can lock at light load.
- **Worm example [C].** Forward = tan γ / tan(γ + φ), backward = tan(γ − φ) / tan γ, with friction 0.06 and a 20 degree pressure angle. Lead angle 4 degrees (typical of a high-ratio single-start worm, my assumption): 52% forward, 9% backward. Lead angle 22 degrees (low ratio, multi-start): 84% and 82%. The friction value is assumed, not measured.

### Gaps
- No maker-independent tooth-stress or pin-wear data was found for steel cycloidal drives at joint size.

## 2. What are the measured numbers?

### Takeaway
For 20 to 50 N·m, closed strain wave and preloaded cycloidal units give about 25 to 80 N·m/kg rated at 0 to 1.5 arcmin lost motion, but have 10 to 27% of rated torque as built-in friction. Catalogue efficiency falls by half or more at light load, in cold, or at high input speed, which is where robot joints spend much of their time.

### Cited Findings

**Real parts near 20 to 50 N·m** (all catalogue values [MC]; percentages and N·m/kg are [C])

| Part | Ratio | Rated / peak N·m | Mass kg | Rated / peak N·m per kg | Starting torque, referred to output | Back-driving torque | Stiffness N·m/arcmin | Lost motion or backlash |
|---|---|---|---|---|---|---|---|---|
| Harmonic Drive CSF-20-100 (three bare parts, no housing or output bearing) | 100 | 40 / 82 | 0.28 | 143 / 293 | 3.7 N·m (9%) | 4.5 N·m (11%) | 4.7, 7.3, 8.4 (rising with load) | hysteresis 1 arcmin; backlash 9 arcsec |
| Harmonic Drive CSF-25-100 (three bare parts) | 100 | 67 / 157 | 0.42 | 160 / 374 | 6.9 (10%) | 8.4 (13%) | 9.0, 14.5, 16.6 | hysteresis 1 arcmin |
| SureGear HPGA073-100 (closed unit with shaft) | 100 | 30 / 60 | 1.2 | 25 / 50 | 4.3 (14%) | 4.5 (15%) | 4.5 | 0 stated |
| Leaderdrive Y-25-100 | 100 | 85 / 170 | 1.24 | 69 / 137 | - | - | 27 (9.3×10⁴ N·m/rad) | - |
| Spinea TS60-63 (cycloidal, with bearing) | 63 | 37 / 74 | 0.86 | 43 / 86 | 7.6 (20%) | 10 (27%) | 3.5 | <1.5 arcmin |
| Spinea TS70-75 | 75 | 50 / 100 | 1.05 | 48 / 95 | 10.5 (21%) | 13 (26%) | 7 | <1.5 arcmin |
| SureGear PGA070-25 (two-stage planetary) | 25 | 27 / 50 | 1.7 | 16 / 29 | - | - | - | 7 arcmin |
| SureGear PGA090-25 | 25 | 75 / 125 | 4.0 | 19 / 31 | - | - | - | 7 arcmin |
| Nabtesco RV-25N (smallest RV-N) | 108 | 245 / 612 | 3.8 | 64 / 161 | about 17 to 40 N·m running, no load | - | 61 | 1.0 arcmin |

Sources: [Harmonic Drive CSF/CSG catalogue](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf); [SureGear strain wave sheet, 13 Oct 2026](https://cdn.automationdirect.com/static/specs/sgstrainwave.pdf); [Leaderdrive Y series](https://www.leaderdrive.com/product/7.html); [Spinea T series](https://www.spinea.com/en/products/twinspin/t-series); [SureGear PGA sheet, 13 Oct 2026](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf); [Nabtesco RV-N catalogue](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf).

Notes on that table. The bare-part figures are not comparable with the closed units below them: the same size-20 gear set in a SureGear housing with shaft and coupling weighs 1.2 kg. Starting torque at the output = input starting torque × ratio. Harmonic Drive says its back-driving values are maxima and typical ones are about half, and warns never to use them to hold a load — [catalogue, engineering data](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). SureGear rates torque at 3,000 rpm input, Harmonic Drive at 2,000 rpm, Nabtesco at 15 rpm output, so ratings are not strictly comparable. "Peak" is repeated start/stop torque except SureGear strain wave, where it is the never-exceed limit.

**Strain wave efficiency map** [MC, read off graphs, about ±2 points; sizes 17 and up, 80:1 and 100:1, grease, at rated torque] — [catalogue p. 47](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf)

| Ambient | 500 rpm in | 1,000 | 2,000 | 3,500 |
|---|---|---|---|---|
| 40 °C | 87% | 85% | 82% | 78% |
| 20 °C | 84% | 78% | 74% | 68% |
| 0 °C | 74% | 67% | 57% | 49% |
| −10 °C | 64% | 54% | 43% | 34% |

At part load multiply by about 0.90 at 50% of rated torque, 0.77 at 30%, 0.67 at 20% and 0.44 at 10% [MC] — [p. 46](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). So a size-20 drive at 20 °C, 2,000 rpm and 10% load is about 0.44 × 74% = 33% efficient [C].

**RV efficiency map** [MC, read off graph, 30 °C case] — [Nabtesco RV-N p. 36](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf). RV-25N at 15 rpm output: about 65% at 75 N·m and 86% at 245 N·m. At 60 rpm: about 37% and 66%. Typical startup efficiency 80%.

**Independent checks on strain wave**
- Size 20, 160:1, space grease, vacuum, 50 rpm input, only 4 N·m load (10% of rated): 80 to 90% at +90 °C when fresh, much lower at −25 °C, down to about 40% when the lubricant was spent after about 12 million input turns [M] — [ESMATS 2015](https://esrtechnology.com/wp-content/uploads/2026/06/ESMATS-16-2015-Roberts-The-Performance-and-Life-of-Fluid-Lubricated-Harmonic-Drive-Gears.pdf). Stiffness did not degrade over life [M] — [same](https://esrtechnology.com/wp-content/uploads/2026/06/ESMATS-16-2015-Roberts-The-Performance-and-Life-of-Fluid-Lubricated-Harmonic-Drive-Gears.pdf).
- Robot duty cycles can take strain wave efficiency below 40 to 50% [R] — [Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full). The VUB group says nearly all robotic gearboxes fall well below 50% in typical robot use, against a catalogue peak near 85% [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).

**About 100:1, larger size** (105 to 612 N·m acceleration torque; catalogue values collected in one review [R]) — [Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full)

| Gearbox | Accel / nominal N·m | kg | Efficiency | No-load starting torque, forward/reverse, % of nominal | Lost motion arcmin | Stiffness N·m/arcmin |
|---|---|---|---|---|---|---|
| Wittenstein SP+ 075 (planetary) | 105 / 84 | 3.0 | 94% | 0.5% | 4-6 | 10 |
| Neugart PLE 080 (planetary) | 192 / 120 | 3.1 | 92% | 0.7% | <11 | 8 |
| ZF RG350 (Wolfrom, 76:1) | 500 / 350 | 6.4 | 84% | 1.5% | - | - |
| Harmonic Drive CSG-25 unit | 204 / 87 | 1.1 | 84% | 10 / 13% | <1 | 9-17 |
| Spinea TS110 | 244 / 122 | 3.8 | 74% | 19 / 27% | <1 | >22 |
| Nabtesco RV-25N | 612 / 245 | 3.8 | 87% | 16% (at 500 rpm) | 1 | 61 |
| Sumitomo F2C-A15 | 335 / 111 | 2.7 | 87% | 64 / 67% | <1 | 15-28 |

**Backlash, accuracy and ripple**
- Strain wave positional accuracy at size 20 and up, ratio 50 and up: 1 arcmin standard, 0.5 special [MC]. The error repeats twice per input turn and can excite resonance [MC] — [Harmonic Drive catalogue p. 21, 42](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf).
- Leaderdrive's table lists 20 arcsec one-way and 40 arcsec two-way for its Y series, while the text claims "within 10 arcseconds": the two do not agree [MC] — [Leaderdrive](https://www.leaderdrive.com/product/7.html).
- RV-N angular transmission error: 70 arcsec maximum for the 25N, 50 for larger ones [MC] — [Nabtesco](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf). An independent test of a Nabtesco 380-size unit (185:1) found a periodic error of roughly ±0.1 mrad (about 20 arcsec), with peaks at multiples of the cycloid pin and lobe counts; load and speed changed it, temperature hardly did [M, amplitude read from a graph] — [Bauer et al., Sept 2026](https://arxiv.org/pdf/2609.29112).
- A 10:1 metal cycloidal actuator: 82.3% efficiency, 7.0 ± 1.3 arcmin backlash, 1.99 N·m static and 1.36 N·m moving back-drive torque, ±1.5 N·m ripple, 89.9 N·m peak tested, 1.40 kg including motor [M, by its builders] — [Zhu et al. 2024](https://arxiv.org/pdf/2410.16591).

**Stiffness is not constant.** Strain wave size 20 at 80:1 and up goes from 1.6 to 2.9×10⁴ N·m/rad (K1 to K3) as load rises from below 7 to above 25 N·m, 1.8 times stiffer; the maker says real units may be 20% below the table [MC] — [catalogue p. 43](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf).

**Shock.**
- CSF-20-100 (40 N·m rated): momentary limit 147, ratcheting 260, buckling 560 N·m [MC], that is 3.7, 6.5 and 14 times rated [C]. Momentary peaks are limited to 10,000 flexspline bends: N = 10⁴ / (2 × rpm/60 × seconds) — [catalogue p. 13, 39, 44](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). A 0.1 s hit at 1,000 rpm input allows about 3,000 events [C].
- RV-N: 5 times rated [MC] — [Nabtesco](https://www.nabtesco.de/en/products/cycloidal-gears/rv-n). Planetary PGA070-25: emergency stop 100 N·m, 3.7 times rated [MC, C] — [SureGear](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf).

**Life** (not comparable without reading the terms)
- Strain wave: wave generator bearing L10 of 7,000 h (CSF) or 10,000 h (CSG), average life 35,000 or 50,000 h, scaling as L = L_rated × (T_rated/T)³ × (n_rated/n), grease life excluded [MC] — [catalogue p. 12](https://www.electromate.com/media/assets/catalog-library/pdfs/harmonic-drive/harmonic_csf_csg_catalog.pdf). SureGear quotes 25,000 h average [MC] — [SureGear](https://cdn.automationdirect.com/static/specs/sgstrainwave.pdf). Laifual 9,000 to 15,000 h [MC] — [Laifual](https://www.laifualdrive.com/product/harmonic-reducer/fs-series-harmonic-reducer/). Leaderdrive Y 10,000 h [MC] — [Leaderdrive](https://www.leaderdrive.com/product/7.html).
- Cycloidal: 6,000 h rated for both Nabtesco RV-N and Spinea (L10) [MC] — [Nabtesco](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf), [Spinea](https://www.spinea.com/en/products/twinspin/t-series).
- Planetary: 20,000 h at nominal speed [MC] — [SureGear](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf).
- Oscillation under about 10 degrees starves the contacts of grease; Nabtesco warns of reduced life — [RV-N catalogue](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf).

**Noise.** Strain wave <67 dB(A) [MC] — [SureGear](https://cdn.automationdirect.com/static/specs/sgstrainwave.pdf). Planetary (Neugart, 5:1, 3,000 rpm, no load, 1 m) up to 60 dB [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). Rope capstan about 60 dBA at 0.3 m [M] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266). Traction 40 to 50 dBA [MC] — [IMSystems](https://imsystems.nl/products/).

**Temperature and grease limits.** Nabtesco RV-N: ambient −10 to 40 °C, case at or below 60 °C [MC] — [RV-N](https://www.nabtesco.de/fileadmin/04_Service/05_Downloads/01_Produktkataloge/RV-N_catalogue_EN.pdf).

**Wolfrom and 3K.** Fujimoto lab's "bilateral drive" at 102:1: 89.9% forward, 89.2% backward, 0.016 N·m starting back-drive torque on a gearbox of about 50 mm, thanks to optimised tooth shapes [M by its makers, reported in R] — [Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full). VUB's R2poweR prototype reports 85% load-dependent efficiency at 275:1 with printed plastic gears and under 1 N·m back-driving torque in steel [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). A 2025 study of a preloaded, zero-backlash 3K box of about 98:1 (ratio derived from its tooth counts [C]) found preload lowers efficiency both ways, but it stayed back-drivable [M] — [Actuators 14(4):173](https://www.mdpi.com/2076-0825/14/4/173).

**Capstan and cable.**
- Synthetic rope: 95% efficient dry, 96% greased; 28 Hz torque bandwidth; 247,614 cycles at a 60 N·m walking load. A steel cable squeezed into the same 8:1 bend lasted 3,381 cycles at 100 N·m [M] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266).
- Cutting load 20% nearly tripled rope life [M] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266).
- Notional 6:1, 150 N·m parts: 0.46 kg rope drive, 1.0 kg spur, 1.2 kg planetary [C, by the authors] — [Sandia](https://www.osti.gov/pages/servlets/purl/1340266).
- ETH's Dyneema leg: steady torque error under 0.4%, 30 Hz tracking at 12 N·m, 1,614 N·m/rad calculated stiffness (0.47 N·m/arcmin [C]) and about 2 degrees of stretch at full torque [M except stiffness] — [Hwangbo et al. 2018](https://arxiv.org/pdf/1806.10632).

**Belts.** Berkeley Blue arm, 7.125:1: over 95% efficiency (stated as a design reason, not measured), 0.89 N·m back-drive torque per belt stage of which 0.47 is motor cogging [M], 1,300 N·m/rad belt stiffness (0.38 N·m/arcmin [C]), 13.8 Hz torque bandwidth [M] — [Gealy et al. 2019](https://arxiv.org/pdf/1904.03815). Belt efficiency figures are usually taken without pretension, so real ones are lower [R] — [Hwangbo et al.](https://arxiv.org/pdf/1806.10632).

**Magnetic.** A 20:1 magnetic strain wave prototype for space, tested at 40 K in vacuum: 3 N·m from a 0.43 kg magnetic gear (7 N·m/kg), but 15 kg for the whole rig; over 80 to 85% efficient below 500 rpm and 65% at 3,000 rpm [M] — [Machines 2015](https://www.mdpi.com/2075-1702/3/3/138). A 5.75:1 coaxial prototype reached 72 N·m per litre at over 97% [R]; another predicted 96% and measured 81% [R] — [Energies 2023](https://www.mdpi.com/1996-1073/16/4/1721).

**Traction.** IMSystems core, 0.55 kg: 100 N·m repeated, 120 N·m slip torque, 25:1 to 200:1, 80% at 1,500 rpm and 100 N·m, up to 90% at low speed, 25 N·m/arcmin, 0.2 arcmin lost motion [MC; efficiency said to be from an independent dynamometer, no report linked] — [IMSystems products](https://imsystems.nl/products/). That is about 182 N·m/kg [C: 100/0.55] but excludes housing and output bearing. In 2020 the same product was listed at 1.1 kg and 91 to 113 N·m/kg — [Frontiers 2020](https://www.frontiersin.org/articles/10.3389/frobt.2020.00103/full).

### Inferences
- The apparent clash between Harmonic Drive's 44% correction at 10% load and ESTL's 80 to 90% at 10% load is explained by grease drag: ESTL ran at 50 rpm and +90 °C, where viscous loss nearly vanishes. Light-load efficiency is mostly a grease and speed problem, not a tooth problem.
- Two sources agree on strain wave friction: 10%/13% in the review and 10%/13% computed here for size 25. Same for Spinea TS110 at 19 to 20%/27%.
- A strain wave gearbox adds its own inertia: the CSF-20 wave generator is 0.193×10⁻⁴ kg·m², so at 100:1 it alone reflects 0.19 kg·m² at the joint [C: J × N²]. That is before the motor rotor.
- 12 million input turns is about 100 hours at 2,000 rpm [C]. The ESTL result is for space grease in hot vacuum and must not be read as normal grease life, but it shows lubricant, not steel, ends light-load life.

### Gaps
- Leaderdrive, Laifual and SureGear publish no efficiency curves on the pages read. No independent dynamometer test of a Chinese strain wave drive was found.
- No airborne noise data for steel cycloidal drives; the VUB authors also found none.
- Sumitomo A15's 64% starting torque is far out of line with other cycloidals in the same table; not checked against Sumitomo's own data.
- The efficiency tables of the bilateral drive's original paper were not accessible, only reports of them.

## 3. What do they cost at 1, about 100 and about 10,000 pieces?

### Takeaway
A closed 30 N·m strain wave gearbox costs $1,219 off the shelf in the US in late 2026, while China's two largest makers average about CNY 570 to 1,100 per unit in volume: roughly a tenth. I found no published price at 100 pieces for any type, and none at all for small cycloidal or RV units.

### Cited Findings

| Type, about 20 to 50 N·m | 1 piece | About 100 | About 10,000 and up |
|---|---|---|---|
| Strain wave | **$1,219** SureGear HPGA073, 25-30 N·m, 50:1 to 160:1; $1,051 for 12-15 N·m; $1,385 for 40-50 N·m [shop price, 13 Oct 2026] — [price sheet](https://cdn.automationdirect.com/static/specs/sgstrainwave.pdf); still $1,219, two in stock on 31 Dec 2026 — [product page](https://www.automationdirect.com/pn/HPGA073-100A2) | not found | Leaderdrive average **about CNY 1,100** (2024) [R, Bernstein] — [36Kr](https://eu.36kr.com/en/p/3965936541654273). Laifual average **about CNY 571** (2025) [R, prospectus] — [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729) |
| Precision planetary, 25:1 | **$762** PGA070-25A2, 27 N·m; **$871** PGA090-25A3, 75 N·m [shop price, 13 Oct 2026] — [price sheet](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf), [product page](https://www.automationdirect.com/pn/PGA070-25A2) | not found | not found |
| Planetary, 5:1 to 10:1 | $510 to $557, 18-27 N·m — [price sheet](https://cdn.automationdirect.com/static/specs/suregearservogb-il.pdf) | not found | not found |
| Cycloidal, RV | not found | not found | not found |
| Traction (IMSystems) | on inquiry, pre-order — [IMSystems](https://imsystems.nl/products/) | - | - |
| Printed cycloidal | **about $32** of gearbox parts [C: bearings 23 + printed 4 + fasteners 5] inside a $188 actuator (US) or $157 (China) — [Berkeley Humanoid Lite](https://arxiv.org/pdf/2504.17249) | - | - |

- A Chinese web shop lists a complete strain wave servo (motor, driver, gear at 50, 80 or 100:1; torque not stated) at $329 [shop price, 31 Dec 2026] — [RobotDigg](https://www.robotdigg.com/product/1757/Harmonic-reducer-BLDC-servo-motor-with-integrated-driver). The gear inside must therefore cost well under that.
- In 2016 a 50 mm cast metallic-glass flexspline was estimated at $94 in volumes over 10,000, said to be 11% of the total cost of a commercial drive [E by its authors] — [Hofmann et al.](https://www.nature.com/articles/srep37773). That implies about $855 for the complete drive [C].

### Inferences
- Shop price per N·m of rated torque [C]: strain wave $41, two-stage planetary $28 at 27 N·m but $12 at 75 N·m. Buying one size up in planetary is nearly free.
- At an assumed CNY 7 per dollar (rate not checked), CNY 571 to 1,100 is about $80 to $160, so single-unit US retail is roughly 8 to 15 times the Chinese volume average. The gap is not all margin: the retail unit has a housing, output shaft bearing and motor coupling, and the average includes many smaller sizes.
- Price at 100 pieces, my estimate only [E]: $200 to $500 direct from a Chinese maker for a 30 N·m component set. It sits between the two known ends and rests on no quotation.
- Laifual's numbers are self-consistent [C]: 292,000 units × CNY 571 = 167 million, against 261 total − 68 modules − 24 workstations = 169 million.

### Gaps
- No prices found for Harmonic Drive, Nabtesco, Sumitomo, Spinea, Neugart, Wittenstein, Cone Drive, Han's or Nantong Zhenkang. These are sold by quotation, and StepperOnline's shop refused automated reading.
- Two reports differ slightly on Laifual (CNY 802 to 573 in 36Kr, 795 to 571 in Gasgoo). The prospectus itself was not read.

## 4. How are they made, why are harmonic and RV hard, and how far do home-made ones get?

### Takeaway
The hard part of a strain wave drive is one component: a steel cup machined from solid to a wall about a tenth of a millimetre thick, which must then survive over a billion bends (2 per input turn × 2,000 rpm × 7,000 h = 1.7 billion [C]). RV drives are hard because many ground parts must match each other to microns. Printed gearboxes now reach useful torque and have survived 57 to 60 hour tests, but they are roughly 10 to 100 times softer than steel ones and their backlash grows with use.

### Cited Findings

**Strain wave**
- Steps, from patents: hot forging, turning, tooth cutting, shot peening. Clamping a flexible blank from inside and outside while cutting very small teeth is the sensitive step. The bearing for the wave generator is also difficult [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).
- The flexspline is estimated at half the total manufacturing cost. For a size-20 cup, a 463 g billet becomes a 28 g part: 94% is swarf. A 20 mm cup has a wall of only 0.125 mm at the tooth root. Machining cost per cup hardly changes with volume or size [R/E] — [Hofmann et al. 2016](https://www.nature.com/articles/srep37773).
- That paper names the usual steel as "439" for normal use and 304L or 15-5PH stainless for space — [same](https://www.nature.com/articles/srep37773). I read "439" as a slip for 4340, since 439 is a soft stainless grade [E].
- Cast metallic-glass cups cracked at 300,000 to 600,000 turns even without load, so the cheap route had not matched steel [M] — [same](https://www.nature.com/articles/srep37773).
- Leaderdrive's founder describes years spent on micron-level flexspline processing, material recipe and special machines, and its own "P-type" tooth in 2013 [R] — [36Kr](https://eu.36kr.com/en/p/3965936541654273). At the end of 2025 only two Chinese firms were delivering strain wave drives for humanoids in volume [R, CIC] — [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729).

**Cycloidal and RV**
- Made on 5-axis machines with special bearings, some with raceways ground directly into the parts. Very sensitive to centre distance. A sensitivity study found runout of the eccentric mattered most for accuracy, then disc bearing clearance and pin groove and pitch errors. The authors' experience is that they are expensive, but less so than strain wave [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).
- Nabtesco's own description of its edge is matching parts to each other at high accuracy and repeatable quality [MC] — [Nabtesco Value Report 2025](https://www.nabtesco.com/cms/wp-content/uploads/value_report_2025_en.pdf).

**Planetary, worm.** Involute gears are the easy case: hobbing, shaping, skiving and grinding are mature and tolerate centre-distance error; load sharing between planets depends on carrier accuracy [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). Worms are steel (S45C, SCM440), cut or ground, sometimes induction hardened, running on bronze, iron or nylon wheels — [KHK](https://khkgears.net/new/worm_gear.html).

**Home-made and printed, with test results** [all M, by their builders]

| Build | Ratio | Result | Source |
|---|---|---|---|
| Printed cycloidal, PLA (Berkeley Humanoid Lite) | not read | About 90% gearbox efficiency; 319 N·m/rad; backlash up to 79 arcmin on fresh units, rising from about 34 to 100 arcmin over 60 h (read from graph); tested to 20 N·m | [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249) |
| Printed cycloidal, carbon-filled nylon and PC (Twente) | 13 | 70 N·m before sticking and plastic deformation, brief peaks just over 100 N·m; play 1.55° at 2.8 N·m friction, cut to 0.2° at 4.4 N·m friction with a split ring; about $327 per actuator | [Volbeda 2024](https://essay.utwente.nl/fileshare/file/103595/103595_Volbeda_MA_EEMCS.pdf) |
| Printed cycloidal, carbon-filled nylon (Roozing) | - | 1,468 N·m/rad | reported in [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249) |
| Printed planetary and Wolfrom, PLA/resin (Michigan) | 7.5 and 15 | 4.4 and 8.8 N·m continuous; under $200 each; 7.5:1 version ran 57 h (420,000 strides), 2% efficiency loss, 13 mrad (45 arcmin) backlash growth per unit | [Urs et al. 2022](https://arxiv.org/pdf/2202.12395) |
| Printed planetary and compound planetary, PLA | 7.2 and 14 | 60-80% and about 60% efficiency (96% and 94% predicted); backlash 0.59° and 2.6°; 243 and 202 N·m/rad | [COMPAct 2025](https://arxiv.org/pdf/2510.07197) |
| Printed strain wave vs cycloidal, PLA, same size | 25 | Both about 65% and 4.8 N·m with a small motor. With a larger motor the cycloidal reached 21.5 N·m; the strain wave cup failed at once and took a permanent set overnight | [HowToMechatronics](https://howtomechatronics.com/how-it-works/harmonic-vs-cycloidal-drive-designing-3d-printing-testing) |
| Printed capstan and belt arm (Forte) | - | 0.63 kg payload, 0.47 mm repeatability, whole arm $212 in materials | [arXiv 2507.15693](https://arxiv.org/pdf/2507.15693) |
| Printed capstan, 8.55:1 | 8.55 | Steel wire broke in under 5 h three times; Dyneema DM20 was best in a two-week test. No torque or efficiency figures given | [Aaed Musa](https://www.aaedmusa.com/projects/capstandrive) |

### Inferences
- Stiffness gap [C, N·m/rad × π/10,800]: printed gearboxes 0.06 to 0.43 N·m/arcmin, against 3.5 to 8.4 for steel units of similar torque. At 30 N·m the PLA cycloidal would wind up about 320 arcmin (over 5 degrees), a Spinea TS70 about 4.
- Ease of making at home, best first [E]: belt, capstan, printed cycloidal, printed planetary, printed Wolfrom, then strain wave. A printed strain wave drive is a demonstration, not a joint. A machined steel one is out of reach without gear-cutting and heat-treatment equipment.
- The metal cycloidal quasi-direct drive (10:1, 7 arcmin) is the most promising design to have made by a general machine shop, since it needs no thin flexing part.

### Gaps
- No source read gives the exact heat treatment, hardness or tolerance table for a commercial flexspline, nor a step-by-step cost breakdown for RV parts. That 40CrNiMoA is China's near-equivalent of 4340 and the common flexspline steel is my background knowledge, not something confirmed here.
- Berkeley's 90% uses commanded motor torque as the input, so it includes any torque-constant error.

## 5. Can force be controlled through each one?

### Takeaway
Through a high-ratio strain wave or cycloidal gear, motor current alone cannot tell you the joint torque to better than the gear's friction, roughly 10 to 25% of rated torque. A torque sensor after the gear brings that to about 0.4 to 0.7 N·m. Cable and low-ratio cycloidal drives have been measured at similar accuracy (0.1 to 1 N·m) with no sensor; I expect the same of low-ratio planetary and belt drives but found no direct measurement [E].

### Cited Findings
- **Sensor inside the gear.** Schaeffler's size-17, 100:1 strain wave gear with strain gauges on the flexspline: 0.42 N·m static error, 0.65 N·m average closed-loop error against a reference sensor (up to 0.35 Hz), 0.083 N·m added ripple, and 0.24 N·m Coulomb plus 0.17 N·m·s/rad viscous friction from the output bearing that it cannot see [M] — [Schuller et al., Frontiers 2024](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full). A robot with 0.4 N·m error in each joint would see worst-case tip force errors of up to 4.6 N, 2.65 N on average [C, by the authors] — [same](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full).
- **KUKA iiwa:** ±2% of each axis's maximum torque [MC] — [KUKA](https://www.kuka.com/en-us/products/robotics-systems/industrial-robots/lbr-iiwa). That is ±2 N·m on a 100 N·m axis [C].
- **Franka Research 3:** link-side torque sensors in all seven axes, 87 N·m limit on axes 1 to 4, guiding force about 2.5 N [MC]. The June 2026 datasheet gives no torque accuracy — [datasheet](https://franka.de/hubfs/Datasheet%20Franka%20Research%203_R02212_2.5_EN_June%202026.pdf).
- **Kinova Gen3** (strain wave): joint 7 sensor disagreed with an external reference by 27% RMS before compensating for ripple, friction and offset, and 11% after; ripple about ±0.2 N·m [M] — [Sensors 24(23):7465](https://www.mdpi.com/1424-8220/24/23/7465). A sensor alone is not enough at low torque.
- **Without a sensor:** 10:1 cycloidal, torque estimated from motor data to 1.0 to 2.5 N·m RMS depending on the model [M] — [Zhu et al.](https://arxiv.org/pdf/2410.16591). Printed cycloidal, within ±0.5 N·m up to 20 N·m [M] — [Berkeley Humanoid Lite](https://arxiv.org/pdf/2504.17249). Cable drive, under 0.4% average steady error [M] — [Hwangbo et al.](https://arxiv.org/pdf/1806.10632).
- Low ratio is not a free win: large motors for low ratios have more rotor inertia, and at the modest accelerations of cobots it is gearbox friction, not inertia, that dominates how hard a joint is to push [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf).

### Inferences
- **What sets the floor [C].** CSF-20-100: up to 4.5 N·m of back-drive friction, typically about half, against 0.42 to 0.65 N·m with a sensor. So a sensor is worth roughly 3 to 10 times in torque accuracy. Spinea TS70 at 13 N·m needs one even more.
- **Reflected friction for comparison.** Belt 7:1, 0.9 N·m including cogging; cycloidal 10:1, 1.4 to 2.0 N·m; strain wave 100:1, 2 to 4.5 N·m; preloaded cycloidal 75:1, up to 13 N·m.
- **Design choice [E].** Contact-rich joints: low-ratio planetary, belt or capstan with current control, or strain wave with an output torque sensor. Avoid preloaded high-ratio cycloidal without a sensor. Worms are unsuitable for force control because of low backward efficiency.

### Gaps
- No independently measured torque accuracy for iiwa or Franka was found, and DLR's own papers were not reached.
- No force-control test through a traction or magnetic drive at joint size was found.

## 6. Who supplies the market, how much, and where are prices going?

### Takeaway
Average strain wave prices in China have fallen about 42% at Leaderdrive (2017 to 2024) and 28% at Laifual (2023 to 2025), while both expand output, driven increasingly by humanoids. Nabtesco still dominates large RV gears by its own estimate and entered small gears aimed at humanoids at the end of 2025.

### Cited Findings
- **Shares.** Harmonic Drive Systems about 40% of the world strain wave market (2024), Leaderdrive about 12% (2025) [R] — [36Kr, 2 Sept 2026](https://eu.36kr.com/en/p/3965936541654273). In China by shipments in 2025: Leaderdrive 27.5%, Laifual 21.4%; by revenue 27.6% and 12.9% [R] — [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729). J.P. Morgan puts Leaderdrive at 30 to 40% of China, which disagrees [R] — [Humanoid.guide](https://humanoid.guide/leaderdrive-harmonic-reducers-surge-as-humanoid-demand-lifts-shares/).
- **RV.** Nabtesco claims about 60% of the world market for medium and large industrial robot joints [MC, own estimate] — [Nabtesco Value Report 2025](https://www.nabtesco.com/cms/wp-content/uploads/value_report_2025_en.pdf). Around 2020, cycloidal types were in over 75% of industrial robot joints, strain wave about 20%, planetary most of the rest [R] — [VUB](https://cris.vub.be/ws/portalfiles/portal/86918899/On_the_potential_of_high_ratio_planetary_gearboxes_for_next_generation_robots_vSubmitted.pdf). Shuanghuan holds over 25% of China's RV market [R] — [Pandaily, July 2026](https://pandaily.com/unitree-price-war-leaderdrive-harmonic-jul2026).
- **Volumes.** China shipped 1.4 million strain wave drives in 2025; forecast 20.7 million in 2030, with humanoids going from 11% to 82% of demand [R, a forecast by CIC in a listing document]. Laifual went from 143,000 to 292,000 units between 2024 and 2025 — [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729). Leaderdrive's capacity is 1 million a year, aiming for 1.5 million by the end of 2026, with humanoid work over 40% of its order book [R] — [36Kr, 4 Sept 2026](https://eu.36kr.com/en/p/3968463666098691).
- **Price trend.** Leaderdrive: about CNY 1,900 (2017) to 1,100 (2024), down 42%. Laifual: about 795 (2023) to 571 (2025), down 28%. Leaderdrive's gross margin: 52.2% (2021), 36.9% (2025), 32.3% (first half 2026); overseas 44.6% against 30.2% at home [R] — [36Kr](https://eu.36kr.com/en/p/3965936541654273), [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729).
- **Harmonic Drive Systems** names falling selling prices in China as a concern. Sales were ¥71.5 billion in FY2022, ¥55.7 billion in FY2023 and ¥55.6 billion in FY2024; its share in China went from 9.3% (2023) to 12.1% (2024), target 20% by 2030 [MC] — [HDS Report 2025](https://www.hds.co.jp/Portals/0/files/csr/HDSreport/2025/HDSREPORT2025_EN_w.pdf).
- **Per robot.** 14 to 20 strain wave drives in a humanoid, 3 to 6 in an ordinary industrial robot [R] — [Gasgoo](https://autonews.gasgoo.com/articles/market-industry/laifual-drive-launches-ipo-plans-to-list-on-june-30-2069799357594185729). About 14 in Tesla's Optimus [R, broker] — [36Kr](https://eu.36kr.com/en/p/3968463666098691).
- **Humanoid supply.** Unitree, UBTech and Agibot buy from Leaderdrive — [36Kr](https://eu.36kr.com/en/p/3965936541654273). Unitree says over 90% of its motors, reducers and controllers are its own design [R, prospectus] — [Pandaily](https://pandaily.com/unitree-price-war-leaderdrive-harmonic-jul2026). World humanoid shipments were 13,318 in 2025 [R, Omdia] — [Humanoid.guide](https://humanoid.guide/leaderdrive-harmonic-reducers-surge-as-humanoid-demand-lifts-shares/).
- **New entrants.** Nabtesco announced the RVmini at the end of 2025 and has the Monocrank series for humanoids in development, both stressing high rigidity and no ratcheting in falls and collisions [MC] — [Value Report 2025](https://www.nabtesco.com/cms/wp-content/uploads/value_report_2025_en.pdf). FluxWorks says its first standard magnetic gearbox ships in early 2027 [MC] — [FluxWorks](https://fluxworks.co/). IMSystems takes pre-orders for a traction drive kit [MC] — [IMSystems](https://imsystems.nl/products/).

### Inferences
- Strain wave drives cost a humanoid maker about CNY 8,000 (14 × 571) to 22,000 (20 × 1,100) at these averages [C]. With complete small humanoids sold under CNY 30,000 in 2026 — [Pandaily](https://pandaily.com/unitree-price-war-leaderdrive-harmonic-jul2026) — such robots cannot use strain wave gears throughout, which fits the move to in-house planetary joints [E].
- Leaderdrive's shipments were probably near 385,000 in 2025 [C: 27.5% × 1.4 million].
- Nabtesco's pitch attacks strain wave gears exactly at their weak point, ratcheting on impact.

### Gaps
- No company-filed unit volumes were read for Leaderdrive, Harmonic Drive or Nabtesco. A trade claim that Leaderdrive supplies 80 to 90% of humanoids that use strain wave gears was not checked.
- No RV price history was found. No price point for every year 2020 to 2026 was found; only the endpoints above.

## 7. Final comparison

### Takeaway
No type wins everywhere. For a 20 to 50 N·m joint: strain wave if precision and low weight matter and the joint will not be hit; steel cycloidal if it will; low-ratio planetary if force and shocks matter more than precision; belt or capstan if you must build it yourself.

### Cited Findings

Values come from sections 1 to 6, where each has its source and label. Ratings in words, and anything marked [E], are my judgement.

| Type | Ratio (one unit) | Torque density, rated N·m/kg | Efficiency | Backlash / lost motion | Stiffness at this size, N·m/arcmin | Back-drivable? | Shock | Life | Price, 1 piece, 20-50 N·m | Making it yourself |
|---|---|---|---|---|---|---|---|---|---|---|
| Strain wave | 30-160 | 25 (closed with shaft) to 79 (light unit); 143-160 bare parts | 68-87% at rated load and room temp; about 33% at 10% load | 0 backlash; 1 arcmin hysteresis | 4.5-8.4, rises with load | Poor: 11-15% of rated | Weak: 3.7× limit, ratchets at 6.5× | L10 7,000-10,000 h | $1,219; volume average CNY 571-1,100 | Not practical in steel; printed fails |
| Cycloidal, preloaded | 35-120 | 43-48 | 74-87% peak | <1.5 arcmin | 3.5-7 | Worst: 26-27% of rated | Good | L10 6,000 h | Not found | Printed: feasible. Steel: precision grinding |
| RV | 40-170 | 64 (245 N·m size; too big here) | 86% at rated, 65% at 30% load, slow | 1 arcmin | 61 (245 N·m size) | Poor: about 16% of rated | Best: 5× rated | 6,000 h | Not found | No |
| Cycloidal, low ratio, metal | 10-11 | 27 continuous, 64 peak, with motor | 82-90% | 7 arcmin | Not found | Good: about 5% of continuous torque | Good [E] | Not found | Not found | Machine shop, feasible |
| Planetary, 1 stage | 3-10 | 12-21 | 95% | 5 arcmin | Not found | Very good | Good: 3.7× | 20,000 h | $510-658 | Printed: 60-80%, 35 arcmin and up |
| Planetary, 2-3 stage | 15-100 | 16-39 | 90-94% | 4-11 arcmin | 8-10 (84-120 N·m size) | Good: about 1% friction | Good: 3.7× | 20,000 h | $736-871 | Printed, loose |
| Wolfrom / 3K / compound | 15-275 | 55 (one 350 N·m unit) | 84% catalogue; 90% both ways in best prototype; 60% printed | Printed 2.6°; preloaded near 0 | Printed 0.06 | Good only with optimised teeth | Good [E] | Not found | Not found | Printed: feasible, inefficient |
| Worm | up to 120 | Not found | 30-60% | Needs some | Not found | No, or barely | Fair [E] | Not found | Not found | Buy, don't make [E] |
| Spur gear train | up to about 6-10 per stage [E] | 150 (gears only, 6:1 design) | About 95% per stage | Present | Not found | Very good | Fair: single tooth carries load [E] | Not found | Not found | Easy with bought gears [E] |
| Timing belt | up to 7-9 | Not found; bulky | Over 95% claimed, less when tight | Low | 0.4 | Very good: 0.9 N·m | Good: belt absorbs [E] | Not found | Cheap parts | **Easiest** |
| Capstan / cable | 5-10 | 326 (parts only, 6:1 design) | 95-96% measured | 0 | 0.5 | **Best** | Good [E] | 20,000-250,000 cycles, falls steeply with load | Cheap parts | Easy; travel limited to about 270° |
| Magnetic | 5.75 and 20 (prototypes) | 7 (magnets only, one prototype) | 65-97% | 0, springy | Low | Good | **Slips, no damage** | No wear except bearings | Not sold yet | Hard [E] |
| Traction | 25-200 | 182 (core only) | 80-90% claimed | 0.2 arcmin | 25 | Claimed | Slips at 1.2× | Not published | On inquiry | No |

### Inferences
- **Single most useful correction to catalogue thinking.** Rank gearboxes by efficiency and friction at 10 to 30% load, not by peak efficiency. On that basis planetary, belt and capstan lead clearly and strain wave, cycloidal and RV bunch together at the bottom.
- **Practical starting points for one 20 to 50 N·m joint [E].**
  1. Lowest risk to buy: strain wave size 20 to 25 with an output torque sensor and mechanical stops or software limits against impact.
  2. Best for legs or contact: 6:1 to 10:1 single-stage steel planetary or metal cycloidal with a large flat motor.
  3. Cheapest to build and still precise: capstan (synthetic rope, bend ratio at least 8:1) or two-stage belt with an output encoder.
  4. Watch, don't depend on yet: traction and magnetic drives, which lack published life or independent joint-size tests.

### Gaps
- The torque densities for spur, capstan and traction exclude housings and bearings, so they flatter those types. A fair comparison would need complete joints weighed on one basis.
- Cells marked "Not found" were not estimated, because no source read supported a number.
