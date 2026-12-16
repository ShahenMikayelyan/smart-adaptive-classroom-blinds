# Smart Adaptive Classroom Window Blinds

**UFAR — Project S1: Digital Manufacturing (2026–2027)**  
**Project type:** Individual project  
**Microcontroller:** Raspberry Pi Pico 2  
**Programming language:** MicroPython  
**Instructor:** Narek Tigranyan

## Project overview

This project explores a low-cost, microcontroller-based prototype that adjusts miniature classroom window-blind slats in response to changes in ambient light. It is intended as a demonstrator of daylight-responsive shading with both automatic operation and manual user control.

## Problem addressed

Direct sunlight entering a classroom can create uncomfortable brightness and reflections for students and teachers. Conventional curtains or blinds generally require occupants to adjust them manually. This project investigates whether a simple light-responsive prototype can demonstrate an alternative way to adjust a small blind mechanism.

The project does **not** assume that one light sensor can measure visual glare or guarantee improved visual comfort. These limitations will be considered during research and testing.

## Project objective

Design, simulate and, where the available hardware permits, physically test a Raspberry Pi Pico 2 prototype that responds to relative ambient-light readings by adjusting a miniature blind mechanism, while preserving a manual override.

## Proposed components

- Raspberry Pi Pico 2
- LDR photoresistor with a voltage-divider circuit
- Hobby servo motor for adjusting the blind slats
- Tactile push button for switching operating modes
- Potentiometer for manual angle adjustment
- PWM-controlled LED for status indication
- Appropriate servo power supply and power-stability components

The final wiring, GPIO assignments and control logic will be documented after the circuit design is reviewed and tested.

## Proposed operation

### Automatic mode
1. The LDR provides an analog reading representing the light level at its location.
2. The Pico compares the reading with a configurable threshold.
3. The servo moves the miniature blind mechanism to a selected position.
4. Hysteresis or a suitable tolerance range will be considered to reduce unnecessary movement when readings fluctuate near the threshold.

### Manual mode
The user switches modes with the push button and uses the potentiometer to select the servo position.

### Status indication
The LED provides a visual indication of the selected mode or system state. Its exact behavior will be finalized during implementation.

## Scope and limitations

- The LDR provides a relative analog reading; it is not a calibrated lux meter.
- A single LDR reading cannot fully represent glare, visual contrast or the visual experience at every student desk.
- The prototype will demonstrate sensing and control logic. It will not be described as a certified building-control or safety system.
- Claims about glare reduction, improved learning outcomes or energy savings will only be made if supported by appropriate measurements and evidence.
- Wokwi simulation can help verify circuit logic, but physical operation and mechanical reliability require separate testing.

## Accessibility considerations

Automatic adjustment may reduce the need for repeated manual operation. A manual mode is also planned so a user can choose a preferred blind position. The design will consider ease of operation and relevant accessibility guidance. The project will not claim full ADA compliance without checking applicable requirements and evaluating the actual controls and their placement.

## Development status

**Current stage: project definition and research.**

The repository has been created and the academic research review is being assembled. Circuit design, MicroPython implementation, simulation and testing are planned next. No prototype test results are claimed at this stage.

## Planned repository contents

- `research/` — research notes and source-verification records.
- `documentation/` — design notes, wiring information and report-related technical documentation.
- `wokwi/` — Wokwi simulation files and links.
- `screenshots/` — genuine screenshots of the circuit, simulation and development.
- `tests/` — test procedures and observed results.
- `main.py` — MicroPython program, to be added after the design is reviewed.

## Tools

- Raspberry Pi Pico 2
- MicroPython
- Wokwi (planned for circuit simulation)
- Git and GitHub for version control

## Academic integrity and project evidence

Research findings will be cited using APA 7th edition in the university report. Bibliographic details and claims will be checked against the original publications where possible. Development progress, screenshots and test results will be added only after the corresponding work has been completed.

---

This repository documents the development of an individual UFAR Project S1 prototype.
