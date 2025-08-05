from machine import Pin
import time

# Define IR sensor input pin
ir_sensor = Pin(12, Pin.IN)

# Define output pins
out1 = Pin(20, Pin.OUT)
out2 = Pin(21, Pin.OUT)

while True:
    ir_value = ir_sensor.value()
    print("IR Sensor:", ir_value)  # Optional: for debugging

    if ir_value == 0:  # IR detects obstacle (LOW)
        out1.value(0)
        out2.value(0)
    else:  # No obstacle (HIGH)
        out1.value(1)
        out2.value(1)

    time.sleep(0.1)
