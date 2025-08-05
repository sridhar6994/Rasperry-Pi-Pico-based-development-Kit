from machine import Pin, ADC
import time

# Define ADC pin for LDR
ldr = ADC(Pin(28))

# Define output pins
out1 = Pin(20, Pin.OUT)
out2 = Pin(21, Pin.OUT)

# Middle threshold for 16-bit ADC (0–65535)
threshold = 40000

while True:
    ldr_value = ldr.read_u16()
    print("LDR Value:", ldr_value)  # Optional: for debugging in serial console

    if ldr_value < threshold:
        out1.value(1)
        out2.value(1)
    else:
        out1.value(0)
        out2.value(0)

    time.sleep(0.1)
