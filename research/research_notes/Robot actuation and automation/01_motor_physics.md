# The physics of electric motors for robot joints, and what truly limits them

Notes written 31 December 2026. How each number was obtained is tagged:
**[M]** measured by an independent party; **[C]** maker's claim (datasheet or product page); **[S]** simulated by the cited authors; **[X]** computed here, formula shown; **[E]** estimate resting on assumptions that are stated.
Symbols: T torque, r gap radius, l stack length, σ mean airgap shear stress, Km motor constant (N·m/√W), Rth winding-to-ambient thermal resistance, N gear ratio, J rotor inertia. "Km²/kg" is torque² per watt per kilogram.

## 1. Where does torque come from, and how does it scale with size?

### Takeaway
Torque is a shear stress acting on the airgap surface times the radius: T = 2πr²l·σ, or 2σ per unit of rotor volume. Heat limits σ to roughly 10–30 kPa continuous in small air-cooled joint motors and iron saturation limits it to roughly 40–80 kPa for seconds, so torque is bought almost entirely with diameter, then length, and only slightly with cleverness.

### Cited Findings
- Definition: average airgap shear stress <τ>; T = 2πr²l<τ>; torque per rotor volume = 2<τ>. The stress is the product of airgap flux density (set by magnet and iron) and surface current density (set by cooling and insulation temperature). Practical range: "a few kPa" in small machines to about 100 kPa in very large, well-cooled ones. — [MIT 6.685 course notes, ch. 1](https://www.ocw.mit.edu/courses/6-685-electric-machines-fall-2013/06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1.pdf)
- Scaling: with surface currents fixed and everything (including the gap) scaled together, torque goes as length³ and shear stress is constant with size. If the gap is held fixed, torque goes as length⁴. Real machines do somewhat better again, because winding depth, and so surface current, grows with size. — [MIT 6.685 course notes, ch. 4](https://www.ocw.mit.edu/courses/6-685-electric-machines-fall-2013/a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4.pdf)
- A small-servo study states that shear stress is half the product of peak flux density and peak linear current density, and is independent of machine size to first order. Its simulated 8-pole permanent-magnet motor gives about 8.5 kPa at 5 A/mm² (their stand-in for continuous, air-cooled running) from 100 to 300 mm diameter; 10 A/mm² stands in for near-peak. [S] — [Homiller, Feng, Zhou, NSF repository](https://par.nsf.gov/servlets/purl/10608857)
- Pancake argument, for thin rotor and stator rings of fixed thickness and fixed current density: torque per mass ∝ r; torque per rotor inertia ∝ 1/r; Km² ∝ r³l. Axial length does not change torque per mass, because a longer motor is the same as several motors on one shaft. — [Wensing et al., author's proof](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Checked by those authors against one maker's catalogue (Emoteq HT): torque per mass ∝ r^0.8, torque per inertia ∝ r^−1.6, Km² ∝ r^4.1. [authors' fit to maker data] — [Wensing et al.](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Same paper: at fixed motor mass and fixed output torque with an ideal gearbox, reflected inertia does not depend on gap radius; a bigger radius simply needs less gearing. A gearless motor for that robot would have been 76.2 cm across and 5 mm long, so it was ruled out. — [Wensing et al.](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Disagreement: Urs et al. argue that "maximise gap radius" is a poor selection rule. The small inner-rotor RI50 (gap radius 14.6 mm) has about 3.4× lower J/Km² than the large outrunner U8 (40.8 mm). In an inner-rotor motor the stator lies outside the gap, so there is much more room for copper at the same gap radius. [M] They concede the U8 still has more torque per kg. — [Urs, Enninful Adu, Rouse, Moore 2022](https://arxiv.org/pdf/2202.12365)
- Axial-flux geometry: torque goes as diameter³ rather than diameter² × length. — [CMU PCB motor paper](https://arxiv.org/html/2509.23561v2), [Wikipedia, axial flux motor](https://en.wikipedia.org/wiki/Axial_flux_motor)

### Inferences
- **Shear stress in real joint motors** [X], σ = T/(2πr²l):

| Motor | r, l (mm) | Continuous | Short peak | Basis |
|---|---|---|---|---|
| U8 outrunner | 40.8, 8 (Urs) | 0.86 N·m → 10 kPa | 3.3–3.5 N·m → 40–42 kPa (1–20 s) | measured torque, see section 3 |
| RI50 inner rotor | 14.6, 16 (Urs) | 0.58 N·m → 27 kPa | 1.67 N·m → 78 kPa | CubeMars torque ratings, not verified |
| ILM85x26 | about 30.5 (my estimate from the 52 mm bore and 85 mm outside), 26 | 2.9 N·m → about 19 kPa | 9.37 N·m → about 62 kPa | TQ torque ratings; radius is [E] |

- **One formula to derive everything from** [X]. Put T = 2πr²l·B·(k·J·h) over copper loss ρJ²·2πr·h·k·(l+l_e):
  Km² = T²/P = (2π/ρ)·k·B²·h·r³·l·[l/(l+l_e)]
  with ρ copper resistivity, k copper fraction of the slot ring, B rms gap flux density, h slot depth, l_e the extra length of the end turns. Current density cancels: Km is pure geometry, copper fill and magnet strength.
  - Sanity check, U8: r = 40.8 mm, l = 8 mm, with assumed h = 10 mm, k = 0.2, B = 0.6 T, l/(l+l_e) = 0.3 gives Km ≈ 0.21; measured is 0.22–0.23. The assumed values are plausible, not measured, so this shows only that the scale is right. [E]
  - End turns are what stop the pancake. TQ's 85 mm motors with 4, 13, 23 and 26 mm stacks have Km²/l of 4.4, 8.4, 10.0 and 10.4 (×10⁻³). A single l_e ≈ 8.5 mm reproduces all four within about 1%. So a 4 mm stack wastes two thirds of its copper heat in end turns and a 26 mm stack a quarter. [X from [TQ ILM data](https://www.tq-group.com/filedownloads/files/products/robodrive/data-sheets/en/DRVA_DB_Servo-Kits_ILM_EN_Rev0414_Web.pdf)]
- **Scaling a whole motor by a factor L** (all dimensions, same materials) [X]: Km ∝ L^2.5, Km²/kg ∝ L², peak (saturation) torque ∝ L³, and continuous torque ∝ L^3.5 if heat leaves through the surface, or L⁴ if current density is held constant. The exponents 3.5–4 belong to *continuous torque*, not to Km. Doubling size gives 5.7× Km and 11× continuous torque for 8× the mass. Halving size leaves 9% of the torque with 12.5% of the mass: small joints must be geared harder.
- **Test against catalogues** [X], least squares on logs, m in kg: TQ (14 motors) Km = 0.80·m^1.00; T-Motor (19) Km = 0.61·m^0.84; CubeMars bare motors (18) Km = 0.64·m^0.99; all 51 together Km ≈ 0.63·m^0.93, R² = 0.97 from 16 g to 5 kg. Theory for isometric scaling is m^0.83. For sizing, **Km ≈ 0.7 N·m/√W per kg** (median 0.72, range 0.43–1.05). The fitted line is within ±30% for most of the motors and within ±40% for all.

### Gaps
- The textbook tables of shear stress by cooling method (Miller; Pyrhönen) could not be opened, so no sourced band is given for "liquid-cooled" beyond MIT's 100 kPa upper end and a source saying liquid-cooled machines normally stay below 30 A/mm² (section 3).
- Few makers publish gap radius, so shear stress cannot be computed for most catalogue motors.

## 2. Why does the motor constant, and not peak torque, describe a motor? What are real values?

### Takeaway
Km says how much heat a given torque costs, P = (T/Km)², whatever the voltage or number of turns. Peak torque depends on how many seconds and degrees the maker allowed. Bare pancake-shaped motors deliver Km²/kg of about 0.05–0.14 at 100–200 g, 0.1–0.6 at 300–700 g and 0.4–1.2 at 1–8 kg. Some catalogues overstate Km by up to √2, which hides a factor of two in heat.

### Cited Findings
- Km = Kt/√R; the U8's Km is 0.23 N·m/√W against 0.04 for a Maxon EC30 4-pole (200 W, 300 g), the usual motor in wearable robots until then. [M for the U8; the Maxon figure is from its specification] — [Lee, Pan, Rouse, IROS 2019](https://par.nsf.gov/servlets/purl/10297861)
- J/Km² (the mechanical time constant) is independent of gear ratio and, in ideal scaling, of motor size, yet real motors of equal Km differ by nearly 10×. TQ RoboDrive motors score especially well. — [Urs et al. 2022](https://arxiv.org/pdf/2202.12365)
- Bench characterisations by one university group. U8: Kt 0.141 N·m/A (95% interval 0.140–0.142), inertia 1.21×10⁻⁴ kg·m², terminal resistance 186 mΩ, 240 g. [M] — [Lee et al.](https://par.nsf.gov/servlets/purl/10297861). RI50: Kt 0.105 ± 0.002, phase resistance 0.705 Ω, Km 0.118, 193 g. [M] — [Urs et al.](https://arxiv.org/pdf/2202.12365)
- Six cheap hobby motors characterised on a bench [M]: Km 0.0901 (167 g, $39.20), 0.0930 (183 g, $52.69), 0.0800 (173 g), 0.0662 (162 g, $43.29), 0.0493 (100 g, $32.91), 0.0497 (90 g, $14.49), at 2016 prices. — [Ben Katz](https://robot-daycare.com/posts/2016-01-06-motor-characterization-for-small-running-robots/)
- Makers' Kt cannot be trusted blindly: a 76 mm frameless motor measured 0.0989 N·m/A against a nominal 0.115, and the authors say their tests "routinely" find maker figures 15–20% high. [M] — [AthenaZero, supplementary text, 2026](https://arxiv.org/pdf/2609.19194)
- Km falls when hot. One maker prints both: 0.103 cold against 0.085 hot (155 °C winding), 1.40 against 1.15 for its biggest, so 17–20% lower. [C] — [Novanta/Celera Omni+ data sheet](https://novanta.com/robotics-automation/wp-content/uploads/sites/3/2026/03/Omni__Motors_Data_Sheet_English.pdf)

**Table 1. Motors.** Km in N·m/√W at 20–25 °C. Unless marked, Km is the maker's figure [C]; Km²/kg is [X]. "≈" means Km was computed here from KV and resistance (method below) because the maker gives none or gives an inflated one. Torques are makers' continuous/peak ratings, with different cooling assumptions, so compare Km rather than torque. Prices are list prices for one, checked December 2026; "n/p" = not published.

| Motor (type) | OD, mm | Mass, kg | Km | Km²/kg | T cont / peak, N·m | Price |
|---|---|---|---|---|---|---|
| [TQ ILM25x08](https://www.tq-group.com/filedownloads/files/products/robodrive/data-sheets/en/DRVA_DB_Servo-Kits_ILM_EN_Rev0414_Web.pdf) (frameless inner rotor) | 25 | 0.025 | 0.0197 | 0.016 | 0.063 / 0.204 | n/p |
| TQ ILM38x12 (same sheet) | 38 | 0.089 | 0.064 | 0.046 | 0.23 / 0.76 | n/p |
| TQ ILM50x14 (same) | 50 | 0.135 | 0.136 | 0.137 | 0.54 / 1.75 | n/p |
| [TQ ILM70x18](https://www.tq-group.com/filedownloads/files/products/robodrive/extended_data-sheets/DRVA_DB-ILM-Kits_ILM70x18_Rev201.pdf) | 69 | 0.330 | 0.266 | 0.214 | 1.25 / 4.05 | n/p |
| [TQ ILM-E70x18](https://www.tq-group.com/filedownloads/files/products/robodrive/extended_data-sheets/DRVA_DB-ILM-Kits_ILM-E70x18_Rev0101.pdf) (cheaper line) | 70 | 0.292 | 0.271 | 0.252 | 1.20 / 3.92 | n/p |
| [TQ ILM85x26](https://www.tq-group.com/filedownloads/files/products/robodrive/extended_data-sheets/DRVA_DB-ILM-Kits_ILM85x26_Rev201.pdf) | 85 | 0.670 | 0.52 | 0.404 | 2.9 / 9.37 | n/p |
| [TQ ILM115x25](https://www.tq-group.com/filedownloads/files/products/robodrive/extended_data-sheets/DRVA_DB-ILM-Kits_ILM115x25_Rev200.pdf) | 115 | 1.070 | 0.87 | 0.707 | 3.9 / 12.7 | n/p |
| [Kollmorgen KBM-14X02](https://s3.amazonaws.com/tsisolutions/specifications/Kollmorgen_KBM-KM_SERIES.pdf) (frameless, long) | – | 1.59 | 0.225 | 0.032 | 2.08 / 6.8 | n/p |
| Kollmorgen KBM-17X02 (same) | – | 1.87 | 0.359 | 0.069 | 3.6 / 12.3 | n/p |
| Kollmorgen KBM-25X02 (same) | – | 3.27 | 0.733 | 0.164 | 8.75 / 29.7 | n/p |
| [Allied Megaflux MF0060032](https://www.alliedmotion.com/wp-content/uploads/datasheets/Megaflux_Frameless_Torque_Motors_MF0060_R7d.pdf) (thin ring) | 60 | 0.42 | 0.16 | 0.061 | 0.79 / 10.5 | n/p |
| [Allied MF0210025](https://www.alliedmotion.com/wp-content/uploads/datasheets/Megaflux_Frameless_Torque_Motors_MF0210_R7d.pdf) | 230 | 4.57 | 1.98 | 0.86 | 19.4 / 143 | n/p |
| Allied MF0210050 (same) | 230 | 8.30 | 3.18 | 1.22 | 36.5 / 290 | n/p |
| [Omni+ OPH-060-025](https://novanta.com/robotics-automation/wp-content/uploads/sites/3/2026/03/Omni__Motors_Data_Sheet_English.pdf) | 60 | 0.34 | 0.164 | 0.079 | 0.79 / 2.44 | n/p |
| Omni+ OPH-100-025 (same) | 100 | 0.816 | 0.461–0.495 | 0.26–0.30 | 3.1–3.4 / 8.0–8.8 | n/p |
| Omni+ OPH-130-050 (same) | 130 | 2.73 | 1.33–1.40 | 0.65–0.72 | up to 12.5 / 41.2 | n/p |
| [ThinGap LSI 75-30](https://www.thingap.com/wp-content/uploads/2026/02/LSI-75-30-Datasheet-Rev-H.pdf) (slotless) | 75 | 0.390 | 0.182 | 0.085 | 1.04 / 5.49 (1 s) | n/p |
| [ThinGap LSI 152-29](https://www.thingap.com/wp-content/uploads/2026/02/LSI-152-29-Datasheet-Rev-G.pdf) (slotless) | 152 | 0.722 | 0.486 | 0.327 | 3.87 / 41.3 (1 s) | n/p |
| [ThinGap LSI 224-67](https://www.thingap.com/wp-content/uploads/2026/02/LSI-224-67-Datasheet-Rev-B.pdf) (slotless) | 224 | 4.875 | 2.02 | 0.837 | 25.5 / 218 (1 s) | n/p |
| [Faulhaber 4221 BXT R](https://www.faulhaber.com/fileadmin/Import/Media/EN_4221_BXTR_DFF.pdf) (flat outrunner) | 42 | 0.127 | ≈0.047 | 0.017 | 0.134 / – | n/p |
| [T-Motor U8 Lite KV100](https://store.tmotor.com/product/u8-lite-u-efficiency-kv190.html) (outrunner) | – | 0.238 | ≈0.23 (measured 0.23) | 0.22 | 0.86 / 3.5 measured | $300 |
| [T-Motor U12 II KV60](https://store.tmotor.com/product/u12-v2-kv60-u-efficiency.html) | – | 0.803 | ≈0.58 | 0.42 | – | $370 |
| [T-Motor U15 II KV80](https://store.tmotor.com/product/u15-v2-motor-u-power-kv80.html) | – | 1.74 | ≈1.09 | 0.68 | – | $690 |
| [T-Motor U15XXL KV29](https://store.tmotor.com/product/u15xxl-manned-aircraft-uav-motor.html) | – | 5.13 | ≈2.3 | 1.06 | – | $1,999 |
| [T-Motor MN5212 KV340](https://store.tmotor.com/product/mn5212-kv340-motor-navigator-type.html) | – | 0.249 | ≈0.107 | 0.046 | 0.50 / 1.6 measured | $110 |
| [CubeMars RI50 KV100](https://www.cubemars.com/product/ri50-kv100-frameless-inrunner-torque-motor.html) (frameless inner rotor) | 54 | 0.181 | ≈0.080 (claims 0.101) | 0.035 | 0.58 / 1.67 | $62 |
| [CubeMars RI100 KV105](https://www.cubemars.com/product/ri100-kv105-frameless-inrunner-torque-motor.html) | 104 | 0.500 | ≈0.256 (claims 0.363) | 0.131 | 1.76 / 4.95 | $149 |
| [CubeMars RI85-PH KV85](https://www.cubemars.com/product/ri85-ph-kv85-potting-frameless-torque-motor.html) (potted) | 85 | 0.411 | ≈0.26 | 0.166 | 2.0 / 5.0 | $148 |
| [CubeMars RI115-PH KV40](https://www.cubemars.com/product/ri115-ph-kv40-potting-frameless-torque-motor.html) (potted) | 115 | 1.108 | ≈0.69 | 0.43 | 5.5 / 16 | $200 |
| [CubeMars RO50 KV108](https://www.cubemars.com/product/ro50-kv108-lite-without-hall-frameless-torque-motor.html) (frameless outrunner) | 62 | 0.105 | ≈0.087 | 0.072 | 0.30 / 0.90 | $66 |
| [CubeMars GL60 KV25](https://www.cubemars.com/product/gl60-kv25-gimbal-motor.html) (gimbal) | 69 | 0.230 | 0.192 (≈0.189) | 0.156 | 0.60 / 1.75 | $109 |
| [CubeMars GL80 KV30](https://www.cubemars.com/product/gl80-kv30-gimbal-motor.html) (gimbal) | 87 | 0.315 | 0.265 (≈0.264) | 0.221 | 1.0 / 2.9 | $182 |
| [CubeMars GL100 KV10](https://www.cubemars.com/product/gl100-kv10-gimbal-motor.html) (gimbal) | 107 | 0.698 | 0.633 (≈0.631) | 0.570 | 3.0 / 7.7 | $273 |

### Inferences
- **A convention-proof way to get Km** [X]. For a three-phase sinusoidal motor, Km = 9.549/(KV·√R_LL), with KV in rpm per volt (peak line-to-line) and R_LL the terminal-to-terminal resistance. It follows from energy conservation. It gives 0.232 for the U8 from the maker's KV100 and 170 mΩ against 0.23 published from measurement, and it reproduces TQ and Kollmorgen, whose Km equals T/√(copper loss) (TQ 85x26: 2.9/√31.7 = 0.515).
- **The CubeMars catalogue mixes at least three Kt definitions** [X]. Listed Kt divided by 9.549/KV is 1.00 for GL gimbal, RO-lite and most newer AK parts, about 1.2 for potted RI-PH parts (the rms-amp convention, √1.5), and 1.42 for the RI100 (√2). Listed Km is Kt/√R_LL, so it inherits the error: the RI100's 0.363 should be about 0.256, twice the heat for the same torque. The AK10-9 fell from Km 0.45 ([V2.0](https://www.cubemars.com/product/ak10-9-v2-0-kv60-robotic-actuator.html)) to 0.32 (V3.0) at the same KV. Recompute any Km before comparing makers.
- **Cost of Km²** [X] (price/Km², a fair unit because heat goes as 1/Km²): about $420 for the RI115-PH, $370–500 for the largest T-Motor units, $690 for the GL100, $1,100 for the U12 II, $2,200–2,700 for 0.4–0.5 kg frameless parts, $5,600 for the U8, and from about $6,000 upward for motors under 200 g. **Large diameter is cheaper per unit of holding ability as well as lighter.**
- **Weight for weight, premium buys 1.6×.** At about 1.1 kg, TQ's ILM115x25 has 1.6× the Km²/kg of the RI115-PH; at 0.67–0.70 kg the GL100 gimbal motor (0.57) beats the ILM85x26 (0.40), because it is wider (107 mm). Long, slim industrial servos (Kollmorgen KBM) have roughly 4–20× less Km²/kg than pancakes of similar mass.
- **Continuous torque per bare kg is remarkably flat**: 1.4–4.3 N·m/kg for TQ, 1.9–4.7 for Megaflux, 1.3–2.7 for KBM, up to 4.6 for Omni+, 5.2–5.4 for large ThinGap, 3.6 for the U8 (measured) [X]. Peak is 5–14 N·m/kg for TQ, about 27 for the custom MIT Cheetah motor and 25–36 for Megaflux.
- **Fundamental gearing result** [X]. To hold T_out with copper loss P you need N = T_out/(Km·√P). The rotor inertia felt at the joint is then N²J = (J/Km²)·T_out²/P. It depends only on the motor's mechanical time constant, not on its size. For 40 N·m at 20 W:

| Motor | J/Km², ms | N needed | Reflected inertia, kg·m² |
|---|---|---|---|
| U8 | 2.4 | 40 | 0.19 |
| ILM70x18 | 0.45 | 34 | 0.036 |
| ILM85x26 | 0.39 | 17 | 0.031 |
| ILM115x25 | 0.52 | 10 | 0.042 |
| MF0210025 (4.6 kg) | 1.2 | 4.5 | 0.094 |

  So select on low J/Km² first, then on enough Km to keep N down to one or two gear stages.

### Gaps
- No list price was found for TQ, Kollmorgen, Allied/Allient, Novanta/Celera, ThinGap or Faulhaber. A trade article puts Chinese frameless motors 30–50% below Western ones (secondary, unverified) — [humanoid.guide](https://humanoid.guide/frameless-torque-coreless-motors-humanoid-joints/).
- Kollmorgen TBM2G and maxon EC flat/frameless tables could not be opened (sites refused automated access); Moog was not reached. The KBM sheet's Km for the 14X03 (2.79) is evidently a misprint for 0.279 and was left out.
- RI50 is unresolved. Published measured Km is 0.118; the same paper's back-EMF (0.094 V·s/rad) and resistance give 0.079 with the formula above, and its torque slope gives 0.102 if the driver's current is peak phase current. That is a 2.2× spread in heat for one motor. Its inertia is disputed too: 90 g·cm² measured against 22.8 on the [maker's page](https://www.cubemars.com/product/ri50-kv100-frameless-inrunner-torque-motor.html). With Km = 0.079 the RI50's claimed 3.4× advantage over the U8 in J/Km² shrinks to about 1.6× [X].
- T-Motor's "internal resistance" was verified as terminal-to-terminal only for the U8; other "≈" T-Motor values assume the same.

## 3. What sets the limits: heat, saturation, magnets, insulation and time?

### Takeaway
At joint speeds the continuous limit is copper heat escaping through the housing: T_cont = Km·√(ΔT/(1.4·Rth)), which predicts the measured U8 within a few percent. Peak torque is a time limit (winding heat capacity, seconds) capped by iron saturation, at about 3× rated torque in TQ's motors. Magnets, not wire, set the lowest temperature limit, and dysprosium or terbium is what buys it back.

### Cited Findings
**Copper heat, thermal resistance, time constants**
- U8, bare in still air [M]: winding-to-housing 0.5 K/W, housing-to-ambient 4.2 K/W, winding time constant 12.9 s, whole motor 549 s. A slightly heavier housing gave 1.1 and 3.5 K/W, 65 s and 671 s. Their model at a 125 °C winding: 7.6 A continuous and 23.8 A for 20 s (28.7 A with the better housing). — [Lee et al.](https://par.nsf.gov/servlets/purl/10297861)
- Direct stall tests to a steady 125 °C winding, 22 °C ambient, no cooling [M]: MN5212 with 3:1 belt 1.51 N·m continuous and 4.8 N·m for 1 s at the output (0.50 and 1.6 at the motor). The same table lists the U8 at 0.86 N·m continuous and 3.5 N·m peak, taken from the Minitaur paper. — [Stanford Doggo](https://arxiv.org/pdf/1905.04254)
- RI50 inside a plastic actuator [M]: 1.09 + 6.68 K/W with no fan, 0.83 + 1.44 with small fans (3.5× better, nearly double the continuous torque). Heat capacity: windings 16–18 J/K, body 138–146 J/K. The 7.5:1 actuator makes 4.4 N·m continuous, 7.5 for 20 s, 19.1 for 2 s (thermally computed; not all tested). — [Urs et al., open-source actuators](https://arxiv.org/pdf/2202.12395)
- Makers' thermal conditions differ greatly. TQ warns that behaviour depends strongly on installation and quotes copper losses of only 5–32 W at rated torque [C] — [TQ ILM](https://www.tq-group.com/filedownloads/files/products/robodrive/data-sheets/en/DRVA_DB_Servo-Kits_ILM_EN_Rev0414_Web.pdf). Kollmorgen rates at a 155 °C winding on a 10 × 10 × ¼ in heat sink (0.56–0.92 K/W here) — [KBM](https://s3.amazonaws.com/tsisolutions/specifications/Kollmorgen_KBM-KM_SERIES.pdf). Allied rates at 130 °C on an aluminium plate, 381 mm square for the 230 mm motor (0.68 K/W for the 4.6 kg version) — [MF0210](https://www.alliedmotion.com/wp-content/uploads/datasheets/Megaflux_Frameless_Torque_Motors_MF0210_R7d.pdf).
- Current density: 7.6 A/mm² has been used as a stand-in for a thermally sound traction machine; liquid-cooled machines typically stay under 30 A/mm². — [Fahimi et al. review, 2023](https://par.nsf.gov/servlets/purl/10537231)

**Saturation and peak ratings**
- TQ defines peak torque as the point where torque has fallen 20% below the straight line, about 3.2× rated for every size [C]. — [TQ ILM85x26](https://www.tq-group.com/filedownloads/files/products/robodrive/extended_data-sheets/DRVA_DB-ILM-Kits_ILM85x26_Rev201.pdf)
- MIT distinguishes three ceilings: continuous (thermal), saturation (iron full, Kt falls, but control can compensate) and demagnetisation (permanent damage). Their custom motor was designed for saturation torque: about 27 N·m/kg against 9 for the catalogue motor it replaced. — [Wensing et al.](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Slotless motors have almost no iron to saturate, so their peaks are purely thermal: ThinGap's 152 mm motor is rated 3.87 N·m continuous, 24 for 3 s, 41.3 for 1 s. [C] — [ThinGap LSI 152-29](https://www.thingap.com/wp-content/uploads/2026/02/LSI-152-29-Datasheet-Rev-G.pdf)

**Magnets**
- One maker's grade table: maximum working temperature 80 °C (plain), 100 (M), 120 (H), 150 (SH), 180 (UH). Room-temperature coercivity about 12, 14, 17, 20 and 25 kOe. Remanence falls 0.12% per °C; coercivity falls 0.51–0.62% per °C. [C] — [Arnold neo catalogue](https://www.arnoldmagnetics.com/wp-content/uploads/2019/06/Arnold-Neo-Catalog.pdf)
- Typical dysprosium by weight (1985–2011 practice): under 0.5% plain, 1.4 M, 2.8 H, 4.2 SH, 6.5 UH, 8.5–11 EH/AH. Dysprosium raises coercivity and slows its fall with heat, but lowers remanence. Grain-boundary diffusion of dysprosium or terbium cuts SH from over 4% to about 2%, and 8–11% grades to 4–5%. [C, 2015] — [Arnold, role of dysprosium](https://www.arnoldmagnetics.com/wp-content/uploads/2017/10/Important-Role-of-Dysprosium-in-Modern-Permanent-Magnets-150906.pdf)
- A 2025 supplier list marks M and H grades up to N45H (120 °C) as free of heavy rare earths and needing no Chinese export licence. [C] — [Alliance](https://allianceorg.com/wp-content/uploads/2025/05/Heavy-Rare-Earth-Free-NdFeB-Magnets-Not-Requiring-an-Export-License.pdf)
- The rotor can be the colder limit: ThinGap allows 130 °C in the stator but 85 °C in the rotor. [C] — [ThinGap LSI 75-30](https://www.thingap.com/wp-content/uploads/2026/02/LSI-75-30-Datasheet-Rev-H.pdf)

**Insulation**
- Hot-spot classes: B 130 °C, F 155, H 180, N 200, R 220. Rule of thumb: life halves for every 10 °C; nothing fails suddenly at the class temperature. — [Wikipedia, insulation system](https://en.wikipedia.org/wiki/Insulation_system)

**Iron loss and pole count**
- U8 (21 pole pairs) no-load current: 65 mA offset plus 1.12 mA per rad/s up to 160 rad/s. [M] — [Lee et al.](https://par.nsf.gov/servlets/purl/10297861)

### Inferences
- **Continuous torque from first principles** [X]: copper gains about 40% resistance over a 100 °C rise, so T_cont = Km·√(ΔT/(1.4·Rth)). U8: 0.225·√(103/(1.4·4.7)) = 0.89 N·m; reported 0.86. Lee's own model says 7.6 A × 0.141 = 1.07, which looks about 20% optimistic because it appears to count I²R once rather than for three phases.
- **Heat budget**: the two stall tests above imply that a 250 g motor in still air sheds 20–31 W of hot copper loss at 125 °C (15–22 W if computed with cold resistance) [X]. A 1 kg motor on a good aluminium structure sheds perhaps 50–100 W. A useful conservative design budget is 20 W per joint. [E]
- **Peak against continuous**: at 20 s the U8 makes 3.3 N·m at about 220 W, roughly 15× the heat of its 0.86 N·m continuous point for 3.9× the torque. Heating with no escape is J²ρ/(density·c): 0.5 K/s at 10 A/mm², 2 K/s at 20, 8 K/s at 40 [X, copper at 20 °C]. A 100 °C rise at 40 A/mm² therefore takes about 12 s, less as the copper heats. Small motors overheat much faster: TQ's peak rating means about 6,000 W per kg of motor at 25 mm diameter and 310 W/kg at 115 mm ((T/0.8Km)²/mass) [X].
- **Magnet margin** [X from Arnold's coefficients]: a plain N42 falls from 12 to about 6 kOe at 100 °C; H still has 9, SH 11, UH 15. Kt drops about 10% for an 80 °C magnet rise, so holding the same torque costs a further 20% in heat, on top of copper's rise. A geared joint whose rotor stays below 100 °C can use M or H grades with no heavy rare earth. High-torque designs that run hot are what force SH or UH.
- **Iron loss** [X]: at 160 rad/s (1,530 rpm, 535 Hz electrical) the U8's no-load drag is about 34 mN·m, or 5.5 W: a quarter of its heat budget, zero at standstill. It is irrelevant to holding but limits how fast a geared motor with many poles may spin all day.

### Gaps
- No measured demagnetisation event for a robot motor was found, and no joint-motor maker checked states its magnet grade.
- An excerpt of Katz's MIT thesis says Kt drops 12% at maximum current in the Mini Cheetah motor; the full text could not be opened to confirm it — [MIT DSpace](https://dspace.mit.edu/bitstream/handle/1721.1/118671/1057343368-MIT.pdf).

## 4. Which topologies are possible, and what torque density has been shown?

### Takeaway
Permanent-magnet radial-flux motors with toothed iron stators win on torque per watt, per kilogram and per dollar at joint size. Axial flux wins on thickness and per volume, slotless on smoothness, and magnet-free machines on material cost. None has shown a clear advantage in torque per kilogram in a tested robot-sized motor.

### Cited Findings

| Topology | Best evidence found | Why used, or not, in robots |
|---|---|---|
| Inner rotor, slotted | TQ 85x23, 0.62 kg: 2.57 N·m rated, 8.31 peak = 4.1 and 13.4 N·m/kg [C] ([TQ](https://www.tq-group.com/filedownloads/files/products/robodrive/data-sheets/en/DRVA_DB_Servo-Kits_ILM_EN_Rev0414_Web.pdf)) | Lowest inertia per Km², heat leaves through the housing. The default frameless joint motor |
| Outer rotor, slotted | U8, 240 g: 0.86 N·m continuous, 3.5 peak = 3.6 and 14.6 N·m/kg [M] ([Doggo](https://arxiv.org/pdf/1905.04254)) | Cheap from drone volumes, larger gap radius; 4–6× the J/Km² of the better inner rotors, and heat must leave through the inner hub |
| Axial flux, slotted | Robot-dog motor, 0.60 kg: 2.72 N·m rated, 7.6 peak [prototype tested, figures mainly S] ([Quan et al. 2025](https://www.mdpi.com/2076-3417/15/6/3327)). Honda: 1.48× the torque per volume of the radial motor it replaced, 1.34× in the manufacturable version, using a double stator and Halbach-type rotor [M] ([Honda R&D](https://global.honda/en/technical-review/PDF/023-2/023-2_57e.pdf)) | Very thin. Strong axial pull strains the gap supports ([review](https://par.nsf.gov/servlets/purl/10537231)); no major humanoid maker had confirmed it in production joints as of October 2026 ([humanoid.guide](https://humanoid.guide/axial-flux-motors-humanoid-joints/), secondary) |
| Slotless / airgap winding | ThinGap 152-29, 0.72 kg: 3.87 N·m continuous = 5.4 N·m/kg, zero cogging [C] ([ThinGap](https://www.thingap.com/ls-series/)) | Smooth, linear, high peaks. Thick magnetic gap needs more magnet; helps gimbals and force feedback |
| PCB stator | 19 mm, 25 g with gear: 23.4 mN·m continuous stall, 158 stall, 148 °C at 8 W, 45% copper fill, 60% best efficiency [M] ([CMU](https://arxiv.org/html/2509.23561v2)). 70 × 11.5 mm: 0.32 N·m at 20 A/mm², 75.5% efficient [S] ([Actuators 2026](https://www.mdpi.com/2076-0825/15/7/376)) | Made like a circuit board, thin and repeatable; little copper |
| Vernier (magnetically geared) | 2.5× a plain motor's torque per kg at 50 mm, 5× at 300 mm, at equal current density [S; one 66 mm prototype confirmed the torque model, M] ([Homiller et al.](https://par.nsf.gov/servlets/purl/10608857)) | Promising for direct drive; the authors warn the gain shrinks at small size |
| Transverse flux | A 1996 thesis found a radial machine with teeth built into the winding could match a transverse-flux machine's losses and magnet mass at 6.4 kW [S] ([Alatalo, Chalmers](https://publications.lib.chalmers.se/records/fulltext/1106/1106.pdf)) | No robot-sized measured motor found |
| Halbach magnets | Honda rotor above; a slotless Halbach outrunner for aircraft reached 13 kW/kg ([review](https://par.nsf.gov/servlets/purl/10537231)) | Removes back iron and strengthens the gap field, at a cost in magnet mass and assembly |
| Ferrite / synchronous reluctance | Peak kW/kg read off a chart (approximate): dysprosium-free spoke 3.0, ferrite spoke 2.1, ferrite interior 1.8, synchronous reluctance 1.4 ([review, fig. 12](https://par.nsf.gov/servlets/purl/10537231)) | No rare earth; heavier; ferrite risks demagnetisation |
| Switched reluctance | About a third of the raw-material cost of a magnet motor at 250 kW in 2021 (chart: about 70 against 210, unit not labelled); lower efficiency; stator deformation and noise ([same review, fig. 11](https://par.nsf.gov/servlets/purl/10537231)) | Must pay heat to make its own field, which is worst exactly at standstill |

- Two results run against the enthusiasm for axial and slotless motors. Alatalo built and tested three machines: a slotless one with NdFeB performed about the same as a slotted one [M], and in theory an inner-rotor radial machine out-torques an axial one [S]. — [Alatalo 1996](https://publications.lib.chalmers.se/records/fulltext/1106/1106.pdf)
- Actuator-level comparison: an axial-flux PCB ankle actuator with a 26:1 cycloid reached 75 N·m/kg at 33 mm thick, while the best radial design in the same table reached 120. — [humanoid.guide quoting Cooper et al. 2026](https://humanoid.guide/axial-flux-motors-humanoid-joints/) (secondary; the paper was not opened)
- Vehicle teardowns by Oak Ridge National Laboratory [compiled from tests and published ratings; the authors warn it is not like for like]: peak motor kW/kg 1.1 (2004 Prius), 1.6 (2010 Prius), 1.4 (2012 Leaf), 2.9 (2014 Accord), 3.0 (2016 BMW i3), 1.7 (2017 Prius). — [ORNL/DOE 2017 slides](https://www.energy.gov/sites/prod/files/2017/06/f34/edt087_burress_2017_o.pdf)

### Inferences
- **At equal mass the tested axial motor equals a catalogue radial motor**: Quan et al. 0.60 kg, 2.72/7.6 N·m; TQ 85x23 0.62 kg, 2.57/8.31 N·m. The honest claim for axial flux is thinness, not torque per kilogram.
- **Slotless costs about 2× the heat at joint size** [X]: 75 mm × 30 mm slotless Km = 0.182 at 0.39 kg; TQ 69 mm × 30.5 mm slotted Km = 0.266 at 0.33 kg. (0.266/0.182)² = 2.1. The gap narrows in large thin rings (152-29: 0.33 Km²/kg).
- **PCB stators cost about 5×** at 70 mm [X]: 0.32 N·m for 15.8 W of dc loss gives Km = 0.08, against 0.184 for the ILM70x10. Useful for toy-sized or very thin joints, not for holding loads.
- **Reluctance machines suit wheels, not joints.** A joint spends its life near zero speed at high torque, where magnetising by copper is pure loss. Ferrite or heavy-rare-earth-free NdFeB behind more gearing is the more plausible route off dysprosium. [E]

### Gaps
- No independent test compares axial, radial, slotless and reluctance motors of joint size on one rig with equal cooling. That is the missing experiment.
- No measured Km or N·m/kg for switched-reluctance, synchronous-reluctance, transverse-flux or ferrite motors under 2 kg was found.

## 5. How well can torque be known from current alone?

### Takeaway
At the motor, torque follows current to within about 1% after calibration and while cool and unsaturated. Uncalibrated maker constants are 15–20% off, a hot magnet takes off about 10%, saturation about 20% at rated peak, and the gearbox usually adds the largest error of all.

### Cited Findings
- U8 torque against q-axis current is a straight line (R² 0.999, ±5 A), with a confidence interval under 1% on the slope. The torque and back-EMF constants, which should be equal, differed by 3%. [M] — [Lee et al.](https://par.nsf.gov/servlets/purl/10297861)
- Locked-rotor test of a 76 mm motor with a 10:1 planetary: R² 0.9973 over 2,741 samples; slope 14% below nominal. The authors leave thermal drift and fast motion outside their claim. [M] — [AthenaZero 2026](https://arxiv.org/pdf/2609.19194)
- RI50: torque and back-EMF constants measured on the same motor differed by about 11% (0.105 against 0.094). [M] — [Urs et al.](https://arxiv.org/pdf/2202.12365)
- 10:1 cycloidal actuator (90 N·m peak): output ripple ±1.5 N·m. The best learned estimator had 0.97 N·m rms error; simpler networks 1.71 and 2.46. [M] — [Cycloidal quasi-direct drive, 2024](https://arxiv.org/pdf/2410.16591)
- A 9:1 belt-driven leg using only motor current tracks stiffness almost linearly, but with hysteresis from friction, and its cheap hobby motors ripple at very low speed. [M] — [Open Dynamic Robot Initiative](https://arxiv.org/pdf/1910.00093)
- Cogging: Omni+ states 1% of continuous torque [C] — [Novanta](https://novanta.com/robotics-automation/wp-content/uploads/sites/3/2026/03/Omni__Motors_Data_Sheet_English.pdf). MF0060 0.019 N·m on 0.33 [C] — [Allied](https://www.alliedmotion.com/wp-content/uploads/datasheets/Megaflux_Frameless_Torque_Motors_MF0060_R7d.pdf). CubeMars: 3.2 mN·m on 0.57 N·m ([RI60](https://www.cubemars.com/product/ri60-kv120-frameless-inrunner-torque-motor.html)), 49.6 on 1.45 ([RI80](https://www.cubemars.com/product/ri80-v2-0-kv75-frameless-inrunner-torque-motor.html)), 87 on 3.0 ([GL100](https://www.cubemars.com/product/gl100-kv10-gimbal-motor.html)) [C].
- High-ratio strain-wave gears have friction that defeats current-based sensing, so a joint-side torque sensor is needed there. — [Frontiers in Robotics and AI 2024](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full) (seen in a search excerpt only)

### Inferences
- **Cogging as a share of rated torque** [X]: RI60 0.6%, Omni+ 1%, GL100 2.9%, RI80 3.4%, MF0060008 5.8%, GL35 6.6%, slotless zero. Low cogging comes from the slot and pole choice, not from price. It repeats with rotor angle, so a calibration table can remove much of it.
- **Error budget for a 6–10:1 joint** [E]: calibrated Kt ±1–3%; magnet temperature 0 to −10% unless modelled (0.12% per °C); saturation 0 to −20% near peak unless mapped; cogging 1–5% of *rated motor* torque, so large relative to light loads; gear friction and ripple 1–3% of peak. A realistic claim without a torque sensor is ±5% of reading at moderate load, plus a fixed floor of 1–3% of rated torque.
- A cheap motor needs three calibrations a maker rarely supplies: Kt at two currents, a cogging map, and winding temperature sensing.

### Gaps
- No study was found that reports torque error from current across the full temperature range and up to saturation on one actuator.
- The 2012 MIT force-control paper reports mean errors of 0.041 and 0.049 of full scale; this was seen only in an excerpt — [MIT Biomimetics Lab](https://biomimetics.mit.edu/publications/56708036-8946-4bf4-af21-a6e66a04942f).

## 6. What does it cost to hold a load without gears, compared with muscle?

### Takeaway
Holding 40 N·m directly takes about 2 kW in a 1 kg motor and about 400 W in a 4.6 kg one, far beyond what they can shed. Heat falls as the square of the gear ratio, so 10:1 brings it to 21 W and 4 W. Muscle also burns energy to hold still, roughly in proportion to force, and by a rough estimate a 1 kg motor behind about 15:1 or more should hold more cheaply.

### Cited Findings
- Stimulated human shin muscle holding a maximal contraction uses 2.45 ± 0.09 mM of ATP per second when fresh; a hand muscle over a 5 s contraction uses about 5.5 (the authors' unpublished figure). [M] — [PMC2754369](https://pmc.ncbi.nlm.nih.gov/articles/PMC2754369)
- Another study of the same shin muscle: 126–166 N·s of force per mM of ATP, with a maximal force of 323–335 N. [M] — [PMC2000678](https://pmc.ncbi.nlm.nih.gov/articles/PMC2000678). That implies 1.9–2.6 mM/s at full force, in agreement. [X]
- For whole-leg static pushing, metabolic cost rises slightly faster than force; the best-fit exponent is 1.4. [M, model fit] — [arXiv 2501.00723](https://arxiv.org/pdf/2501.00723)

### Inferences
- **Holding power, P = (T/(N·Km))²** [X], cold copper, ideal gears, driver losses ignored. Hot copper adds up to 40%.

| Load | Motor (mass, Km) | Direct | 6:1 | 10:1 | 30:1 |
|---|---|---|---|---|---|
| 10 N·m | ILM85x26 (0.67 kg, 0.52) | 370 W | 10 W | 3.7 W | 0.4 W |
| 40 N·m | ILM85x26 | 5.9 kW | 164 W | 59 W | 6.6 W |
| 40 N·m | ILM115x25 (1.07 kg, 0.87) | 2.1 kW | 59 W | 21 W | 2.3 W |
| 40 N·m | MF0210025 (4.6 kg, 1.98) | 408 W | 11 W | 4.1 W | 0.5 W |
| 100 N·m | ILM115x25 | 13 kW | 367 W | 132 W | 15 W |
| 100 N·m | MF0210025 | 2.6 kW | 71 W | 26 W | 2.8 W |

  Direct drive also breaks the saturation limit: 40 N·m is more than 3× the ILM115's 12.7 N·m peak, so no amount of cooling would help.
- **What catalogue actuators really burn at rated torque** [X, my Km, ideal gears]: [AK10-9 V3](https://www.cubemars.com/product/ak10-9-v3-0-kv60-robotic-actuator.html), 18 N·m: 39 W, and 339 W at its 53 N·m peak. [AK80-64](https://www.cubemars.com/product/ak80-64-kv80-robotic-actuator.html), 48 N·m: 9 W. [AKH70-48](https://www.cubemars.com/product/akh70-48-v-1-0-kv41-hollow-shaft-planetary-actuator.html), 74 N·m: 25 W. Mini Cheetah's actuator, using Km 1.38 at the output and 6.9 N·m from [Urs et al.](https://arxiv.org/pdf/2202.12395): 25 W, and 152 W at 17 N·m.
- **Muscle, estimated** [E]. Assumptions, not sourced here: 0.67 L of cell water per kg, 50–75 kJ of total heat per mole of ATP, 25 N/cm² of force, 7 cm fibres, 4 cm lever arm. Then full effort costs about 65–130 W per kg of muscle and produces about 135 N·m per kg, or 0.5–1 W per N·m. For 40 N·m that is 20–40 W.
- **Where the motor overtakes muscle** [E]: 1 kg of muscle holding 135 N·m at about 100 W. An ILM115 matches it when (135/(0.87·N))² = 100, so N ≈ 15.5 (14–19 over the 65–130 W range). Because motor heat goes as torque² and muscle cost nearly as torque, the motor wins by far more at light loads: at 10% load it burns 1% of its full-load heat.
- **What gearing must do, as a rule** [X]: N ≥ T_hold/(Km·√(P/1.4)), with P the heat the joint can shed. With 20 W and Km ≈ 0.7 per kg of motor, N ≈ 0.38·T_hold per kg of motor. A 1 kg motor holding 100 N·m all day needs about 38:1; 100 N·m for a few seconds needs only 8:1 to stay under saturation (12.7 N·m peak). Continuous holding, not peak torque, is what forces high ratios; springs, brakes, straight-leg postures and counterweights attack the same term without gears.

### Gaps
- Energy per ATP, cell-water fraction, specific tension and shin-muscle geometry were assumed because the sources could not be opened; the muscle figures could be wrong by a factor of two.
- No paper was found that measures a motor and a human muscle holding the same joint torque side by side.
- MIT Cheetah reports are cited in search excerpts as attributing about three quarters of running energy to motor heat; the full paper could not be opened, so this is not confirmed — [MIT DSpace record](https://dspace.mit.edu/handle/1721.1/108096).
- Coverage limit: the web-search allowance ran out part-way, and MIT DSpace, Kollmorgen, maxon, CORE and LUT refused automated downloads. Primary text for Katz (2018), Seok et al. (2015), Kenneally et al. (2016) and Hanselman is therefore missing and worth a manual look.
