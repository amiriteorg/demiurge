# Industrial automation: PLCs, motion control, fieldbuses, safety, economics, and what a new robotics project should take from it

Status: December 2026. Every number carries one of these tags:

- **[measured]**: a test or count, with the method known at least roughly
- **[maker]**: a manufacturer's, vendor's or trade body's claim
- **[legal/standard]**: text of a law, or a published analysis of a standard
- **[computed]**: worked out in these notes from the cited inputs
- **[estimate]**: an expert opinion, rule of thumb or model
- **[listing]**: an asking price

"(search listing)" after a source means the figure was seen in a search result for that page and the page itself was not opened. Treat those as weaker.

Limits of this research: the shared web-search allowance ran out partway through. After that, only pages already found or already known could be read, so several price and reliability questions stayed open. They are listed under Gaps. The ISO site, Siemens' MTBF list, Pilz, Rockwell and some shops blocked automated reading or needed JavaScript.

## 1. PLCs from first principles, and how they compare with soft PLCs, microcontrollers and real-time Linux

### Takeaway
A PLC is trusted because its worst case is boring: it reads inputs, runs the program, writes outputs, and faults if that takes too long. It is not trusted because it is fast. A current 24 V Siemens unit measured about 7 ms from input to output in its default setup and 0.275 ms with interrupts. A Raspberry Pi 5 with real-time Linux held a 1 ms loop with about 0.21 ms worst-case jitter over 48 hours, so it can match or beat small PLCs on timing. What it lacks is the rugged I/O, the certified safety and the ten-year spare parts.

### Cited Findings

