# UFAR S1 | Smart Adaptive Classroom Window Blinds
# Wokwi only. Check servo supply and mechanical limits before hardware use.
from machine import Pin, ADC, PWM
from time import ticks_ms, ticks_diff, sleep_ms

pot = ADC(Pin(26))
ldr = ADC(Pin(27))
button = Pin(14, Pin.IN, Pin.PULL_UP)
led = PWM(Pin(15))
led.freq(1000)
servo = PWM(Pin(16))
servo.freq(50)

# Starting values for simulation. Brightness is relative, not lux.
LOW, HIGH = 32000, 38000
OPEN, CLOSED = 1000, 2000  # pulse widths in microseconds
DELAY = 2000

def brightness():
    return 65535 - ldr.read_u16()

def auto_start(light):
    return CLOSED if light > (LOW + HIGH) // 2 else OPEN

sleep_ms(250)
samples = [brightness() for _ in range(10)]
index = 0
auto = True
target = auto_start(sum(samples) // 10)
pulse = 1500
pending = None
stable = previous = 1
changed = last_print = fade_start = ticks_ms()

while True:
    now = ticks_ms()
    samples[index] = brightness()
    index = (index + 1) % len(samples)
    light = sum(samples) // len(samples)

    # A held button counts once. Accept a change after 30 ms of stability.
    reading = button.value()
    if reading != previous:
        previous = reading
        changed = now
    if reading != stable and ticks_diff(now, changed) >= 30:
        stable = reading
        if stable == 0:
            auto = not auto
            pending = None
            if auto:
                target = auto_start(light)
                fade_start = now

    if auto:
        # Require two continuous seconds beyond the relevant threshold.
        switch = (target == OPEN and light > HIGH) or (
                  target == CLOSED and light < LOW)
        if not switch:
            pending = None
        elif pending is None:
            pending = now
        elif ticks_diff(now, pending) >= DELAY:
            target = CLOSED if target == OPEN else OPEN
            pending = None

        phase = ticks_diff(now, fade_start) % 2400
        led.duty_u16(abs(phase - 1200) * 65535 // 1200)
        state = "AUTO OPEN" if target == OPEN else "AUTO CLOSED"
    else:
        desired = OPEN + pot.read_u16() * (CLOSED - OPEN) // 65535
        if abs(desired - target) >= 10 or desired in (OPEN, CLOSED):
            target = desired
        led.duty_u16(65535)
        state = "MANUAL"

    # Move gradually without blocking the button.
    pulse += max(-20, min(20, target - pulse))
    servo.duty_u16(pulse * 65535 // 20000)
    if ticks_diff(now, last_print) >= 500:
        print(state, "| light:", light, "| servo us:", pulse)
        last_print = now
    sleep_ms(20)

