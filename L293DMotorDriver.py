from machine import Pin, PWM, ADC
import time

# Motor direction pins
motor_in1 = Pin(6, Pin.OUT)
motor_in2 = Pin(7, Pin.OUT)

# Potentiometer ADC on GP27
pot_adc = ADC(27)

# PWM on ENA (GP14)
enable = PWM(Pin(14))
enable.freq(20000)

while True:
    # --- Forward direction for 10 seconds ---
    motor_in1.value(1)
    motor_in2.value(0)
    print("Motor: FORWARD")
    
#     motor_in1.value(0)
#     motor_in2.value(1)
#     print("Motor: REVERSE")

    start_time = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start_time) < 10000:  # 10 seconds
        pot_value = pot_adc.read_u16()
        speed_value = 65535 - pot_value
        enable.duty_u16(speed_value)
        time.sleep(0.1)  # Adjust speed every 100ms

