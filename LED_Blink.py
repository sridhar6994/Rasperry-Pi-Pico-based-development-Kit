from machine import Pin
import time

# Define pins
led1 = Pin(17, Pin.OUT)  # GP17
led2 = Pin(22, Pin.OUT)  # GP22

# Blink both LEDs alternately
while True:
    led1.value(1)   # Turn on LED1
    led2.value(0)   # Turn off LED2
    time.sleep(0.5)

    led1.value(0)   # Turn off LED1
    led2.value(1)   # Turn on LED2
    time.sleep(0.5)
