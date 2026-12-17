# Wokwi Simulation

[Open the saved Wokwi project](https://wokwi.com/projects/483660287791160321).

- `main.py`: final MicroPython controller
- `diagram.json`: breadboard circuit

Run the simulation in Wokwi. Automatic mode starts by default. Change the photoresistor's simulated light level; the controller waits for a sustained threshold crossing before changing target. Press the blue button (or B) to toggle manual mode. Turn the potentiometer in manual mode to change the commanded servo position. The green LED fades in automatic mode and stays on in manual mode. The serial monitor displays mode, relative brightness (not lux), and commanded pulse width in microseconds.

Pins: GP26 potentiometer, GP27 light sensor AO, GP14 active-low button, GP15 LED through 330 ohms, GP16 servo PWM. Sensors use 3.3 V. The simulated servo uses VBUS only in Wokwi. For a physical prototype, select a suitable separate regulated supply and common ground, verify servo limits, and calibrate the sensor.

Status: simulated circuit and control logic tested; no physical prototype or classroom measurements completed.
