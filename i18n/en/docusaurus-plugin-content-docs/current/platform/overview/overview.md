# Functional diagram

![Function Diagram](@site/docs/platform/overview/img/FunctionalDiagram.png)

## Main components
### Motors
![Motor](@site/docs/platform/overview/img/motor.png)

We do not need high speed or a large payload, so JGB37-520-256RPM motors suit us well.
They are 6 V DC motors with a built-in gearbox and encoder. The maximum wheel speed is 256 rpm. With an 87 mm wheel the maximum robot speed is about 4 km/h.
These motors are sold together with wheels and a convenient bracket for mounting them to the chassis. The maximum current draw is 0.33 A.

### Motor driver module (H-Bridge)
![H-Bridge](@site/docs/platform/overview/img/hbridge.png)

The L298N Dual H-Bridge motor driver module can drive two DC motors or one stepper motor. It supports voltages from 5 V to 35 V and a maximum current of 2 A per channel. The module has overheating protection and controls the direction and speed of the motors with pulse-width modulation (PWM).