**The scan cycle and determinism**
- The simplest PLC cycle has three steps, repeated forever: read inputs, run the program, write outputs. Remote I/O adds uncertainty to response time, and special timing or counter modules exist because the scan is too slow for encoder pulses. — [Wikipedia, Programmable logic controller](https://en.wikipedia.org/wiki/Programmable_logic_controller)
- **[measured]** Siemens S7-1214C G2, 24 V edge in to 24 V edge out, measured with an oscilloscope — [DigiKey TechForum](https://forum.digikey.com/t/plc-response-time-explained-hardware-interrupts-vs-the-scan-cycle/63968):

| Setup | Response time |
|---|---|
| Default 6.4 ms input filter, normal scan | about 7 ± 2 ms |
| Same, with a heavier array-looping program | 25 to 75 ms, centred near 35 ± 10 ms |
| Filter cut to 0.1 µs, hardware interrupt | 275 ± 50 µs |

- In the same test, adding a 17 ms delay to the main program did not change the interrupt response. An extreme scan extension can trip the watchdog and put the PLC into a fault state. — [DigiKey TechForum](https://forum.digikey.com/t/plc-response-time-explained-hardware-interrupts-vs-the-scan-cycle/63968)
- **[maker]** S7-1200 G2 CPU 1212C: 37 ns per bit instruction, 30 ns per word instruction, 74 ns per floating-point instruction; cyclic interrupt tasks down to 1 ms. — [Siemens datasheet via RS](https://docs.rs-online.com/a227/A700000014287973.pdf)
- **[computed]** 10,000 bit instructions at 37 ns take about 0.37 ms. The default input filter (6.4 ms) is therefore the larger part of a small program's delay, not the processor. — inputs from [Siemens datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf) and [DigiKey](https://forum.digikey.com/t/plc-response-time-explained-hardware-interrupts-vs-the-scan-cycle/63968)
- **[maker]** AutomationDirect Productivity1000 P1-540: 1.3 ms scan for 1K Boolean instructions and 128 I/O. — [AutomationDirect P1-540 specification](https://cdn.automationdirect.com/static/specs/P1-540.pdf)

**Languages**
- IEC 61131-3 now defines Ladder Diagram, Function Block Diagram, Structured Text and Sequential Function Chart. SFC organises a program into sequential and parallel steps, which is a graphical state machine. Instruction List was deprecated in the third edition (2013) and removed in the fourth (2025). — [Wikipedia, IEC 61131-3](https://en.wikipedia.org/wiki/IEC_61131-3)
- IEC 61499 replaces the cyclic model with function blocks triggered by events, for control spread over several devices. A periodic loop can still be made with a cycle-event block. — [Wikipedia, IEC 61499](https://en.wikipedia.org/wiki/IEC_61499)

**Why they are trusted: electrical margin, environment, support life**
- **[maker]** The S7-1200 G2 24 V inputs read anything up to 5 V as "0" and 15 V or more as "1", so there is a 10 V gap between states. Input filters can be set from 0.1 µs to 20 ms. — [Siemens datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf)
- **[maker]** The same unit is rated for −20 to 60 °C mounted horizontally at reduced load (40 °C at full specification), 95% humidity without condensation, 1 g vibration from 8.4 to 150 Hz, and 15 g shock for 11 ms. Its Ethernet port is electrically isolated. It is IP20, so it needs a cabinet. Its relay outputs last about 100,000 operations at rated load. — [Siemens datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf)
- **[maker]** Productivity1000 P1-540: 0 to 60 °C, 5 to 95% humidity, with IEC 60068 vibration and shock tests. — [AutomationDirect](https://cdn.automationdirect.com/static/specs/P1-540.pdf)
- **[maker]** Siemens set 1 November 2026 for announcing the end of the first-generation S7-1200. New parts stay on sale until about 1 October 2027, and spare parts until 2036. Do not design in a first-generation S7-1200 now. — [Siemens G2 migration overview](https://assets.new.siemens.com/siemens/assets/api/uuid:fc51c945-bda9-4356-b707-76960b699de6/SIMATIC-S7-1200-G2-Migration-overview.pdf)

**Real-time Linux, measured**
- **[measured]** Raspberry Pi 5, 250 Hz loop, 10,000 cycles per test, kernel 6.8, heavy synthetic load. The test covered scheduling only, with no real sensor or bus traffic — [Giacomossi et al., arXiv 2604.19275](https://arxiv.org/html/2604.19275):

| Kernel and scheduling, under load | Mean latency | Worst case |
|---|---|---|
| Standard, normal priority | 274 µs | 8,626 µs |
| PREEMPT_RT, normal priority | 197 µs | 9,015 µs |
| Standard, real-time priority 99 (FIFO) | 49 µs | 1,848 µs |
| PREEMPT_RT, real-time priority 99 (FIFO) | 31 µs | 224 µs |

- The lesson of that table: installing the real-time kernel alone changes nothing. The control thread must also run at real-time priority. The authors blame the remaining 200 µs or so on shared memory and cache. — [arXiv 2604.19275](https://arxiv.org/html/2604.19275)
- The same paper quotes about 10 to 20 µs worst-case jitter for an STM32F7 microcontroller running a real-time OS. That figure comes from other literature and was not measured in the paper. — [arXiv 2604.19275](https://arxiv.org/html/2604.19275)
- **[measured]** A student industrial project ran a home-made soft PLC in Rust with EtherCAT on a Raspberry Pi 5 with PREEMPT_RT. With a 1 ms cycle and the other CPU cores fully loaded for 48 hours, maximum jitter was 210 µs. Without load over 12 hours it was 22 µs. The author uses a strict limit of 2% of the cycle, and by that rule the loaded Pi 5 only suits cycles above 10 ms. — [Jiloh, soft PLC project report, 2025](https://andergisomon.github.io/blog/posts/internship_reflections/building_a_soft_plc/report.pdf)
- **[measured]** Xilinx ZCU102 board, Chalmers master's thesis. Worst wake-up latency was up to 7,029 µs without kernel preemption, 105 to 365 µs with it, and 45 to 77 µs with CPU cores set aside for the real-time task. — [Hirschfeldt and Hjalmarsson, Chalmers 2025](https://odr.chalmers.se/bitstreams/ca5355ef-cdba-4463-98f5-28f062ce2d61/download)
- **[measured, conference slides]** OpenPLC against CODESYS as virtual PLCs on the same machine: OpenPLC did about one third of the computation for the same CPU load and had about three times the jitter. The author calls it usable for small-scale industrial control, and problematic below 1 ms cycles. — [SFSCON 2025 slides](https://www.sfscon.it/wp-content/uploads/2025/11/1762239388197OpenPLC.pdf)
- LinuxCNC's own guidance for software-generated step pulses: under 15 to 20 µs jitter is very good, 30 to 50 µs is usable, 100 µs or more is unsuitable. Over 1 ms makes a computer unsuitable for LinuxCNC at all. — [LinuxCNC latency test](https://linuxcnc.org/docs/html/install/latency-test.html)

**ROS 2 and ros2_control**
- **[measured, vendor post]** An EtherCAT drive layer under ros2_control on an NVIDIA Jetson AGX Orin ran at 1 kHz for three five-minute runs with no overruns (about 900,000 cycles, **[computed]**). One default Jetson clock setting pushed bus-clock deviation to 328 µs, against 3.5 µs with it off. The post does not say whether drives were attached. — [Open Robotics Discourse, November 2026](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)
- **[measured, user report]** On a PREEMPT_RT machine whose kernel test stayed under 50 µs, a ros2_control loop set to 1 ms showed periods of about 6.1 ms. The cause was the trajectory controller itself taking 2 to 3 ms. Building a newer version from source brought it to under 500 µs at times. — [ros2_control issue 808](https://github.com/ros-controls/ros2_control/issues/808)

**Entry prices and licences**

| Option | Price found | Licence notes | Source |
|---|---|---|---|
| Siemens S7-1212C G2 (DC/DC/DC) | $469.99; £254.52 before VAT; €291.55 with VAT [listing] | Needs Siemens STEP 7 V20 or later ([datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf)). Licence price not found | [Zoro](https://www.zoro.com/siemens-simatic-s7-1200-g2-compact-cpu-1212c-dcdcdc-power-supply-dc-6es7212-1ag50-0xb0/i/G816300445/), [RS](https://uk.rs-online.com/web/p/plcs-programmable-logic-controllers/0432051), [Bürklin](https://www.buerklin.com/en/p/siemens/plc-controls-logic-modules/6es7212-1ag50-0xb0/81P9713) (search listings) |
| AutomationDirect CLICK PLUS | from $113 [listing] | Free programming software | [AutomationDirect](https://www.automationdirect.com/clickplcs) |
| AutomationDirect Productivity1000 | CPUs $123 to $299; P1-540 $237; I/O modules from $38; 4-axis motion controller from $331 [listing] | Free programming software ([overview](https://cdn.automationdirect.com/static/catalog/images/product-pdf/P1-Productivity1000-Overview.pdf), which also lists a $405 starter kit) | [AutomationDirect](https://www.automationdirect.com/productivity/p1000/hardware) |
| Arduino Opta WiFi | $199 list, $169.15 on offer [listing] | IEC 61131-3 programming needs a paid lifetime key per device ([Arduino](https://www.arduino.cc/pro/software-plc-ide)). Key price not found | [Arduino store](https://store-usa.arduino.cc/products/opta-wifi) (search listing) |
| Revolution Pi (industrial Raspberry Pi) | Core SE €310, Connect 4 €480, Connect 5 €630, digital I/O module €209, before VAT [listing] | Bring your own software | [Revolution Pi shop](https://revolutionpi.com/shop/en/) |
| CODESYS on a Raspberry Pi | $66 runtime [listing] | Non-commercial use only. Without a licence it stops after two hours. Includes EtherCAT and CANopen | [CODESYS store](https://us.store.codesys.com/codesys-control-for-raspberry-pi-sl.html) |
| CODESYS SoftMotion Light | $231 [listing] | Single axes only, not synchronised | [CODESYS store](https://us.store.codesys.com/codesys-softmotion-light-sl.html) |
| OpenPLC | Free under GPLv3; up to $35 once per runtime for a commercial licence [listing] | GPL covers the programs shipped with the runtime unless the licence is bought | [Autonomy Logic](https://www.autonomylogic.com/licensing) |
| Beckhoff TwinCAT 3 | Not public | Runtime ships without licences, which are ordered separately. Price depends on the hardware's performance level | [Beckhoff CX9240](https://www.beckhoff.com/CX9240), [CX5120](https://www.beckhoff.com/th-th/products/ipc/embedded-pcs/cx5100-intel-atom-r/cx5120.html) (search listings) |

The Revolution Pi page shows two prices for each item. They differ by exactly 19%, which is German VAT, so the lower one is before tax and not a discount **[computed]**.

### Inferences
- Two independent Raspberry Pi 5 tests landed at almost the same worst case (224 µs and 210 µs) with different software. That makes about 0.2 ms a reasonable planning figure for this board under load. It is about 22% of a 1 ms cycle: acceptable for sending position targets to drives that close their own fast loops, too much for motor current control. The two sources disagree on what is acceptable (5.6% of the cycle in one, 2% in the other), so the limit has to come from your own machine.
- The first paper's tests were short (10,000 cycles at 250 Hz is 40 s, **[computed]**). The 48-hour run covers about 170 million cycles and is the stronger evidence for a worst case.
- The default PLC is slower than a tuned Linux board. Its value is a known worst case, a fault state on overrun, robust 24 V inputs and long supply, not speed.
- In ROS 2 the usual failure is not the kernel. It is a slow or blocking controller running inside the loop. Log the real period of each cycle, not just the kernel latency.
- Suggested split: current and velocity loops on a microcontroller or drive, coordination at 0.5 to 1 kHz on real-time Linux, slow decisions elsewhere.

### Gaps
- No published MTBF figure could be read for any PLC. Siemens keeps a list ([document 16818490](https://support.industry.siemens.com/cs/document/16818490/mean-time-between-failures-(mtbf)-list-for-simatic-products)), but the page needs JavaScript.
- No independent TwinCAT jitter measurement was found, no TwinCAT prices, no WAGO price, no TIA Portal licence price.
- No like-for-like test of PLC, soft PLC, microcontroller and ROS 2 under one method was found. The numbers above come from different set-ups and should not be ranked too finely.

## 2. Motion control: loops, drives, axes and prices

### Takeaway
Industrial motion works by nesting loops: current inside speed inside position, each inner loop 5 to 10 times faster than the one around it. The drive closes the fast ones itself. In 2026 an industrial-style 750 W servo with its drive costs roughly $220 to $250 from a low-cost Chinese brand, about $200 to $800 as an integrated US unit at lower power, and probably well over $1,000 from a premium brand through normal dealers.

### Cited Findings

**Loops and bandwidth**
- **[estimate, rule of thumb]** The current loop should have 5 to 10 times the bandwidth of the velocity loop, and the velocity loop 5 to 10 times that of the position loop. — [Motion Control Tips](https://www.motioncontroltips.com/why-is-the-bandwidth-of-a-servo-control-loop-important)
- **[maker]** Beckhoff AX5000 drives run current, speed and position control with a minimum cycle of 62.5 µs (16 kHz, **[computed]**). — [Beckhoff AX5000](https://www.beckhoff.com/en-en/products/motion/servo-drives/ax5000-digital-compact-servo-drives/)
- **[maker]** AutomationDirect SureServo2 advertises 3.1 kHz bandwidth, a 24-bit absolute encoder (16.8 million counts per turn) and five notch filters. — [AutomationDirect SureServo2](https://www.automationdirect.com/sureservo2)
- **[maker]** Whole-system bandwidth with a real load is far lower: below 15 Hz for standard servo systems, 1 to 2 Hz for large ones, up to 50 Hz for direct drive. — [Advanced Motion Controls](https://www.a-m-c.com/servo-bandwidth/)
- **[measured]** A laboratory study of an industrial servo (250 µs sampling, 1,024-line encoder; an older paper by Kollmorgen and the University of Wisconsin) got position-loop bandwidths of 20 to 26 Hz without position feed-forward and 26 to 44 Hz with 75% of it. Settling after a move fell from 17 to 26 ms down to 9 to 17 ms. The price of the most responsive settings was weaker resistance to outside pushes, and the gains were limited by how flexible the coupling to the load was. — [Ellis and Lorenz, Comparison of Motion Control Loops for Industrial Applications](https://gcp-web.sjsu.edu/people/burford.furman/docs/me190/Comparison%20of%20Motion%20Control%20Loops%20for%20Industrial%20Applications.pdf)

**What a small PLC can coordinate**
- **[maker]** S7-1200 G2: typically 4 and at most 10 position axes at a 4 ms motion cycle using 35% of the CPU; electronic cams; kinematics with up to 4 interpolated axes. Five or more interpolated axes are not supported, so it cannot run a 6-axis arm. — [Siemens technical data](https://assets.new.siemens.com/siemens/assets/api/uuid:b443c8fb-1a8c-42cc-8403-788d1565105c/SIMATIC-S7-1200-G2-Technical-data-and-applications_original.pdf), [datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf)

**Price per axis**

| Product | What it is | Price [listing] | Source |
|---|---|---|---|
| Teknic ClearPath | Motor, drive and encoder in one | from $199 (step and direction), $318 (software control), $399 (EtherCAT) | [Teknic](https://teknic.com/products/clearpath-brushless-dc-servo-motors/) |
| StepperOnline T6 / E6, 750 W | Motor plus separate drive, not EtherCAT | $245.67 / $221.85 | [T6](https://www.omc-stepperonline.com/t6-series-750w-ac-servo-motor-kit-3000rpm-2-39nm-23-bit-encoder-ip67-t6-rs750h2a1-m23), [E6](https://www.omc-stepperonline.com/e6-series-750w-ac-servo-motor-kit-3000rpm-2-39nm-17-bit-encoder-ip65-e6-rs750h2a2-m17s) (search listings) |
| StepperOnline A6, 1.5 kW, EtherCAT | Motor plus drive | £223.91 | [StepperOnline UK](https://www.stepperonline.co.uk/a6-series-1500w-ethercat-ac-servo-motor-kit-3000rpm-4-78nm-17-bit-absolute-encoder-ip67-a6-ec1500h2a1-m17.html) (search listing) |
| AutomationDirect SureServo2 | Complete system, 100 W to 15 kW range | from $810 | [AutomationDirect](https://www.automationdirect.com/sureservo2) |
| Yaskawa Sigma-7, 750 W | Motor only, with brake | $1,699 | [Automation Distribution](https://automationdistribution.com/yaskawa-sgm7j-08a7d2c-s7-motor-750w-200v-with-abs-brake) (search listing) |
| Mesa 7I96S | Step-and-direction and I/O card used with LinuxCNC; motors and drives extra | $149 for the card | [Mesa Electronics](https://store.mesanet.com/index.php?route=product/product&product_id=374) |

- **[estimate]** One cost model puts servos at about $200 per Nm for the controller and $200 per Nm for the motor, and small installed units at $100 to $1,000. The same page's worked example does not match its own rule, so use it only as a rough order of size. — [Thunder Said Energy](https://thundersaidenergy.com/downloads/servo-motors-cost-calculator/)

### Inferences
- The 3.1 kHz (drive) and 15 to 50 Hz (machine) figures are probably both right. The first describes the speed loop with almost no load; the second includes gears, couplings and the arm itself. Stiffness and backlash limit a robot long before the drive does.
- Teknic's EtherCAT version starts $81 above its software-controlled version and $200 above step and direction **[computed]**. The feature sets differ, so this is only a hint at the cost of an industrial bus per axis.
- Feed-forward is the cheapest gain: in the study above it raised bandwidth by up to about 70% (26 to 44 Hz) with the same motor **[computed]**. If the mass is known, the controller can also send the torque it expects to need and leave the feedback loop to fix small errors.
- Steppers without encoders cannot tell that they lost steps. For anything that learns or touches people, use a motor with a position sensor (general engineering knowledge, not sourced here).
- Electronic gearing (one axis following another by a set ratio) and electronic cams are software features of the PLC or drive. A project with its own real-time loop gets them for a few lines of code.

### Gaps
- No verified price for Siemens or Beckhoff servo axes, for a Yaskawa motor plus drive bought from an authorised dealer, for ODrive or moteus (both shops refused automated reading), or for linear axes and gantries.
- Yaskawa prices are scattered: search listings showed the same 750 W motor family from about $470 (sold out) to $1,900 and drives near $217 from resellers on eBay, so the premium-brand price per axis is uncertain and grey-market stock is much cheaper.
- Teknic prices conflict: a search listing of another Teknic page showed $742 and up for the SCSK line. The table uses the product page read directly.

## 3. Fieldbuses

### Takeaway
EtherCAT is the natural choice for coordinated servo axes: many drives, 0.5 to 1 ms typical cycles, clocks aligned to under a microsecond, and open-source masters. CAN FD or CAN is cheaper and fine for a few axes. The rest (PROFINET, IO-Link, OPC UA) matter mainly when joining an existing factory.

### Cited Findings

| Bus | Cycle time | Jitter or sync | Size | Source |
|---|---|---|---|---|
| EtherCAT | Design goal ≤100 µs [maker]; typical motion 0.5 to 1 ms, some 2 ms; 62.5 µs only for current loops closed over the bus [maker] | ≤1 µs goal [maker]; "well below 100 ns" in a maker's long-term test with 300 nodes and 120 m of cable [measured by maker] | 65,535 devices per segment | [EtherCAT Technology Group](https://www.ethercat.org/en/technology.html), [Beckhoff](https://www.beckhoff.com/en-au/company/news/a-reliable-and-flexible-approach-to-precise-highly-dynamic-movements-with-ethercat.html), [Wikipedia](https://en.wikipedia.org/wiki/EtherCAT) |
| PROFINET IRT | Down to 31.25 µs [maker] | Not stated on the page read | 31 devices at 1 ms or slower on an S7-1200 G2 [maker] | [PROFIBUS & PROFINET International](https://www.profibus.com/technologies/profinet), [Siemens datasheet](https://docs.rs-online.com/a227/A700000014287973.pdf) |
| CANopen (classic CAN) | Set by the bit rate: 10 to 1,000 kbit/s [standard] | Not found | Not found | [CAN in Automation](https://www.can-cia.org/can-knowledge/canopen) |

- EtherCAT moves data for 1,000 digital I/O points in about 30 µs, and can update 100 servo axes at up to 10 kHz. — [Wikipedia, EtherCAT](https://en.wikipedia.org/wiki/EtherCAT)
- If an EtherCAT ring breaks, a redundant cable takes over in under 15 µs, so at most one cycle is disturbed **[maker]**. — [EtherCAT Technology Group](https://www.ethercat.org/en/technology.html)
- **[maker]** Over 200 drive makers offer more than 1,000 EtherCAT drives. — [Beckhoff](https://www.beckhoff.com/en-au/company/news/a-reliable-and-flexible-approach-to-precise-highly-dynamic-movements-with-ethercat.html)
- A 1 kHz EtherCAT master now runs on a Jetson under ROS 2, but one clock setting in the host changed synchronisation by a factor of about 90. — [Open Robotics Discourse](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)
- OPC UA on small Siemens PLCs needs a paid runtime licence. It is meant for passing data to other systems, not for control loops. — [Siemens technical data](https://assets.new.siemens.com/siemens/assets/api/uuid:b443c8fb-1a8c-42cc-8403-788d1565105c/SIMATIC-S7-1200-G2-Technical-data-and-applications_original.pdf)

### Inferences
- **[computed]** A classic 1 Mbit/s CAN bus carries roughly 7,400 to 9,000 full 8-byte messages a second (assuming 111 to 135 bits per message, from general knowledge). One command and one reply per axis at 1 kHz uses 2,000 of them, so one bus serves about 3 to 4 axes at 1 kHz. A 12-axis robot needs several CAN buses, or CAN FD, or a slower loop.
- For most robots the choice is between CAN FD for low cost and EtherCAT for many synchronised axes. Below about 100 µs the bus stops being the bottleneck and the computer's jitter takes over.
- A quoted cycle time is a property of the bus. The control cycle you get is set by the slowest link, usually the host software.

### Gaps
- No reliable cost per node was found for any bus. The Teknic price step in section 2 is the only proxy.
- IO-Link timing (a point-to-point link for smart sensors) and CANopen's node limit could not be sourced: the IO-Link page returned an error and the CiA page does not state the limit.

## 4. Safety: rules, levels and the minimum for a small team

### Takeaway
Safety in industry is a separate system with its own hardware and its own proof, not a feature of the motion software. The law that will apply in the EU from 20 January 2027 treats machine learning that performs a safety function as high-risk and requires an outside body to check it. A small team should keep all learning out of the safety chain, put the swinging rig behind a guard, and cut motor power by a hard-wired route.

### Cited Findings

**EU Machinery Regulation 2023/1230**
- **[legal]** It applies from 20 January 2027 and repeals the Machinery Directive on that date. — [EUR-Lex summary](https://eur-lex.europa.eu/EN/legal-content/summary/machinery-safety-requirements.html). The text first printed in the Official Journal says 14 January 2027 — [Regulation as published](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R1230); the later summary and an official 2026 note both use the 20th, so use 20 January. — [Northern Ireland Department for the Economy](https://www.niassembly.gov.uk/globalassets/committee-blocks/windsor-framework-democratic-scrutiny-committee/reg-eu-20261744/d.-reg20261744-dfe-aoi.pdf)
- **[legal]** Regulation (EU) 2026/1744 of 8 July 2026 (the AI omnibus) changed it without moving the start date. AI rules for machinery will come through the Machinery Regulation instead of applying the AI Act twice. The detailed requirements are still to be written. — [Department for the Economy note](https://www.niassembly.gov.uk/globalassets/committee-blocks/windsor-framework-democratic-scrutiny-committee/reg-eu-20261744/d.-reg20261744-dfe-aoi.pdf). High-risk AI built into products gets until 2 August 2028. — [Intertek](https://www.intertek.com/blog/2026/09-10-what-eu-ai-act-omnibus-means-for-machinery-manufacturers/)
- Industry groups asked for the cybersecurity parts to be delayed. No adopted delay was found. — [Joint industry position, January 2026](https://www.cecimo.eu/wp-content/uploads/2026/01/Joint-industry-Position-on-cybersecurity-provisions-in-the-Machinery-Regulation-1.pdf) (search listing)
- **[legal]** Points that matter for a robotics project, all from the [Regulation text](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R1230):
  - Annex I Part A lists safety components, and machines with embedded systems, whose behaviour evolves by machine learning **and** which perform safety functions. Part A products need a notified body ([EUR-Lex summary](https://eur-lex.europa.eu/EN/legal-content/summary/machinery-safety-requirements.html)). Software that cannot learn and only runs fixed functions is outside this.
  - Machinery specially built for research and used temporarily in a laboratory is excluded (Article 2).
  - Someone who builds a machine for their own use counts as its manufacturer and carries the duties (recital 35).
  - A fault in hardware or logic must not lead to a dangerous situation. Learned settings must not be able to change the limits of safety functions. Logs of interventions and safety-software versions must be kept for five years.
  - An emergency stop must work at all times, must latch, and releasing it must not restart the machine. It is a back-up to other protection, never a replacement.
  - Safety-relevant software and data must be identified and protected against accidental or deliberate corruption.

**Robots: ISO 10218-1/-2:2025**
- **[legal/standard]** Robots are now split into two classes. Class I: manipulator mass up to 10 kg, force up to 50 N and speed up to 250 mm/s, shown by a set test method. Everything above that is Class II. — [Hartmann et al., arXiv 2602.17822](https://www.arxiv.org/pdf/2602.17822)
- **[legal/standard]** Safety functions need PL d or SIL 2 for Class II, and PL b or SIL 1 for Class I. — [arXiv 2602.17822](https://www.arxiv.org/pdf/2602.17822)
- The former guidance on people and robots sharing a space (ISO/TS 15066) is now inside the standard. "Collaborative robot" is gone as a term, because what is collaborative is the application, not the machine. Cybersecurity requirements were added. — [arXiv 2602.17822](https://www.arxiv.org/pdf/2602.17822)

**Performance levels and stops**
- ISO 13849-1 grades safety functions from PL a to PL e by the chance of a dangerous failure per hour, spanning about 10⁻⁴ down to 10⁻⁸. The level depends on the architecture (single or double channel), component life, how many faults are detected and protection against common causes. Categories B, 1 and 2 are single channel and tolerate no fault. — [Wikipedia, ISO 13849](https://en.wikipedia.org/wiki/ISO_13849)
- Stop categories: 0 removes power at once; 1 brakes under control, then removes power; 2 stops and holds with power on. ISO 13850, IEC 60204-1 and NFPA 79 allow only 0 and 1 for an emergency stop. The author states ISO 13850 requires at least PL c for the emergency stop. — [Machinery Safety 101](https://machinerysafety101.com/2010/09/27/emergency-stop-categories/)
- Safe torque off (STO) cuts the energy to the motor inside the drive without large external contactors, and is offered with independent certification even on mid-price drives. — [AutomationDirect SureServo2](https://www.automationdirect.com/sureservo2)

**Where people get hurt**
- Studies in Sweden and Japan found that many robot accidents happen outside normal running: while programming, adjusting, testing, cleaning and repairing. US guidance is 250 mm/s or slower while teaching, a three-position hold-to-run switch, and locking out power for maintenance. — [OSHA Technical Manual, robots](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4)
- US law requires guarding of any machine that can injure someone nearby, including against rotating parts. — [OSHA 1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212)
- US press rules set the distance from a sensor to the danger as 63 inches per second (1.6 m/s) times the stopping time. — [OSHA 1910.217](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.217)

**Robots that balance: ISO 25785-1**
- Still a committee draft in the latest record found, with comments closing on 8 July 2026. It covers industrial mobile robots with actively controlled stability; a part 2 on integration is planned. There is no published standard to certify a legged or balancing robot against. — [ISO project page](https://www.iso.org/standard/91469.html) (search listing; the page itself refused automated reading)

### Inferences

**Energy, to put the classes in proportion [computed]**
- Class I ceiling: 10 kg at 0.25 m/s is 0.3 J.
- 2 kg swinging at 5 m/s is 25 J. 5 kg at 5 m/s is 62.5 J. 5 kg dropping 1 m is 49 J.
- A rig that swings a weight therefore carries roughly 80 to 200 times the energy of the "low risk" robot class. It should be fenced, not made "collaborative".
- With a 0.5 s stopping time, a light curtain or gate sensor must sit at least 0.8 m from the reach of the moving part, using the US formula.

**Minimum for the swinging-weight rig (recommendation, not legal advice)**
1. A written risk assessment following the ISO 12100 order: remove the hazard, then guard it, then warn. Two pages is enough at the start.
2. A fixed enclosure that would hold the weight if its fastening broke, plus a second mechanical retention (tether or captive bolt).
3. An interlocked door and an emergency stop button, both wired to a safety relay or to STO on the drive. No software in that path.
4. A known safe state. Cutting torque lets a raised weight fall, so add a brake, a mechanical stop or a rest position. This is physics: STO removes torque, it does not hold a load.
5. Hard end stops and a bench supply or fuse sized to limit energy; speed and torque limits in the drive as well as in the controller.
6. A watchdog: if the host stops sending valid commands within a few cycles, the drive stops by itself.
7. Nobody inside while power is on; discharge or lock out before touching it.

**Minimum for an arm next to people**
1. Start with everybody outside a barrier. Open it only for a specific task with its own risk assessment.
2. While teaching: 250 mm/s or less, a three-position enabling switch in the hand, emergency stop in reach.
3. If contact is intended, stay inside Class I limits (≤10 kg moving mass, ≤50 N, ≤250 mm/s) and verify with a force gauge. Otherwise use a certified arm with PL d safety functions, since a small team cannot realistically certify its own.
4. The learned policy only proposes motion. A fixed, simple layer checks limits, and an independent circuit removes power.

**Legal position**
- Temporary laboratory research is outside the EU regulation, but that ends when the machine is sold, lent, or used for ordinary work. Workplace safety law still applies to anyone employed. Get advice before the first unit leaves the lab.
- Keep learning out of safety functions, as a design rule. It avoids the Annex I Part A route entirely.

### Gaps
- The ISO and IEC texts are paid documents and were not read. Statements about them come from a published comparison, a safety engineer's blog and Wikipedia.
- IEC 62061 and IEC 61508 could not be sourced beyond the SIL pairings above. From memory, PL d corresponds to 10⁻⁷ to 10⁻⁶ dangerous failures per hour; check before use.
- The status of ISO 25785-1 after July 2026 is unknown.
- UK, Swiss and US state rules were not covered.

## 5. How factories avoid the hard parts, and when automation fails

### Takeaway
Factories make the world simple so the machine can be simple: the part always arrives in the same place, facing the same way. That is cheaper than intelligence as long as the product stays the same for years. The three famous failures share one cause: automating unstable or varied work before the process was understood.

### Cited Findings

**Making the task easy**
- Design for assembly changes the product so that parts go in straight down with simple motions. The Sony Walkman and Swatch are standard examples of products designed for automatic assembly. The IBM Proprinter followed the same rules, and the source notes that such rules help manual assembly too. — [Wikipedia, Design for assembly](https://en.wikipedia.org/wiki/Design_for_assembly)
- Amazon's stowing robot shows the modern mix: a gripper with built-in conveyor belts, a separate tool that opens the elastic bands, and buffer shelves do much of the work. Learned models read the scene and rank which attempt is likely to succeed. One person checks items and feeds three robot cells. The learned ranking added about 7% to the stow rate over simple statistics **[measured]**. — [Amazon, "Stow", arXiv 2505.04572](https://arxiv.org/pdf/2505.04572)
- The robot itself is a minority of the bill. In a US car spot-welding system costing $133,000 in 2014, robot hardware and software were one quarter; systems engineering was $46,000 and the remaining $54,000 or so was mostly peripherals **[estimate by BCG; the last figure computed by Reliable Magazine]**. — [BCG 2015](https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robots-redefine-competitiveness), [Reliable Magazine](https://reliamag.com/topics/guides/industrial-robot-roi-payback-integration-costs)
- IFR's own summary of 2026: machine vision for finding parts is mature, while general-purpose "physical AI" and learning from simulation are not yet industrial grade. — [IFR World Robotics 2026 summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf)

**When it failed**

*Tesla Model 3, 2018*
- **[estimate, Bernstein]** Tesla spent about twice what a traditional carmaker spends per unit of capacity, some $4,000 more, or over $550 extra depreciation per car. Automating half of final assembly would save about five hours of labour, but after paying for the engineers to run it the net saving was about $50 per car. — [TechCrunch, March 2018](https://techcrunch.com/2018/03/28/tesla-is-overusing-automation-in-model-3-final-assembly-analysts-say/)
- Musk called the excessive automation his own mistake, and said a complex network of conveyors was removed because it did not work. — [CleanTechnica](https://cleantechnica.com/2018/05/12/highly-automated-tesla-model-3-production-ramp-just-too-highly-automated/), [Futurism](https://futurism.com/musk-automation-bad-idea.md) (search listing)
- The body line stayed about 95% automated **[maker]**. Welding a fixed steel body suits robots; fitting soft and varied parts did not. — [Electrek, June 2018](https://electrek.co/2018/06/08/tesla-model-3-body-line/)

*General Motors, 1980s*
- GM spent $6 billion (1983), $9 billion (1984) and $10 billion (1985) on technology and automation, with a total put at $40 to 45 billion. In 1986 it built 11.7 cars per employee, against 16.1 at Ford and 57.7 at Toyota. Some plants ran at half capacity because of system faults. — [Tuck School of Business case](https://mba.tuck.dartmouth.edu/pages/faculty/syd.finkelstein/case_studies/01.html)
- The Hamtramck plant had 260 robots among about 2,000 programmable devices. The NUMMI joint venture with Toyota matched Toyota's Japanese plants within five years. — [Assembly Magazine](https://www.assemblymag.com/articles/85687-gm-centennial-trendsetting-plants)
- A widely repeated $90 billion figure comes from a blog and covers two decades. — [Lean Blog](https://www.leanblog.org/2016/06/gm-toyota-automation-failure-lean-lessons/) (search listing)

*Adidas Speedfactory, 2016 to 2020*
- Two robot-heavy plants (Ansbach 2016, Atlanta 2017), about 160 jobs. Closure was announced in November 2019, with the technology moving to two suppliers in Asia. The article's view is that the robots were hard to reconfigure for new products. — [TechCrunch, November 2019](https://techcrunch.com/2019/11/11/adidas-backpedals-on-robotic-factories/)
- Adidas's own reason was location: over 90% of its products are already made in Asia, where the suppliers and know-how are. It gave no cost figure. — [Quartz](https://qz.com/1746152/adidas-is-shutting-down-its-speedfactories-in-germany-and-the-us), [Business Next](https://www.bnext.com.tw/article/55494) (search listings)

### Inferences
- A fixture moves the hard problem from run time, where it must be solved millions of times, to design time, where it is solved once. That is why it is cheap at volume and expensive at variety.
- The limit is the number of different things to handle. Fixtures cost money per product; intelligence costs money once and then spreads. Learning pays where variety is high and a failed attempt is cheap, which is why warehouse picking came first.
- Bernstein's figures make the point plainly: about $550 of extra cost to save about $50 **[computed: a net loss near $500 per car]**. The analysis is one firm's estimate.
- GM's cars-per-employee gap also reflects how much each company bought from suppliers, so it is not a clean measure of automation. NUMMI is the better evidence: similar results to Japan with better organisation and little talk of robots.
- For a robotics project this means: build the fixture first, and remove it one piece at a time as the learned skill proves it can cope.

### Gaps
- No sourced price for part feeders, pallets, vacuum systems or structured-light cameras, and no controlled study comparing fixture cost with adaptive robots.
- The story that Hamtramck robots painted each other is repeated widely, but its truth is disputed. Do not use it as fact.

## 6. Economics: what a cell costs, what it returns, and how well picking robots really work

### Takeaway
Plan for a total cost of about three to four times the robot. On one shift, payback is nearer three years than one; two or more shifts make most projects work. The best measured warehouse robot found stows nearly as fast as people but fails about one try in seven, and its economics depend on failures being cheap and one person serving several cells.

### Cited Findings

**Installations**
- **[measured, supplier-reported counts]** 2025: 603,307 robots installed (+11%), 5,079,078 in use (+9%), worth $18.6 billion. Forecast: 655,000 in 2026 and 806,000 in 2029. — [IFR World Robotics 2026 summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf)
- China installed 354,226 (59% of the total, **[computed]**), Europe 73,054 (−14%), the US 38,428 (+12%). Electronics took 142,235, cars 138,429, metal and machinery 108,571. — [IFR summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf)
- **[measured]** Robots per 10,000 factory workers in 2025: South Korea 1,066, Singapore 873, Germany 469, Japan 452, US 323, EU 240, China 193, world 152. — [IFR, 12 November 2026](https://ifr.org/ifr-press-releases/news/robot-density-highest-in-south-korea-singapore-and-germany)
- Disagreement within IFR: a June 2026 release gave South Korea 1,220 and the US 307. The later release gives 1,066 and 323 for 2025, and does not explain South Korea's 13% drop. Do not build a trend from the two. — [IFR, June 2026](https://ifr.org/ifr-press-releases/news/us-robot-industry-returns-to-double-digit-growth)
- About 7,000 full-size humanoids were sold in 2025, often needing remote operation by people. IFR calls most of them prototypes or pilots, and says industrial robots are economically better for production work today. — [IFR service robots, September 2026](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent), [IFR summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf)

**Robot price against cell cost**
- Average price per robot **[computed from order values]**: about $31,000 worldwide in 2025, about $61,000 in North America, about $33,000 for collaborative arms there. — [Reliable Magazine, from IFR and A3 data](https://reliamag.com/topics/guides/industrial-robot-roi-payback-integration-costs)
- **[estimate, expert interviews]** The full system costs 3 to 4 times the robot. IFR has used a factor of 3 for extra equipment and services. — [NIST GCR 16-005, 2016](https://nvlpubs.nist.gov/nistpubs/gcr/2016/NIST.GCR.16-005.pdf)
- **[estimate]** Some trade sources say four to six times. — [Engineering.com](https://www.engineering.com/time-and-money-how-much-do-industrial-robots-cost/) (search listing)

**Payback**
- **[estimate, worked example]** A $195,000 cell replacing one worker per shift at $39.25 an hour, with $12,000 a year in running costs, pays back in 2.8 years on one shift and 1.3 years on two. — [Reliable Magazine](https://reliamag.com/topics/guides/industrial-robot-roi-payback-integration-costs)
- The same article looked for a measured average payback and found none. A popular claim that payback fell from 5.3 to 1.3 years could not be traced to its supposed McKinsey source. — [Reliable Magazine](https://reliamag.com/topics/guides/industrial-robot-roi-payback-integration-costs)
- **[estimate, 2015]** BCG put a spot-welding robot at about $8 an hour against $25 for a human welder. — [BCG 2015](https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robots-redefine-competitiveness)
- **[measured, US survey]** Employers paid $37.21 an hour in wages and benefits for private-industry production workers, and $36.38 for transport and material-moving workers, in June 2026. — [US Bureau of Labor Statistics](https://www.bls.gov/news.release/archives/ecec_09092026.htm)

**How much is automated, and how well it runs**
- **[estimate, 2015]** Under 8% of tasks in US transport-equipment plants were automated, against a potential of 53%. — [BCG 2015](https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robots-redefine-competitiveness)
- **[measured, one vendor's customers]** Overall equipment effectiveness (availability × speed × quality) across 3,500+ machines in 50+ countries: most plants sit near 55 to 60%. The "world-class" 85% goes back to a 1984 book; about 6% of machines reach it, or nearer 3% after correcting for measurement errors. — [Evocon](https://evocon.com/articles/world-class-oee-industry-benchmarks-from-more-than-50-countries/)

**Warehouse robots, measured**

| System | Result | Notes | Source |
|---|---|---|---|
| Amazon Stow (placing items into shelves) | 224 units an hour, against 243 for people on the same floor, March 2025 [measured] | 100,000 attempts checked by people: 85.86% success, 9.31% harmless retries, 4.83% defects (3.77% dropped items, 0.24% damage) | [arXiv 2505.04572](https://arxiv.org/pdf/2505.04572) |
| Amazon Robin (moving parcels) | 98% success claimed over 200 million parcels [maker]; 95.02% rising to 96.20% in a controlled test of about 180,000 picks [measured] | Up to 5 million parcels a day | [arXiv 2305.10272](https://arxiv.org/pdf/2305.10272) |
| Item picking, industry quotes | 500 to 2,400 picks an hour [maker, 2017] | One vendor put assisted human pickers at 600 to 700 | [Modern Materials Handling](https://www.mmh.com/article/robotic_piece_picking_hits_tipping_point/equipment_report) |

- The Stow design target was higher than the result: 300 units an hour on 80% of items, over 20 hours a day. People do this task more than 14 billion times a year. — [arXiv 2505.04572](https://arxiv.org/pdf/2505.04572)
- The Stow team calls damage a cost that must stay very low for the system to be commercially viable, even at 0.2%. — [arXiv 2505.04572](https://arxiv.org/pdf/2505.04572)
- A consultancy guide says demonstrations show over 99% success while real sites see 92 to 97%, or 85 to 90% on hard items. It gives no source, so treat it as opinion that happens to agree with Amazon's numbers. — [Robotics Center](https://www.roboticscenter.ai/learn/warehouse-robotics-guide) (search listing)

### Inferences

**Cost per item, worked from the figures above [computed; the $195,000 cell and five-year life are assumptions, and Amazon's real cell cost is not public]**

| | Human | Robot, one shift | Robot, two shifts |
|---|---|---|---|
| Cell cost per hour | none | $24.52 | $12.26 |
| Cost per item, machine only | $0.150 | $0.109 | $0.055 |
| Plus one third of an attendant | – | $0.164 | $0.109 |
| Plus one minute of human time per defect | – | $0.193 | $0.138 |

- The robot wins only on two or more shifts, and most of its advantage goes to attendance and clean-up. The failure rate decides the business case more than the speed.
- At 224 items an hour, 4.83% defects is about 11 an hour, or one every five and a half minutes **[computed]**.
- At 98% success, 5 million parcels a day still means about 100,000 failed picks a day **[computed]**. This works because a missed parcel stays on the belt and can be tried again.
- Success rate alone says little. For a robot with a 10-second cycle, an 8-hour shift is 2,880 cycles: 99% success gives about 29 failures a shift, 99.9% about 3, and 99.99% about one every three or four shifts **[computed]**. Unattended running needs the last of these, or a robot that recovers by itself.
- The two lines quoted for robot prices differ because the North American average covers larger robots and a different market; neither is wrong.

### Gaps
- No public failure or uptime data for Covariant, RightHand, Berkshire Grey, Ocado or Amazon Sparrow.
- No measured payback study. Everything available is a model or a vendor claim.
- No current count of the share of factory tasks automated; the best figure found is from 2015.
- Published MTBF claims for industrial arms were not found with a checkable source.

## 7. What a from-scratch robotics project should take from this, and what it should leave

### Takeaway
Take the habits, not the equipment: explicit states, hard-wired stops, a loop whose timing is logged, and failures counted from the first run. Leave the certified, vendor-locked and very fast parts until there is a product that needs them.

### Cited Findings
- Watchdog and fault state on overrun are standard PLC behaviour. — [DigiKey TechForum](https://forum.digikey.com/t/plc-response-time-explained-hardware-interrupts-vs-the-scan-cycle/63968)
- Real-time priority and reserved CPU cores matter more than the choice of kernel alone. — [arXiv 2604.19275](https://arxiv.org/html/2604.19275), [Chalmers thesis](https://odr.chalmers.se/bitstreams/ca5355ef-cdba-4463-98f5-28f062ce2d61/download)
- One host clock setting can ruin bus timing. — [Open Robotics Discourse](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)
- Many robot accidents happen during programming and testing, which is where a new project spends its time. — [OSHA](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4)
- Amazon scored each attempt as success, harmless retry, dropped item or damage, checked by people, over 100,000 tries. That is a better template than a single success rate. — [arXiv 2505.04572](https://arxiv.org/pdf/2505.04572)
- EU law will expect logs of interventions and safety-software versions for five years, and fixed limits that learning cannot change. — [Regulation 2023/1230](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R1230)

### Inferences

All of this section is recommendation, drawn from the findings above.

**Adopt on day one**

| Habit | What it means in practice | Rough cost |
|---|---|---|
| Explicit state machine | Off, Ready, Homing, Running, Stopping, Fault. Every state has allowed moves and a timeout. A fault latches until a person clears it. | Software only |
| Interlocks | Conditions that must all be true before motion: door shut, drives healthy, homed, host alive. Checked every cycle in one place. | Software plus switches |
| Emergency stop chain | Button and door switch to a safety relay or STO, separate from all code. Test it at the start of each session and log the result. | Low hundreds of dollars (estimate) |
| Three layers of control | Drive or microcontroller: current and speed, with its own limits and watchdog. Real-time Linux: 0.5 to 1 kHz. Policy: slow, may be late, may crash safely. | One microcontroller board per joint or a smart drive |
| Timing as a measured quantity | Record the period and run time of every cycle. Track the maximum, not the average. Run for 48 hours under load before trusting it. | Software only |
| Logging | Commands, sensor values, state changes, software and model versions, all on one clock. Keep the seconds before each fault. | Storage |
| Reliability figures | Attempts, success, harmless retry, defect, damage, human interventions per hour, mean time between interventions, uptime. | Discipline |
| Industrial signal habits | 24 V for switches and safety, normally-closed contacts so that a broken wire reads as "stop", input filtering, isolation between motor and logic supplies. | Small |
| Fixture first | Make the task work with the part held in a known place. Then remove one constraint at a time and measure what it costs. | Printed or machined parts |

Suggested first targets, to be adjusted: no missed cycles in 48 hours under load, worst jitter under 25% of the period, every fault leading to a stop without help, and 1,000 attempts counted before any success rate is quoted.

**Leave out for now**
- **A Siemens or Beckhoff system as the brain.** A small PLC cannot interpolate a 6-axis arm and ties the project to paid tools. One use is worthwhile: a cheap PLC with free software (CLICK or Productivity, roughly $113 to $405) as an independent supervisor for doors, power and lamps. It is not a certified safety controller.
- **Ladder logic and IEC 61499.** Copy the ideas (cyclic execution, sequential charts, events) in ordinary code.
- **Cycles below 0.5 ms over the bus.** Even factories mostly run motion at 0.5 to 2 ms. Let the drive close the fast loops.
- **Formal PL d or SIL certification.** Too early. Use certified parts (relay, STO drive, switches) and keep the design simple enough to certify later.
- **PROFINET, OPC UA, IO-Link.** Only when a customer's factory asks.
- **Full automation as a goal.** Tesla, GM and Adidas all automated before the process was stable.

**Where the factory approach stops working, and learning has something to add**
- Many different objects, soft or tangled things, unknown positions, places built for people, and jobs too small to pay for a fixture.
- Even there, the best measured system wraps a modest amount of learning in a large amount of ordinary engineering.
- The honest bar for a learned skill is a factory one: failures per shift, not success in a video.

### Gaps
- No study was found that measures how much each of these habits improves reliability in a research robot. The case for them rests on industrial practice and the evidence in earlier sections.
- Costs in the table without a link are estimates by the author of these notes.
