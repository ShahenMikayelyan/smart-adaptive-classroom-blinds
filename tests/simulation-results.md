# Simulation results

These are functional checks, not physical prototype measurements.

| Environment | Check | Observed result |
|---|---|---|
| Wokwi | Separate components | Button returned 0 when pressed; analog inputs and PWM components responded. |
| Wokwi | Bright condition | `AUTO CLOSED | light: 49532 | servo us: 2000` |
| Wokwi | Button hold and manual control | Manual mode entered; 1000 and 2000 µs endpoints observed. |
| Local Python input/timing mock | Short bright pulse | Open state retained. |
| Local Python mock | Sustained bright input | Closed state reached at 2000 µs. |
| Local Python mock | Brightness inside band (35000) | Closed target held. |
| Local Python mock | Manual override and potentiometer | 1000 and 2000 µs endpoints reached. |
| Local Python mock | Return to automatic mode and sustained low light | Automatic mode resumed; open target reached at 1000 µs. |

The mock tests verify control program decisions with synthetic inputs and are not Wokwi screenshots or classroom measurements. The final working Wokwi circuit was saved at [the project link](https://wokwi.com/projects/483660287791160321). Physical measurements, real servo power stability, mechanical loads and a long-duration reliability trial were not performed.
