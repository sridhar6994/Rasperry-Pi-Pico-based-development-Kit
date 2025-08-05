from machine import Pin
import time

# Define pins (active-low)
# North
nr = Pin(10, Pin.OUT)
ng = Pin(16, Pin.OUT)
ny = Pin(18, Pin.OUT)
# East
er = Pin(4, Pin.OUT)
eg = Pin(0, Pin.OUT)
ey = Pin(6, Pin.OUT)
# South
sr = Pin(7, Pin.OUT)
sg = Pin(14, Pin.OUT)
sy = Pin(15, Pin.OUT)
# West
wr = Pin(19, Pin.OUT)
wg = Pin(17, Pin.OUT)
wy = Pin(22, Pin.OUT)

# Turn OFF all LEDs
def all_off():
    for led in [nr, ng, ny, er, eg, ey, sr, sg, sy, wr, wg, wy]:
        led.value(1)

while True:
    # === NORTH GREEN ===
    all_off()
    ng.value(0)   # North green ON
    er.value(0)   # Others RED
    sr.value(0)
    wr.value(0)
    time.sleep(5)

    # === NORTH & EAST YELLOW ===
    all_off()
    ny.value(0)   # North yellow
    ey.value(0)   # East yellow
    sr.value(0)   # Others RED
    wr.value(0)
    time.sleep(2)

    # === EAST GREEN ===
    all_off()
    eg.value(0)
    nr.value(0)
    sr.value(0)
    wr.value(0)
    time.sleep(5)

    # === EAST & SOUTH YELLOW ===
    all_off()
    ey.value(0)
    sy.value(0)
    nr.value(0)
    wr.value(0)
    time.sleep(2)

    # === SOUTH GREEN ===
    all_off()
    sg.value(0)
    nr.value(0)
    er.value(0)
    wr.value(0)
    time.sleep(5)

    # === SOUTH & WEST YELLOW ===
    all_off()
    sy.value(0)
    wy.value(0)
    nr.value(0)
    er.value(0)
    time.sleep(2)

    # === WEST GREEN ===
    all_off()
    wg.value(0)
    nr.value(0)
    er.value(0)
    sr.value(0)
    time.sleep(5)

    # === WEST & NORTH YELLOW ===
    all_off()
    wy.value(0)
    ny.value(0)
    er.value(0)
    sr.value(0)
    time.sleep(2)
