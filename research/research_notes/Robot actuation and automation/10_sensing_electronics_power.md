# Sensing, power electronics, communication, computing and batteries around a robot joint

Checked on 31 December 2026. Prices are list prices seen that day unless a date is given.

Every number carries a tag:

- **[M]** measured by someone other than the maker of the product, or measured in a paper on the authors' own hardware (said where it matters)
- **[V]** maker's claim: datasheet, product page, press release
- **[P]** listed price
- **[C]** computed here, formula shown
- **[E]** estimate, assumptions shown
- **[S]** seen only as a search-result extract, because the page itself refused to open. Weaker evidence.

Limits of this research: the shared web-search allowance ran out partway through. After that, only pages whose address was already known could be opened. That hit cables and connectors, tactile prices, tactical inertial sensors, laser trackers and robot failure statistics hardest. Several sites (ST, Mouser, Digi-Key, Molex, JST, XELA, Leica, OptiTrack, OSHA and others) refused automated reading. The gaps are listed under each question.

## Which part limits accuracy, bandwidth and cost?

### Takeaway
Accuracy is limited by encoder non-linearity and gear play, not by encoder resolution. Bandwidth is limited by the gearbox and structure first, then by the host link; the current loop is not the limit. Cost is now limited by computing and by six-axis force sensors: a good joint encoder chip costs a few dollars, while a Jetson AGX Thor kit costs $5,499.

