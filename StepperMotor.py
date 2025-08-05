from machine import Pin, ADC
import time

# Define stepper motor pins
IN1 = Pin(6, Pin.OUT)
IN2 = Pin(7, Pin.OUT)
IN3 = Pin(14, Pin.OUT)
IN4 = Pin(15, Pin.OUT)

# Potentiometer on GP27
pot_adc = ADC(27)

# Full-step sequence (forward direction)
step_sequence = [
    (0, 0, 0, 1),  # Step 1
    (0, 0, 1, 0),  # Step 2
    (0, 1, 0, 0),  # Step 3
    (1, 0, 0, 0)   # Step 4
]

# Infinite loop
while True:
    # Read ADC value and map to delay (2 ms to 50 ms)
    pot_value = pot_adc.read_u16()
    delay = (pot_value / 65535) * (0.05 - 0.002) + 0.002

    # Loop through step sequence FORWARD
    for step in step_sequence:
        IN1.value(step[0])
        IN2.value(step[1])
        IN3.value(step[2])
        IN4.value(step[3])
        time.sleep(delay)
        
#      # Loop through step sequence REVERSE
#     for step in step_sequence:
#         IN1.value(step[3])
#         IN2.value(step[2])
#         IN3.value(step[1])
#         IN4.value(step[0])
#         time.sleep(delay)   
