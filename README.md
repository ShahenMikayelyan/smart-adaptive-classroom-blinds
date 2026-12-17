# Smart Adaptive Classroom Window Blinds

**UFAR — Project S1: Digital Manufacturing (2026–2027)**  
**Project type:** Individual project  
**Microcontroller:** Raspberry Pi Pico 2  
**Programming language:** MicroPython  
**Instructor:** Narek Tigranyan

## Project overview

A small simulated classroom blind controller that adjusts a servo according to ambient light, with manual user control. This is a functional simulation of the control logic, not a finished physical blind or a validated glare-reduction system.

## Run the simulation

[Open the saved Wokwi simulation](https://wokwi.com/projects/483660287791160321).

1. Start the simulation; automatic mode is active by default.
2. Change the photoresistor's light setting. A sustained threshold crossing changes the servo target.
3. Press the blue button (or B) to switch to manual mode, then turn the potentiometer to adjust the position.
4. Press again to return to automatic mode. The LED fades in automatic mode and stays on in manual mode.
5. View the mode, relative brightness and servo pulse command in the serial monitor.

## Components and files

- Raspberry Pi Pico 2; LDR module; potentiometer; push button; servo; green LED and 330 Ω resistor; breadboard.
- [Wokwi source and wiring](wokwi/): `main.py` and `diagram.json`.
- [Test notes](tests/simulation-results.md): functional simulation observations and software-only logic checks.

## Control logic

The light reading is inverted and averaged over ten samples. Automatic mode uses relative brightness thresholds of 32,000 and 38,000, with a two-second confirmation delay for sustained changes. Manual mode maps the potentiometer to the 1,000–2,000 µs servo command range. A debounced button selects the mode. The servo command moves gradually and the LED indicates the mode.

## Scope and limitations

- Values are relative ADC readings, not calibrated lux.
- One LDR cannot fully measure glare or classroom visual comfort.
- A commanded servo pulse does not confirm the actual blind position.
- Wokwi was used for circuit and control-logic testing. Physical hardware, power stability, mechanisms, energy savings and classroom outcomes were not tested.
- The servo's VBUS connection is for Wokwi only; a physical build requires a suitable supply, common ground and verified mechanical limits.
- Manual override is an accessibility feature, but ADA compliance has not been established.

## Development status

**Working Wokwi simulation completed; physical prototype remains future work.**

Research findings are discussed with APA references in the separate university report.