### Cited Findings
- On the MIT Cheetah leg, the motor current settled with an effective bandwidth of 400 Hz, but force at the foot reached only 103.7 Hz. The authors blame leg flexibility, not the electronics. [M] — [Wensing et al. 2017](https://doi.org/10.1109/TRO.2016.2640183)
- A 10:1 cycloidal actuator reached a torque bandwidth of 34.3 Hz at 5 Nm, with 7.0 ± 1.3 arcmin of backlash and about ±1.5 Nm of torque ripple. [M] — [arXiv 2410.16591](https://arxiv.org/pdf/2410.16591)
- moteus limits current-loop bandwidth to 1/30 of its control rate, which is 1 kHz at the default 30 kHz and 500 Hz at 15 kHz. [V] — [mjbots](https://blog.mjbots.com/2024/01/16/default-bandwidths-for-moteus/)
- The non-linearity limit of a common magnetic encoder chip, ±0.8° at best placement, moves a 0.6 m hand by 8.4 mm. That is about seven times the effect of the 7 arcmin of backlash above. [V] for ±0.8°, [C] for the distance — [AS5047P datasheet](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf)
- The Berkeley Humanoid Lite, a 22-actuator printed humanoid, lists $4,312 of US parts. Actuators are $3,512 of that (81%), the mini PC $129, the IMU $13 and the battery $70. [M, authors' bill of materials] — [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)

### Inferences
Electronics budgets from the list prices cited in the sections below. [C]

| Robot | Drives | Output encoders | Bus adapter | Computer | Six-axis sensors | Total | Largest item |
|---|---|---|---|---|---|---|---|
| 6-joint arm, good | 6 × moteus-c1 $69 = $414 | 6 × MA600 board $24 = $144 | mjcanfd-usb $39 | Orin Nano Super kit $399 | none | **$996** | Drives, 42% |
| 6-joint arm, cheapest | 6 × STS3215 $13.89 = $83, motor and gears included | in the servo | board $10.60 | any laptop | none | **$94** | Servos |
| 12-joint legged | 12 × moteus-r5 $89 = $1,068 | 12 × $24 = $288 | pi3hat $149 | Orin NX 16 GB module $999 (1,000-off price) | none | **$2,504** | Drives, 43% |
| 30-joint humanoid | 30 × $89 = $2,670 | 30 × $24 = $720 | 2 × pi3hat = $298 | AGX Thor kit $5,499 | 4 × about $710 = $2,840 | **$12,027** | Computer, 46% |

- For a small arm, the best money is spent on calibrating a cheap encoder. For a large robot, it is spent on avoiding an onboard high-end computer: run the big model off the robot, or on an Orin-class module.
- Rule for loop delay: a loop crossing over at frequency f loses 45° of phase when total delay is 1/(8f). So 100 Hz needs under 1.25 ms in total, and 30 Hz needs under 4.2 ms. [C]

### Gaps
- No single source measures all these limits on one joint. The ranking is put together from separate experiments.

## Position sensing: real accuracy, latency, price and absolute position

### Takeaway
At 0.6 m, one arcminute is 0.175 mm. Cheap magnetic encoders are 0.5–1° parts out of the box (5–10 mm at the hand) and 0.06–0.1° parts after a proper calibration (0.6–1 mm). Temperature drift can then double that error. Below 0.5 mm per joint, a ring encoder such as the AksIM-2 at about €220 is the known answer.

### Cited Findings

**Conversion.** Hand error = L × θ (θ in radians). [C]

| Joint error | At 0.3 m | At 0.6 m |
|---|---|---|
| 1 arcmin | 0.087 mm | 0.175 mm |
| 5.7 arcmin | 0.5 mm | 1.0 mm |
| 7 arcmin (measured cycloidal backlash above) | 0.61 mm | 1.22 mm |
| 0.1° | 0.52 mm | 1.05 mm |
| 1° | 5.2 mm | 10.5 mm |

**Encoders.** Non-linearity (INL) is the largest gap between the reported and true angle over a turn.

| Sensor | Resolution | INL, factory | INL after calibration | Noise, rms | Latency | Price | Hand error at 0.6 m [C] |
|---|---|---|---|---|---|---|---|
| [AS5600](https://files.seeedstudio.com/wiki/Grove-12-bit-Magnetic-Rotary-Position-Sensor-AS5600/res/Magnetic%20Rotary%20Position%20Sensor%20AS5600%20Datasheet.pdf) [V] | 12 bit | ±1° max | not given | 0.015° slow, 0.043° fast | settles in 2.2 ms slow, 0.286 ms fast | [$1.76 each, $1.31 at 1,000, out of stock](https://www.lcsc.com/product-detail/C499458.html) [P] | 10.5 mm |
| [AS5047P](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf) [V] | 14 bit | ±0.8° at 25 °C, ±1° over temperature, ±1.2° over temperature with the magnet 0.5 mm off centre | not given | 0.068° | 90–110 µs by SPI; 1.5–1.9 µs at constant speed with its predictor | not found | 8.4 mm |
| [MA732](https://docs.rs-online.com/8828/A700000013716090.pdf) [V] | 9–14 bit | 0.7° at 25 °C, 1.1° over temperature | not given | – | – | not found | 7.3 mm |
| [MA600A](https://atta.szlcsc.com/upload/public/pdf/source/20251022/B7819E69CADE83B0FE173F8706C045DD.pdf) [V, preliminary] | 12–15 bit noise-free | 0.2° typ, 0.6° max | 0.06° typ, 0.1° max (32-point table on the chip) | 0.002–0.015° | 32 µs unfiltered; about 0 at constant speed | [$3.57 at 1,000 for the MA600](https://www.monolithicpower.com/en/products/ma600.html) [P, S]; [breakout board $24](https://mjbots.com/products/ma600-breakout) [P] | 2.1 mm raw, 0.6–1.0 mm calibrated |
| [MT6835](https://uploadcdn.oneyac.com/attachments/files/brand_pdf/magntek/79/27/MagnTek-MT6835.pdf) [V] | 21 bit output | ±0.5° typ, ±1° max | ±0.07° typ after its self-calibration | 0.0015° at one filter setting | 10 µs | not found | 5.2 mm raw, 0.7 mm calibrated |
| [MT6701](https://www.lcsc.com/product-detail/C2913974.html) | – | datasheet did not open | – | – | – | $1.91 each, $1.26 at 1,000, out of stock [P] | – |
| [AMT21, capacitive](https://www.sameskydevices.com/product/resource/amt21.pdf) [V] | 12 or 14 bit | 0.2° | – | – | position refreshes every 25 µs (12 bit) or 100 µs (14 bit); answers in 3 µs at 2 Mbit/s | not found | 2.1 mm |
| [RLS AksIM-2 magnetic ring](https://www.rls.si/media/wysiwyg/RLS/datasheet/MBD01_02.pdf) [V] | up to 20 bit | ±0.05° before mounting error | ±0.025° typ after self-calibration; ±0.005° on request | – | – | [€221.27 at a reseller](https://www.mabrobotics.pl/product-page/rls-aksim-2) [P] | 0.52 mm raw, 0.26 mm calibrated |

- **Resolution is not accuracy.** The MT6835 outputs 21 bits (0.6 arcsec), yet its factory INL limit is ±1°. That is about 6,000 times larger. [C] from the [MT6835 datasheet](https://uploadcdn.oneyac.com/attachments/files/brand_pdf/magntek/79/27/MagnTek-MT6835.pdf)
- **Measured on real hardware (off-axis MA600, against an AksIM-2):**

  | Correction used | Standard deviation | Largest error |
  |---|---|---|
  | Bias trim only | 0.704% of a turn (2.5°) | 2.496% (9.0°) |
  | Six rounds with no reference encoder | 0.124% (0.45°) | 0.292% (1.05°) |
  | Table made from the reference encoder | 0.013% (0.05°) | 0.073% (0.26°) |

  [M, by a drive maker with no stake in the sensor] — [mjbots](https://blog.mjbots.com/2025/02/06/nonlinear-encoder-compensation-with-no-reference/). A reference encoder is worth roughly a factor of ten.
- Untrimmed, the same off-axis MA600 was wrong by about ±10% of a turn. Placement beside the shaft costs a great deal of accuracy. [M] — [mjbots](https://blog.mjbots.com/2025/01/30/characterizing-the-ma600-off-axis-performance-and-tuning-bct/)
- **Noise sets stiffness.** On one motor the MA600 allowed a position gain of 70 before instability, against 10 for the MA732. On a second, off-axis, 550 against 160. The author also found about ten times less noise than the AS5047P between 1 and 400 Hz. [M] — [mjbots](https://blog.mjbots.com/2025/01/02/ma600-encoder-support-in-moteus/)
- The MA600A's correction table holds 32 points, one every 11.25°, and cannot fix more than ±11.25°. [V] — [MPS AN245](https://media.monolithicpower.com/mps_cms_document/a/n/an245_r1.0.pdf)
- MA600A temperature drift is 0.0015°/°C typical and 0.0045°/°C maximum up to 85 °C. [V] — [MA600A datasheet](https://atta.szlcsc.com/upload/public/pdf/source/20251022/B7819E69CADE83B0FE173F8706C045DD.pdf)
- The RLS datasheet says ring centring decides overall accuracy: about ±0.06° for a 49 mm ring centred with a gauge. [V] — [AksIM-2](https://www.rls.si/media/wysiwyg/RLS/datasheet/MBD01_02.pdf)
- moteus ranks the encoders it supports. AksIM-2 and iC-PZ come top, then MA600, AMT21/22 and RLS Orbis, then AS5047P and MA732, then AS5048B, then AS5600 last. [V, a drive maker's opinion] — [moteus docs](https://mjbots.github.io/moteus/reference/encoders/)
- Inductive: the Renesas IPS2200 is a chip that reads coils printed on a circuit board, ignores stray magnetic fields and works up to 250,000 electrical rpm. The page gives no accuracy. [V] — [Renesas](https://www.renesas.com/en/products/ips2200)

**Absolute position after power-off**
- mjbots recommends using the motor encoder for precision and the output encoder only to tell which motor turn the joint is in, provided backlash is low. The motor encoder's resolution is then multiplied by the gear ratio. [V] — [moteus dual encoders](https://mjbots.github.io/moteus/guides/dual-encoders/)
- The Unitree G1 uses dual encoders in its joints. [V] — [Unitree](https://www.unitree.com/g1)
- Harmonic Drive sells an actuator with absolute encoders on input and output, giving single-turn absolute output position with no battery. [V, S] — [Automate](https://www.automate.org/motion-control/news/dual-absolute-encoder-actuator/anc)
- Dynamixel XL330 servos put one AS5601 12-bit absolute encoder in the servo and use it for joint position. [V] — [Robotis](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/)

### Inferences
- **Ambiguity rule.** One motor encoder behind a G:1 gearbox leaves G possible joint positions, 360°/G apart. An output encoder resolves them if its total error plus backlash stays under 180°/G: 22.5° at 8:1, 5° at 36:1, 1.8° at 100:1. So a $2 AS5600 is good enough to pick the turn at almost any useful ratio. [C]
- **Precision then comes from the motor side.** A ±0.8° motor encoder behind 36:1 is ±1.3 arcmin at the joint (0.23 mm at 0.6 m). It cannot see gear play, wind-up or gear error. [C]
- **Temperature undoes calibration.** Over a 40 °C rise the MA600A drifts 0.06° typical and 0.18° maximum. That is 0.6–1.9 mm at 0.6 m, as large as the calibrated INL. [C]
- **Six-joint arm.** With lever arms of 600, 600, 500, 300, 150 and 50 mm and equal independent errors, the combined hand error is: [C]

  | Error per joint | Root-sum-square | All errors adding up |
  |---|---|---|
  | 0.025° | 0.45 mm | 0.96 mm |
  | 0.06° | 1.1 mm | 2.3 mm |
  | 0.2° | 3.6 mm | 7.7 mm |
  | 1° | 18 mm | 38 mm |

- **Latency matters for commutation, not for position.** At 3,000 rpm, 100 µs is 1.8° of shaft angle, or 25° electrical on a 14-pole-pair motor. Uncorrected, that wastes about 10% of the torque (1 − cos 25°). [C]
- **Choice by ratio.** Below about 10:1, one calibrated output-side or motor-side encoder plus a homing move is workable. Above that, use two encoders. A backup battery adds a part that fails quietly, and dual encoders make it unnecessary.

### Gaps
- No independent test compares AS5600, AS5047P, MA600, MT6701 and MT6835 on one bench. Almost all INL figures are makers' claims.
- AS5048 and MT6701 accuracy were not confirmed. No price was found for AS5047P, MT6835, MA732 or AMT21.
- No accuracy figures or prices were obtained for optical encoders, resolvers or finished inductive encoders.

## Torque, force and touch sensing

### Takeaway
Current sensing on a low-ratio joint gives errors of roughly 0.1–0.2 Nm at small loads, and 14–34% average force error at a running leg. A strain-gauge sensor on the output is about five times better in the one direct comparison found. Six-axis sensors sell for $2,800–3,900 in the West, against an unconfirmed $710 in China. Touch sensors with published prices start at $30 in parts and $355 ready-made.

### Cited Findings

**Motor current as a torque sensor**
- Low-ratio motor, known weights from 0.1 to 1 kg, 0–2 Nm: strain-gauge sensor 0.0317 Nm rms error, motor current 0.1638 Nm. [M] — [arXiv 2510.10843](https://arxiv.org/pdf/2510.10843)
- MIT Cheetah while bounding, foot force from current alone: average error 14–23% vertical and 24–34% fore-aft against an ATI sensor. No dynamic model was used. [M] — [Wensing et al. 2017](https://doi.org/10.1109/TRO.2016.2640183)
- A 10:1 cycloidal actuator with a trained neural network estimating torque: 0.97 Nm rms error, against 2.46 Nm for a simpler network. Peak torque was 89.9 Nm. [M] — [arXiv 2410.16591](https://arxiv.org/pdf/2410.16591)
- **Makers overstate the torque constant.** On a dynamometer, a motor specified at 0.115 Nm/A measured 0.0989. The authors say 15–20% inflation is routine. [M] — [arXiv 2609.19194](https://arxiv.org/pdf/2609.19194)
- mjbots found its own actuator peaked at 12.5–15 Nm depending on the unit, below its prediction, because the torque constant fell faster at high current than expected. [V, self-critical] — [mjbots](https://blog.mjbots.com/2020/03/25/ground-truth-torque-testing-for-qdd100/)
- For high-ratio strain-wave gears, a Frontiers paper says friction rules current-based estimates out. [opinion of the authors] — [Frontiers 2024](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full)
- Current-sensor electronics are not the weak point: the INA240 amplifier has at most 0.20% gain error and 25 µV offset. [V] — [TI INA240](https://www.ti.com/lit/ds/symlink/ina240.pdf)

**Joint torque sensors**

| Sensor | Principle | Range | Error | Other | Cost |
|---|---|---|---|---|---|
| [Michigan leg sensor](https://arxiv.org/pdf/2510.10843) [M] | Strain gauges on an aluminium disc | 0.02–1.96 Nm tested, 8.5 Nm yield (simulated) | 0.032 Nm rms; 96.4% accuracy | Drift not reported | "Low-cost", no figure |
| [Photo-reflector sensor](https://arxiv.org/pdf/2603.16040) [M, own device] | Light reflected off a bending spoke | tested to about ±25 Nm, designed for 80 Nm | 0.0266 Nm rms; 0.083% FS largest error; 0.111% FS non-linearity, 0.139% FS hysteresis | Crosstalk 0.126–0.148% FS; 3σ resolution 0.0224 Nm at 1 kHz | not given |
| [Strain-wave gear with built-in gauges](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1416360/full) [M] | Strain gauges on the flexible gear | 70 Nm, 143 Nm collision limit | 0.42 Nm static, 0.65 Nm closed loop | Ripple 0.083 Nm; datasheet claims only 3% of 143 Nm | not given |
| [Fu and Cai design](https://eld.bl.uk/catalog/100163098109_0x000001) [M, S] | Strain gauges | – | 0.429 Nm crosstalk under a 54 Nm side load | Avoids a crossed-roller bearing | – |
| Commercial single-axis | Strain gauges | – | – | – | [€1,400–3,000 as quoted in a 2018 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6021961) [S] |

- All of these need temperature compensation. The photo-reflector paper found zero drift dominated gain drift, and fitted a curve from −10 to 50 °C to remove it. [M] — [arXiv 2603.16040](https://arxiv.org/pdf/2603.16040)

**Six-axis force/torque sensors**

| Sensor | Range | Resolution | Price |
|---|---|---|---|
| [ATI Mini45](https://www.ati-ia.com/products/ft/ft_models.aspx?id=Mini45) [V] | sideways 145–580 N, along the axis 290–1,160 N, 5–20 Nm, by calibration | 1/16 to 1/4 N | not published |
| [OnRobot HEX-E](https://www.vention.io/parts/onrobot-force-torque-sensor-1422) | – | – | $3,887 [P]; an earlier listing showed $3,938 |
| [UFACTORY, xArm 850](https://www.generationrobots.com/en/404457-6-axis-force-and-torque-sensor-for-ufactory-xarm-850-arms.html) [V] | – | 0.4 N, 0.01 Nm | €2,829 before tax [P] |
| [UFACTORY](https://top3dshop.com/product/ufactory-6-axis-force-torque-sensor) | – | – | $3,300 [P] |
| [Fourier, optical](https://www.yicaiglobal.com/news/fouriers-new-six-axis-force-sensor-to-cost-half-the-price-of-other-such-robot-parts-insider-says/) | – | – | under CNY 5,000 (about $710), against about CNY 10,000 for rivals. One unnamed insider, December 2025; not a price list |
| [KAIST optical prototype](https://arxiv.org/pdf/2309.04720) [M, own device] | ±1,850 N, ±25 Nm | 0.085–0.51% FS mean error, 3.1% worst crosstalk | under $250 in parts |

- A humanoid with four such sensors at CNY 5,000 each spends about CNY 20,000 on them. [E, by the source] — [humanoid.guide](https://humanoid.guide/six-axis-force-torque-sensors-humanoid-robots/)

**Touch sensors**

| Sensor | What it resolves | Speed | Durability | Price |
|---|---|---|---|---|
| [ReSkin, magnetic](https://arxiv.org/pdf/2111.00071) [M, authors] | contact to 1 mm with 90% accuracy | 400 Hz | over 50,000 contacts, with drift that needs refitting | under $30 in parts |
| [AnySkin, magnetic](https://arxiv.org/pdf/2409.08276) [M, authors] | shear and slip | 100 Hz as used | a new skin costs 13% of success rate, against 43% for ReSkin | not found |
| [Digit 360, camera](https://arxiv.org/abs/2411.02479) [M, authors] | 7 µm features, 1.01 mN normal and 1.27 mN shear | vibration to 10 kHz | not reported | not found |
| [DIGIT, camera](https://www.gelsight.com/product/digit-tactile-sensor/) | – | 60 Hz class ([ReSkin comparison table](https://arxiv.org/pdf/2111.00071)) | – | $355, 4–6 weeks [P] |

### Inferences
- For a low-ratio joint, start with current sensing plus a measured torque constant. Correcting a 15–20% error in the constant is free, and larger than any gain from a better current sensor.
- The rms error of 0.16 Nm at the joint is 0.27 N at a 0.6 m hand. That is fine for contact detection, too coarse for delicate insertion. [C] F = τ/L
- A home-made output torque sensor is realistic at about 0.1–0.5% of range on the bench. Side loads and motor heat are what spoil it on a robot.
- One wrist sensor at about $700–3,900 can cost more than all six drives of a small arm. Fit it only where the task needs it.

### Gaps
- No 2026 price for ATI, Bota or Robotous. Bota sells by quotation.
- No open design with full drift, crosstalk and hysteresis data together with files was found.
- uSkin and capacitive arrays: the maker's site refused access. No price for GelSight Mini, AnySkin, uSkin or Digit 360.
- Long-term drift of strain-gauge joints in use, over months, was not found.

## Inertial sensors

### Takeaway
A $30 inertial sensor is enough for balance at walking speeds. Its weak points are zero offset and temperature, not noise. Industrial units are roughly 4 times quieter and tactical ones about 10 times. Neither fixes heading drift on its own.

### Cited Findings

| Unit | Class | Gyro noise | Gyro bias | Accelerometer | Price |
|---|---|---|---|---|---|
| [Bosch BMI088](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi088-ds001.pdf) [V] | consumer/drone | 0.014 °/s/√Hz | ±1 °/s zero offset, ±0.015 °/s per °C | 190 µg/√Hz on its noisiest axis, 20 mg offset | not found |
| BNO085 | consumer, with fusion | – | – | – | [$29.50](https://www.adafruit.com/product/4754) [P]; $13 in a [2025 robot parts list](https://arxiv.org/pdf/2504.17249) |
| [Xsens MTi-630](https://www.movella.com/products/sensor-modules/xsens-mti-630-ahrs) [V] | industrial | 0.007 °/s/√Hz | 8 °/h in-run | 60 µg/√Hz, 10–15 µg in-run | not shown |
| [VectorNav VN-100](https://www.vectornav.com/products/detail/vn-100) [V] | industrial | 0.0035 °/s/√Hz | 5 °/h in-run | 140 µg/√Hz | not shown |
| [VectorNav VN-110](https://www.vectornav.com/products/detail/vn-110) [V] | tactical | 5 °/h/√Hz = 0.0014 °/s/√Hz [C] | 0.6 °/h in-run | 40 µg/√Hz | not shown |

- The VN-100 claims 0.5° rms pitch and roll at rest, 1.0° in motion and 2.0° magnetic heading. [V] — [VectorNav](https://www.vectornav.com/products/detail/vn-100)

### Inferences
- A 20 mg accelerometer offset reads as 1.1° of false tilt. A simple six-position calibration removes most of it. [C] θ = arctan(0.020)
- A 10 °C change shifts the BMI088 gyro by 0.15 °/s, or 9° of heading per minute if nothing corrects it. [C]
- "In-run bias" and "zero offset" are different quantities, so consumer and industrial datasheets cannot be compared line by line.
- For legs or a mobile base, spend on isolation from vibration and on calibration before spending on a better sensor. For a fixed arm, no inertial sensor is needed.

### Gaps
- No prices for industrial or tactical units. Their makers sell by quotation.
- No independent side-by-side drift test was found.

## Power electronics, bus voltage and open drives

### Takeaway
A 48 V-class bus is the sensible top for a small team: it cuts wiring loss 16-fold against 12 V and stays below the level where high-voltage rules begin. Good open drives cost $69–229 per joint. Check the full-charge voltage, not the nominal one: 13 cells in series already exceed most open drives.

### Cited Findings

**Drives**

| Drive | Input | Current, uncooled / cooled / peak | Peak power | Control and PWM | Price | Licence |
|---|---|---|---|---|---|---|
| [moteus-c1](https://mjbots.com/products/moteus-c1) | 10–51 V | 5 / 14 / 20 A | 250 W at 28 V | 15–30 kHz control family-wide, 5 Mbit/s CAN FD | $69 | [Apache 2.0, with board files](https://github.com/mjbots/moteus) |
| [moteus-r5](https://blog.mjbots.com/2026/11/09/moteus-r5/) (Nov 2026) | 10–34 V | 15 / 42 / 100 A | 600 W at 26 V | as above | [$89](https://mjbots.com/products/moteus-r5) | same |
| [moteus-r4.11](https://mjbots.com/products/moteus-r4-11) | 10–44 V | 12 / 32 / 100 A | 900 W at 30 V | 15–60 kHz PWM | $94 | same |
| [moteus-n1](https://mjbots.com/products/moteus-n1) | 10–54 V | 9 / 26 / 100 A | 1.3 kW in the repository, 2 kW on the shop page, both at 36 V | as above | $149 | same |
| [moteus-x1](https://mjbots.com/products/moteus-x1) | 10–54 V | 25 / 62 / 120 A | 1–1.3 kW at 36 V | as above | $175 | same |
| [ODrive S1](https://shop.odriverobotics.com/products/odrive-s1) | 12–48 V, 50.5 max | 40 A with heat spreader / 80 A peak | 2 kW continuous claimed | 24 kHz PWM, 8 kHz control | $149 | not checked |
| [ODrive Pro](https://shop.odriverobotics.com/products/odrive-pro) | 12–56 V, 58 max | 70 A with fan / 100–120 A peak | 5 kW | 24 kHz PWM, 8 kHz control | $229, $199 at 1,000 | not checked |
| [ODrive Micro](https://shop.odriverobotics.com/products/odrive-micro) | 10–30 V | 3.5 / 7 A | 180 W | 24 kHz PWM, 8 kHz control | $89, sold out | not checked |
| [Tinymovr R5.4](https://tinymovr.com/products/tinymovr-r5) | 12–38 V | 25 A with cooling | – | 1 Mbit/s CAN | €88, sold out | **no longer open** (see below) |
| ST B-G431B-ESC1 | – | – | – | custom firmware or SimpleFOC | [$19](https://arxiv.org/pdf/2504.17249) in a 2025 parts list | board is ST's; [SimpleFOC is MIT](https://github.com/simplefoc/Arduino-FOC) |
| VESC | varies by board | – | – | – | not found | [firmware GPL v3](https://github.com/vedderb/bldc) |

All figures in the table are [V], prices [P].
- The maker's pages disagree in places. The r4.11 upper limit is 44 V in the repository and 42 V in the r5 announcement; the c1 cooled current is 14 or 15 A. ODrive's comparison table gives the S1 2 kW continuous, its home page 1.6 kW [S]. — [moteus](https://github.com/mjbots/moteus), [moteus-r5](https://blog.mjbots.com/2026/11/09/moteus-r5/), [ODrive comparison](https://docs.odriverobotics.com/v/latest/hardware/odrive-comparison.html)
- moteus currents were measured by the maker at 24 V with one method for every board. [V] — [mjbots](https://blog.mjbots.com/2025/09/11/updated-moteus-output-specifications/)
- **Prices rise.** The moteus-r4.11 was [$59 in May 2025](https://blog.mjbots.com/2025/05/01/moteus-x1/) and is $94 now. The x1 went from $169 to $175. [P]
- **Tinymovr closed its source** from version 3.0.0. Older code stays under MIT and GPL v3; releases from 3.1 on are proprietary binaries. Its shop page still says "open source firmware". [V] — [Tinymovr repository](https://github.com/tinymovr/Tinymovr)

**Switches, switching frequency and dead time**
- TI says MOSFET drives lose 20–30% more in total when PWM goes from 10 to 20 kHz, and usually need about 1 µs of dead time against 10–20 ns for GaN. Its GaN board lost nearly the same at 40 and 80 kHz. [V] — [TI SNOAAB3](https://www.ti.com/lit/pdf/snoaab3)
- A TI 48 V GaN board lost 4.95 W at 40 kHz and 5.65 W at 100 kHz while delivering 7 A rms, for 98.5% efficiency at 100 kHz. [V] — [TI SSZTAJ4](https://www.ti.com/lit/pdf/ssztaj4)
- A 320 V GaN stage reached 99.4% at 16 kHz with 120 ns of dead time. [V] — [TI TIDUF28](https://www.ti.com/lit/pdf/tiduf28)
- An EEPower article gives GaN 5–7% better system efficiency in a humanoid joint, with half the area. Vendor-linked. [V, S] — [EEPower](https://eepower.com/technical-articles/3-phase-gan-devices-for-humanoid-robots-wrists-and-fingers/)
- mjbots found that dead-time error centres on zero **current**, not zero voltage. Its earlier correction made things worse whenever the motor turned, and it was removed. The current loop handles the error by itself. [M, own product] — [mjbots](https://blog.mjbots.com/2025/04/03/rethinking-dead-time-compensation-in-moteus/)
- After fixing current sampling, a drive added almost no ripple of its own. Commanded to zero torque it had shown 0.047 Nm peak to peak, against 0.026 Nm from the unpowered motor. [M, own product] — [mjbots](https://blog.mjbots.com/2020/08/26/measuring-torque-ripple/)

**Braking energy**
- On a legged robot, energy pushed back into a full battery likely tripped its protection. The bus voltage then rose until every drive shut down. [M, author's diagnosis] — [mjbots](https://blog.mjbots.com/2019/11/04/flux-braking-with-the-moteus-controller/)
- moteus now caps returned power (`servo.max_regen_power_W`) and burns the rest in the motor windings. The maker suggests allowing 5–10 W back even on a plain power supply. [V] — [mjbots, June 2026](https://blog.mjbots.com/2026/06/11/limiting-the-maximum-regen-power-in-moteus/)
- The ODrive Pro has no brake-resistor output and needs a battery or a separate clamp. [V] — [ODrive](https://shop.odriverobotics.com/products/odrive-pro)

**Voltage and safety**
- The EU Low Voltage Directive starts at 75 V DC. [law] — [European Commission](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/low-voltage-directive-lvd_en)
- International rules put "extra-low voltage" at up to 120 V ripple-free DC, with 60 V used where conditions are harsher. [secondary source] — [Wikipedia](https://en.wikipedia.org/wiki/Extra-low_voltage)

### Inferences
- **Motor copper loss does not depend on bus voltage.** It is P = (τ/Km)², and rewinding a motor for another voltage keeps Km about the same for the same copper. Only wires, connectors and switches gain from more volts. [C]
- **Wiring loss** for 500 W through a 2 m run (4 m of 0.82 mm² copper, 0.084 Ω), P = (500/V)² × R: [C]

  | Bus | Current | Lost in the cable |
  |---|---|---|
  | 12 V | 41.7 A | 145 W (29%) |
  | 24 V | 20.8 A | 36 W (7%) |
  | 48 V | 10.4 A | 9 W (1.8%) |
  | 60 V | 8.3 A | 6 W (1.2%) |
  | 400 V | 1.25 A | 0.1 W |

  Going past 48 V saves 3 W here. It is not worth leaving the safe range for a robot under about 2 kW.
- **Which battery fits which drive** (4.2 V per lithium-ion cell when full; leave room for braking): [C]

  | Cells in series | Full voltage | Fits |
  |---|---|---|
  | 7 | 29.4 V | all moteus, S1, Pro, Micro just (30 V) |
  | 8 | 33.6 V | moteus-r5 with only 0.4 V to spare |
  | 10 | 42.0 V | r4.11 (2 V margin), c1, n1, x1, S1, Pro |
  | 12 | 50.4 V | n1, x1, Pro; c1 has only 0.6 V of margin and S1 0.1 V |
  | 13 | 54.6 V | ODrive Pro only (56 V working, 58 V limit); above the 54 V moteus limit |
  | 14 | 58.8 V | none of these |

  Ten cells in series is the widest safe choice for open drives. The G1 uses 13.
- **Dead-time error** per phase leg is V × t_dead × f_PWM. At 48 V: 1 µs and 20 kHz gives 0.96 V; 14 ns and 100 kHz gives 0.07 V. Across a 0.1 Ω winding, 0.96 V would drive up to 9.6 A, so the current loop must cancel it at every zero crossing. This is felt as roughness at low torque. [C]
- **Braking energy** in the bus capacitor: V = √(V₀² + 2E/C). Stopping 0.05 kg·m² from 10 rad/s returns up to 2.5 J, which would lift 1 mF from 48 to 85 V. Lowering 5 kg by 0.5 m returns up to 24.5 J, or 227 V. Capacitors cannot solve this: holding 2.5 J between 48 and 54 V takes 8.2 mF. A battery, a clamp or winding dissipation is required. [C, no losses counted]
- GaN pays off for motors with very low inductance and in tight wrists and fingers. For hips and shoulders at 20–40 kHz, MOSFET drives remain the cheaper choice.

### Gaps
- No independent GaN-against-MOSFET test on the same joint with torque ripple was found.
- The exact 60 V DC limits in IEC 60204-1 and similar standards could not be opened. Confirm them in the standard before certifying anything.
- B-G431B-ESC1 current rating and VESC and SimpleFOC board prices were not confirmed: those shops refused access.
- No measured current-loop bandwidth for ODrive, VESC or SimpleFOC was found.

## Communication: reachable rates, latency and jitter

### Takeaway
A single 5 Mbit/s CAN FD bus carries about 6 joints near 800 Hz. For 1 kHz, put 3–4 joints on each bus. EtherCAT carries 30 joints at 1 kHz with ample room. Hobby servo buses reach a few hundred hertz on paper, but a USB adapter's default 16 ms timer can cut that to under 60 Hz.

### Cited Findings

**Measured rates**

| Setup | 1 device | 6 devices | 10 devices |
|---|---|---|---|
| Raspberry Pi with pi3hat (SPI), CAN FD 5 Mbit/s | about 2,250 Hz | about 800 Hz | – |
| Same, limited to 1 Mbit/s | about 1,230 Hz | about 300 Hz | – |
| USB adapter mjcanfd-usb, 2025 firmware | 1,600 Hz | 630 Hz | 410 Hz |
| USB adapter mjcanfd-usb, older firmware | 800 Hz | 160 Hz | 90 Hz |
| PEAK USB CAN FD through Linux | 700 Hz | 530 Hz | 340 Hz |

[M, by the maker; first two rows read off a plot] — [mjbots 2024](https://blog.mjbots.com/2024/05/16/optimizing-moteus-command-rate/), [mjbots 2025](https://blog.mjbots.com/2025/09/25/improved-performance-for-mjcanfd-usb-1x/)

- Twelve actuators on several buses plus an inertial sensor: 740 µs for a complete exchange on a Raspberry Pi 3B+, so 1 kHz is reachable if control runs on other cores. [M, maker] — [mjbots](https://blog.mjbots.com/2020/06/26/measuring-the-pi3hat-r4-2-performance/)
- mjbots advises halving any such figure to leave time for the application. [V] — [mjbots](https://blog.mjbots.com/2024/05/16/optimizing-moteus-command-rate/)
- Long links, untwisted pairs or poor termination can force the bus down from 5 to 1 Mbit/s. [V] — [mjbots](https://blog.mjbots.com/2024/05/16/optimizing-moteus-command-rate/)
- EtherCAT on a bimanual robot: about 650 µs measured round trip, host loop at 1 kHz, drives at 4 kHz (position) and 16 kHz (current). [M] — [arXiv 2609.19194](https://arxiv.org/pdf/2609.19194)
- EtherCAT was designed for cycles of 100 µs or less, with clock jitter well under 1 µs between drives. [V] — [EtherCAT Technology Group](https://www.ethercat.org/en/technology.html)
- Duke's humanoid closes its position loop at 2 kHz over EtherCAT. Berkeley's Lite runs 22 joints at 250 Hz over four 1 Mbit/s CAN buses. [M, authors] — [arXiv 2409.19795](https://arxiv.org/pdf/2409.19795), [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)
- **USB adapters hold replies back.** LeRobot sets a 50 ms reply timeout because USB serial adapters use a 16 ms latency timer. [source code] — [LeRobot](https://github.com/huggingface/lerobot/blob/main/src/lerobot/motors/motors_bus.py). Robotis also tells users to lower the USB latency setting. [V] — [Robotis](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/)
- **Computer jitter over an hour:** ordinary Linux had a worst delay of 13,197 µs. With the real-time patch it was 88–110 µs. [M] — [arXiv 1808.10821](https://arxiv.org/pdf/1808.10821)
- A Raspberry Pi 4 showed a worst case of 301 µs normally and 93 µs with the patch, in a shorter test. [M] — [LeMaRiva](https://lemariva.com/blog/2019/09/raspberry-pi-4b-preempt-rt-kernel-419y-performance-test)

### Inferences
Highest rate for one command and one reply per joint. [C]

| Bus | 6 joints | 12 joints | 30 joints |
|---|---|---|---|
| CAN 2.0, 1 Mbit/s, one bus | 680 Hz | 340 Hz | 135 Hz |
| CAN FD 1/5 Mbit/s, one bus | 960 Hz | 480 Hz | 190 Hz |
| CAN FD at 60% load, one bus | 570 Hz | 290 Hz | 115 Hz |
| CAN FD at 60% load, 6 joints per bus | 570 Hz | 570 Hz on 2 buses | 570 Hz on 5 buses |
| CAN FD at 60% load, 3 joints per bus | 1,150 Hz on 2 buses | 1,150 Hz on 4 buses | 1,150 Hz on 10 buses |
| EtherCAT 100 Mbit/s, wire and hops only | 32 µs per cycle | 59 µs | 141 µs |
| Servo bus 1 Mbit/s, wire only | 625 Hz | 330 Hz | 136 Hz |
| Servo bus 1 Mbit/s, +1 ms USB | 385 Hz | 250 Hz | 120 Hz |
| Servo bus 1 Mbit/s, +16 ms USB timer | 57 Hz | 53 Hz | 43 Hz |
| Servo bus 3 Mbit/s, wire only | 1,630 Hz | 850 Hz | 350 Hz |

How each was computed:
- **CAN FD:** 24-byte frame each way. About 30 bits run at 1 Mbit/s, and (1 + 4 + 8 × 24 + 4 + 21 + 7) bits plus worst-case stuffing at 5 Mbit/s. That is 87 µs per frame, 174 µs per joint.
- **CAN 2.0:** 8-byte frames with half of worst-case stuffing, 123 µs each.
- **EtherCAT:** 17 bytes out and 25 bytes back per joint, 56 bytes of overhead per frame, and an assumed 1.2 µs per drive passed.
- **Servo bus:** 10 bits per byte. One group read of (8 + N) bytes, N replies of 14 bytes with 20 µs delay each, and one group write of (8 + 7N) bytes.

Check against reality: 960 Hz computed for six joints on CAN FD, about 800 Hz measured. The formula is an upper bound that real hardware reaches to within about 20%.

- For a 6-joint arm, one CAN FD bus and a $39 USB adapter are enough for 500 Hz. For 12 joints at 1 kHz, use four buses on an SPI or PCIe adapter. For 30 joints at 1 kHz, EtherCAT is simpler than ten CAN buses.
- SPI (32 bits at 10 MHz is 3.2 µs [C]) belongs on the circuit board, next to the encoder. It should not run along a limb.
- When the drive closes position and speed loops locally, the host link can be 100–500 Hz with little loss. A fast link is needed only for torque control computed on the host.

### Gaps
- No independent CAN FD latency histogram on a robot was found. Rates come from the adapter's maker.
- RS-485 was not researched beyond encoder links.
- No measured rate was found for a six-servo Feetech or Dynamixel bus.

## Computing: what runs where, prices and policy speed

### Takeaway
Fast loops belong on a microcontroller in the drive, and a $129 mini PC can run a walking policy. Only large vision-language-action models need a big GPU. Prices jumped in 2026: the Orin Nano Super kit went from $249 to $399, the AGX Thor kit from $3,499 to $5,499, and the RTX 5090 sells for about $6,999.

### Cited Findings

**Rates that real robots use**

| Rate | Job | Where | Evidence |
|---|---|---|---|
| 8–30 kHz | Current loop | Microcontroller in the drive | [moteus 15–30 kHz](https://github.com/mjbots/moteus), [ODrive 8 kHz](https://shop.odriverobotics.com/products/odrive-s1), [ATHENA 16 kHz](https://arxiv.org/pdf/2609.19194), [MIT Cheetah 20 kHz](https://doi.org/10.1109/TRO.2016.2640183) |
| 1–4 kHz | Joint position, speed and impedance | Drive, or real-time PC | [ATHENA 4 kHz in the drive, 1 kHz host](https://arxiv.org/pdf/2609.19194), [Franka 1 kHz interface](https://download.franka.de/documents/Datasheet%20Franka%20Research%203_R02212_1.0_EN.pdf) |
| 25–250 Hz | Balance and walking policy, small imitation policy | CPU or small GPU | [Berkeley Lite: 25 Hz policy, 250 Hz bus, on an Intel N95](https://arxiv.org/pdf/2504.17249), [Duke 50 Hz](https://arxiv.org/pdf/2409.19795), [ACT 50 Hz](https://arxiv.org/pdf/2304.13705), [Figure Helix 200 Hz](https://www.figure.ai/news/helix) |
| 1–25 Hz | Large vision-language-action model | GPU | [Helix 7–9 Hz slow half](https://www.figure.ai/news/helix), [GR00T N1.7 about 28 Hz on Thor](https://github.com/NVIDIA/Isaac-GR00T) |
| 1–2 Hz | Replanning a block of actions | GPU, on or off the robot | [π0 replans every 0.5 s while acting at 50 Hz](https://arxiv.org/pdf/2410.24164) |

**Policy speed**

| Model | Hardware | Time per inference | Kind |
|---|---|---|---|
| ACT, 80 M parameters | RTX 2080 Ti | about 10 ms | [M](https://arxiv.org/pdf/2304.13705) |
| Diffusion policy, 300 M | Orin NX 16 GB | about 100 ms | [M](https://arxiv.org/pdf/2502.00893) |
| π0 | RTX 4090 | 73 ms on the robot, 86 ms over the network | [M, authors, 2024](https://arxiv.org/pdf/2410.24164) |
| π0 | RTX 4090 / AGX Thor / AGX Orin | 102 / 246 / 921 ms | [M, independent, April 2026](https://arxiv.org/pdf/2604.24447) |
| π0 | RTX 4090 / Thor | 31 / 53 ms | [modelled best case, not measured](https://arxiv.org/html/2602.18397) |
| π0.5 | Thor / RTX 5090 | 44 / 17.6 ms | [M, one developer's own hand-tuned engine](https://forums.developer.nvidia.com/t/real-time-inference-on-thor-rtx-pi0-5-gr00t-n1-6-1-7-thor-23-hz-rtx-5090-50-80hz/368788) |
| GR00T N1.7, 2 cameras | Thor | 107 ms plain, 77 ms compiled, 36 ms compiled and quantised | [V](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md) |
| GR00T N1.7, 2 cameras | Orin | 358 ms plain, 149 ms compiled | [V](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md) |
| GR00T N1.7, 2 cameras | H100 | 102 ms plain, 23 ms compiled | [V](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md) |
| OpenVLA, 7 B | AGX Orin at full power | 1.20 Hz | [M](https://arxiv.org/pdf/2509.11480) |

- **The sources disagree by a factor of five** for π0-class models on Thor: 246 ms measured with common software, 44 ms with a hand-tuned engine. Software matters as much as the chip.
- π0 needs over 8 GB of GPU memory to run and over 22.5 GB for light fine-tuning. GR00T N1.7 asks for 16 GB or more. [V] — [openpi](https://github.com/Physical-Intelligence/openpi), [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)
- π0 on a workstation, with network delay included, adds only 13 ms over running it on the robot. [M, authors] — [π0](https://arxiv.org/pdf/2410.24164)

**Prices and power**

| Computer | Price now | Before | Power [V] |
|---|---|---|---|
| Jetson Orin Nano Super kit | [$399](https://cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101) | $249 | [7–25 W](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) |
| Jetson Orin NX 16 GB module (1,000-off) | [$999](https://cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101) | $599 | 10–25 W, 40 W in Super mode |
| Jetson AGX Orin kit | $3,499 | $1,999 | 15–60 W |
| Jetson T4000 module (1,000-off) | $2,999 | $1,999 | [40–70 W](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) |
| Jetson AGX Thor kit | $5,499 | $3,499 | [40–130 W](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) |
| RTX 5060 Ti 16 GB | [$829](https://www.tomshardware.com/news/lowest-gpu-prices) | $429 launch | – |
| RTX 5070 Ti 16 GB | $1,399 | $749 launch | – |
| RTX 5090 32 GB | $6,999 | $1,999 launch | [575 W](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/) |
| Beelink mini PC, Ryzen AI 9 HX 470 | [from $1,369](https://www.bee-link.com/collections/mini-pc) | – | – |
| Beelink mini PC, Ryzen AI Max+ 395 | [from $4,139](https://www.bee-link.com/collections/mini-pc) | – | – |
| Mini PC of the N95 class | [$129 in a 2025 parts list](https://arxiv.org/pdf/2504.17249) | – | – |

Jetson prices are from July 2026, graphics cards from 21 December 2026 (lowest US price found by Tom's Hardware). NVIDIA gave no reason; [coverage](https://www.hackster.io/news/nvidia-hikes-jetson-pricing-by-up-to-101-as-the-company-gets-caught-out-by-its-own-ai-bubble-91701d7c5783) suspects memory prices.

### Inferences
- **Split for a small team.** Drive microcontroller for everything above 1 kHz. A cheap x86 board with a real-time kernel for 100–1,000 Hz. A 16 GB desktop GPU ($829–1,399) off the robot for large models, returning blocks of actions. The card alone costs 15–25% of a Thor kit, plus a host PC. Its speed on these models was not found, so test it before relying on it.
- Off-board inference works only when actions come in blocks and a local controller keeps the robot safe if the network stops.
- An onboard Thor at 130 W would drain a G1-size battery (421 Wh) by 31% per hour before any motor moves. [C]

### Gaps
- No independent GR00T test on an RTX 4090 or 5070-class card was found.
- arXiv 2604.24447 lists energy of 1.3–2.4 kJ for π0 runs. That cannot be per inference (it would imply over 20 kW), and the paper's basis was not clear, so it is not used here.
- arXiv 2509.11480 writes Orin latencies as "ms" in the text, while its plot and its rates show seconds. The rate is quoted above.

## Batteries, energy and runtime

### Takeaway
The survey price of $117/kWh is not available to a small builder: single good cells cost about $490/kWh and small packs about $790/kWh. Real robots average roughly 200–460 W. A quadruped uses about half of its working power just standing. Actuators dominate unless the computer is a Thor.

### Cited Findings

**Prices**
- The 2026 average pack price is $117/kWh, up 5% and only the second rise since 2010. LFP packs average $88/kWh and LFP cells $58/kWh. Battery-electric car packs average $104 and cells $78. China is at $88, Europe $130, North America $145. [survey, 1 December 2026] — [BloombergNEF](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/)
- One Molicel P45B cell retails at $7.99. [P] — [18650 Battery Store](https://www.18650batterystore.com/products/molicel-p45b)
- A 6-cell 4 Ah lithium-polymer pack costs $70. [P, 2025] — [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)

**Cells and packs**

| Item | Energy | Mass | Energy per kg | Power |
|---|---|---|---|---|
| [Molicel P45B cell](https://www.molicel.com/wp-content/uploads/INR21700P45B_1.2_Product-Data-Sheet-of-INR-21700-P45B-80109.pdf) [V] | 16.2 Wh | 70 g max | 242 Wh/kg | 45 A max, 15 mΩ |
| [Spot battery](https://bostondynamics.com/products/spot/) [V] | 564 Wh | 5.2 kg | 108 Wh/kg [C] | – |
| [Unitree G1 battery](https://www.unitree.com/g1) [V] | 13 cells in series, 9 Ah; about 421 Wh [C, at 46.8 V] | – | – | – |
| [Figure 03 battery](https://www.figure.ai/news/f-03-battery-development) [V] | 2.3 kWh | – | up 94% over three generations | 2 kW charging |

- Figure says its pack costs 78% less than the previous one. [V] — [Figure](https://www.figure.ai/news/f-03-battery-development)

**Runtime and average power** (average = energy ÷ runtime, assuming all energy is used [C])

| Robot | Runtime | Average power |
|---|---|---|
| Spot, working | 90 min [V] | 376 W |
| Spot, standby | 180 min [V] | 188 W |
| Unitree G1 | about 2 h [V] | 211 W |
| Figure 03 | about 5 h "at peak performance" [V] | 460 W |
| [Berkeley Humanoid Lite](https://arxiv.org/pdf/2504.17249), 88.8 Wh | about 30 min [M] | 178 W |
| [Franka Research 3](https://download.franka.de/documents/Datasheet%20Franka%20Research%203_R02212_1.0_EN.pdf), 3 kg payload arm with controller | mains | about 80 W [V] |

- Duke's humanoid had a cost of transport (energy ÷ weight ÷ distance) of 1.13 ± 0.1 at 0.3 m/s. A policy that lets the leg swing freely cut it to 0.77 ± 0.1: 31% less from software alone. The paper estimates energy from motor mechanical power in simulation; how it was taken on the robot is not clear. [M] — [arXiv 2409.19795](https://arxiv.org/pdf/2409.19795)

**Transport rules by air**
- Lithium-ion batteries shipped alone (UN 3480) may not exceed 30% charge and are banned as cargo on passenger aircraft. — [IATA guidance, 2027 edition](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf)
- Batteries packed with equipment are also limited to 30%, and so are battery-powered vehicles above 100 Wh. Batteries inside other equipment are advised, not required, to be at 30%. — [IATA](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf)
- The lighter packing rules stop at 100 Wh per battery and 20 Wh per cell. All types must pass the UN 38.3 tests. — [IATA](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf)

### Inferences
- Retail cells cost $7.99 / 16.2 Wh = **$493/kWh**. The small pack costs $70 / 88.8 Wh = **$788/kWh**. That is 4–7 times the survey average, which reflects car-size contracts. [C]
- A pack holds about half the energy per kilogram of its cells (108 against 242 Wh/kg, different makers). Budget 110–150 Wh/kg for a finished robot pack. [E]
- P45B peak power: 45 A × (3.6 V − 45 × 0.015 V) = 132 W per cell, or 1.9 kW/kg. For most robots, energy sizes the pack, not power. [C]
- **Standing is expensive.** Spot's standby power is half its working power. Holding torque, electronics and computing all run without doing work. Gravity balancing, brakes or a sitting posture save energy directly.
- **Share of computing.** An Orin NX (10–40 W) is 5–19% of the G1's average. A Thor (40–130 W) is 9–28% of Figure 03's average. [C]
- LFP gives lower cost and calmer failure for less energy per kilogram. It suits a mobile base. For arms on batteries and for legs, nickel-based cells suit better.
- A robot battery just under 100 Wh ships far more easily. Two 95 Wh packs may be more practical than one of 190 Wh.

### Gaps
- No independent wattmeter test of a commercial humanoid was found, idle or walking. The averages above rest on makers' runtimes.
- BloombergNEF's public release gives no NMC price.
- Tool batteries: makers' pages gave no usable mass or price.
- LFP cell datasheet and fire-behaviour comparisons were not obtained.

## Reliability: cables, connectors, slip rings and failures

### Takeaway
Public failure data for robot joints is thin. The figures that exist say: use cable rated for twisting (5–10 million cycles guaranteed), treat ordinary connectors as assembly parts and not as wear parts, and expect heat to cause failures before wear does.

### Cited Findings
- igus guarantees its CFROBOT cables for 5, 7.5 or 10 million cycles, and the permitted twist falls as cycles rise. Between −15 and +70 °C it allows ±180°, ±120° and ±60° per metre. Outside that (−25 to −15 °C, and 70 to 80 °C) it allows ±150°, ±90° and ±30°. Minimum bend radius is 10 cable diameters. [V] — [igus CFROBOT2](https://www.igus.com/product/CFROBOT2), [CFROBOT9](https://www.igus.com/product/CFROBOT9)
- Standard USB plugs are rated for 1,500 insertions; Micro and Type-C for 10,000. [secondary source] — [Wikipedia](https://en.wikipedia.org/wiki/USB_hardware)
- Small slip rings cost $15–17.50 for six circuits of 2 A, rated to 300 rpm. No life is stated beyond a warning that higher speed shortens it. [V, P] — [Adafruit 22 mm](https://www.adafruit.com/product/736), [12 mm](https://www.adafruit.com/product/775)
- ToddlerBot walked for at most 19 minutes without falling. Rising motor temperature then took it outside the conditions its policy had learned. It survived up to 7 falls before breaking. Repair took 21 minutes of printing and 14 of assembly. [M] — [arXiv 2502.00893](https://arxiv.org/pdf/2502.00893)
- A printed cycloidal actuator ran a 60-hour pendulum test at 0.5 Hz. Efficiency dipped and recovered, and backlash grew slightly. [M] — [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)
- Drive makers' own changes hint at field failures. The new moteus-r5 tolerates ±58 V between CAN grounds, against ±12 V on the r4. [V] — [mjbots](https://blog.mjbots.com/2026/11/09/moteus-r5/). Hot-plugging a supply into drives with large capacitors can also damage them. [V] — [moteus docs](https://mjbots.github.io/moteus/guides/electrical-setup/)
- Two electrical events that stop whole robots are described above: battery protection opening during braking, and CAN errors from poor wiring.

### Inferences
- Ten million cycles at one cycle every 2 seconds is about 5,560 hours. Sixty hours at 0.5 Hz is only 108,000 cycles, or 1% of a cable guarantee. Short lab tests say little about working life. [C]
- Twist, not bending, is the gentler motion for a joint cable. Run it along the joint axis with enough length: ±90° over 0.5 m is ±180° per metre, already the 5-million-cycle limit. [C]
- Joints that turn less than ±180° do not need a slip ring. Leave it out.
- Log motor temperature from the first day. It is the earliest warning available, and it changes torque and policy behaviour.

### Gaps
- No failure-rate statistics by component were found for robot arms or humanoids. The known study of field robots (Carlson and Murphy, 2005) could not be opened.
- Mating life for JST, Molex and XT connectors was not confirmed: the makers' sites refused access.
- No contact-noise or lifetime data for low-cost slip rings was found.

## Calibration: measuring cheaply and correctly

### Takeaway
A lever, a load cell and a $100 torque transducer can measure torque to about 0.3–1%. That is enough to expose the 15–20% error common in makers' torque constants. The electronics are not the limit in these tests. Lever length, side load and temperature are.

### Cited Findings
- **Load cell.** The common TAL220 beam cell (3–200 kg) claims ±0.05% of full scale combined error, the same again as creep in 3 minutes, and ±0.05% per 10 °C on zero and on span. [V] — [TAL220](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/TAL220M4M5Update.pdf)
- **Amplifier.** The HX711 has 50 nV rms of noise at 10 readings per second, ±6 nV/°C of offset drift and ±5 ppm/°C of gain drift. Its top speed is 80 readings per second. [V] — [HX711](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf)
- **Dynamometer.** mjbots built one with two drives, a torque transducer of about $100 from AliExpress, an HX711 board and a stock fixture plate. Its first transducer was oversized and gave errors worse than 0.2 Nm. A Raspberry Pi Pico 2 measured the currents to only about 8 bits, so a lab supply was used instead. [M, author] — [mjbots 2025](https://blog.mjbots.com/2025/06/03/improved-dynamometer/)
- **Torque with a pipe and a scale.** mjbots also measured actuator torque with a 1 m pipe pressing on a digital scale. That was enough to find a 12.5–15 Nm spread between units. [M] — [mjbots 2020](https://blog.mjbots.com/2020/03/25/ground-truth-torque-testing-for-qdd100/)
- **Torque ripple.** Turn the motor at 0.01 Hz with a second motor and record the transducer against angle. This resolved 0.026 Nm of cogging. [M] — [mjbots](https://blog.mjbots.com/2020/08/26/measuring-torque-ripple/)
- **Backlash.** A dial indicator with 0.0127 mm accuracy, six positions and preload from both sides gave 7.0 ± 1.3 arcmin. [M] — [arXiv 2410.16591](https://arxiv.org/pdf/2410.16591)
- **Efficiency.** Berkeley measured output torque with two load cells and input with a power board, and found about 90% gear efficiency over most of the range. [M] — [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)
- **Encoder.** Magnet and shaft positioning must be 5–10 times better than the accuracy wanted from the calibration. [V, S] — [MPS AN245](https://www.monolithicpower.com/en/an245-calibration-of-the-ma600a)
- **Position in space.** Laser trackers reach about 0.025 mm over several metres. [secondary source] — [Wikipedia](https://en.wikipedia.org/wiki/Laser_tracker). AprilTags seen by one camera can flip in orientation, which gives false signals. [M] — [arXiv 2203.10180](https://arxiv.org/pdf/2203.10180)

### Inferences
Expected uncertainty of each cheap method. [C] unless marked.

| Quantity | Method | Main errors | Expected uncertainty |
|---|---|---|---|
| Static torque, 5 Nm | 0.2 m lever on a 5 kg load cell with HX711 | cell 0.10%, lever ±0.5 mm 0.25%, 2° off square 0.06%, reference mass 0.1% | about **0.3%** (0.015 Nm); allow 1% with real side loads |
| Load-cell electronics | HX711 noise against 5 mV full scale | 50 nV / 5 mV | 0.001% of full scale; not the limit |
| Backlash | 0.0127 mm dial at 100 mm radius | reading 0.44 arcmin, plus flex and preload | **0.5–1.5 arcmin** |
| Coulomb friction | Free pendulum, amplitude lost per cycle = 4τ/(mgl) | 1 kg at 0.3 m: 0.05 Nm loses 3.9° per cycle | about **5%** with any encoder [E] |
| Latency | Phone at 240 frames per second, LED on command | 4.17 ms per frame; two edges ±1.7 ms rms | ±1.7 ms once, **±0.4 ms** averaged over 20 |
| Position by camera | 100 mm tag at 1 m, 3,000-pixel focal length, 0.1-pixel corners | sideways 0.03 mm; depth 0.33 mm | **0.1 mm sideways, 0.3–1 mm in depth** after lens calibration [E] |
| Encoder INL | Compare with a ±0.025° ring encoder | reference and centring | about **0.05°**, as mjbots reached |

- A 240 fps phone can follow motion up to about 24 Hz (10 frames per cycle). It cannot measure a 100 Hz torque loop. Use the drive's own log or an oscilloscope for that. [C]
- **Order of work.** First, check the load cell with known masses at both ends of its range. Second, measure the torque constant at five or more currents in both directions; the difference between directions is friction. Third, correct the encoder against a reference. Fourth, measure backlash and stiffness with the motor locked. Fifth, measure latency. Repeat the first two when hot.
- **Choose the transducer range close to the load.** Errors are a share of full scale: a 50 Nm cell with 0.5% error is wrong by 0.25 Nm on a 2 Nm motor.
- One reference ring encoder (about €220) shared by all joints on a test stand is the best single purchase here. It improves every cheap encoder about tenfold.

### Gaps
- No independent accuracy test of an HX711 with a cheap load cell was read. The figures combine datasheets.
- Measured AprilTag position error against a reference was not obtained, so the camera row is an estimate from geometry.
- Motion-capture accuracy and prices, and laser-tracker rental prices, were not found.
