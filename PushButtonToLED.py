from machine import Pin
import time

# Define LED pins (outputs)
led1 = Pin(10, Pin.OUT)
led2 = Pin(16, Pin.OUT)
led3 = Pin(18, Pin.OUT)
led4 = Pin(19, Pin.OUT)

# Define push button pins (inputs with pull-up because they are active-low)
btn1 = Pin(6, Pin.IN, Pin.PULL_UP)
btn2 = Pin(7, Pin.IN, Pin.PULL_UP)
btn3 = Pin(14, Pin.IN, Pin.PULL_UP)
btn4 = Pin(15, Pin.IN, Pin.PULL_UP)

while True:
    # Button 1 → LED 1
    led1.value(1 if btn1.value() else 0)

    # Button 2 → LED 2
    led2.value(1 if btn2.value() else 0)

    # Button 3 → LED 3
    led3.value(1 if btn3.value() else 0)

    # Button 4 → LED 4
    led4.value(1 if btn4.value() else 0)

    time.sleep(0.01)  # Small delay for switch debounce
