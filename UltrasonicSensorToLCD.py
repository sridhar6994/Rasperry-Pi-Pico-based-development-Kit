from machine import Pin, I2C, time_pulse_us
import time

# ----------- LCD DRIVER CODE START -----------
class LcdApi:
    def __init__(self, num_lines, num_columns):
        self.num_lines = num_lines
        self.num_columns = num_columns
        self.cursor_x = 0
        self.cursor_y = 0

    def clear(self):
        self.hal_write_command(0x01)
        time.sleep_ms(2)
        self.move_to(0, 0)

    def move_to(self, cursor_x, cursor_y):
        self.cursor_x = cursor_x
        self.cursor_y = cursor_y
        addr = cursor_x + 0x40 * cursor_y
        self.hal_write_command(0x80 | addr)

    def putstr(self, string):
        for char in string:
            self.hal_write_data(ord(char))

class I2cLcd(LcdApi):
    LCD_ADDR = 0x27  # Change to 0x3F if needed
    ENABLE = 0b00000100
    BACKLIGHT = 0b00001000

    def __init__(self, i2c, num_lines, num_columns):
        self.i2c = i2c
        self.addr = self.LCD_ADDR
        self.backlight = self.BACKLIGHT
        self.num_lines = num_lines
        self.num_columns = num_columns
        self._init_lcd()

    def _init_lcd(self):
        time.sleep_ms(20)
        self._write_init(0x03)
        time.sleep_ms(5)
        self._write_init(0x03)
        time.sleep_ms(5)
        self._write_init(0x03)
        time.sleep_ms(5)
        self._write_init(0x02)
        time.sleep_ms(5)

        self.hal_write_command(0x28)
        self.hal_write_command(0x0C)
        self.hal_write_command(0x06)
        self.clear()

    def _write_init(self, nibble):
        self._write_byte(nibble << 4)

    def _write_byte(self, data):
        self.i2c.writeto(self.addr, bytes([data | self.backlight]))
        self._pulse_enable(data)

    def _pulse_enable(self, data):
        self.i2c.writeto(self.addr, bytes([data | self.ENABLE | self.backlight]))
        time.sleep_us(500)
        self.i2c.writeto(self.addr, bytes([(data & ~self.ENABLE) | self.backlight]))
        time.sleep_us(100)

    def hal_write_command(self, cmd):
        self._write_nibble(cmd & 0xF0)
        self._write_nibble((cmd << 4) & 0xF0)

    def hal_write_data(self, data):
        self._write_nibble((data & 0xF0) | 0x01)
        self._write_nibble(((data << 4) & 0xF0) | 0x01)

    def _write_nibble(self, nibble):
        self._write_byte(nibble)
# ----------- LCD DRIVER CODE END -----------

# ----------- ULTRASONIC SENSOR SETUP -----------
trigger = Pin(2, Pin.OUT)
echo = Pin(3, Pin.IN)

def read_distance_cm():
    trigger.low()
    time.sleep_us(2)
    trigger.high()
    time.sleep_us(10)
    trigger.low()

    try:
        duration = time_pulse_us(echo, 1, 50000)  # timeout = 50ms
        distance_cm = duration // 58  # Convert to integer cm
        if 2 <= distance_cm <= 400:
            return distance_cm
    except OSError:
        pass
    return None  # Invalid reading
# ----------- END ULTRASONIC SETUP -----------

# ----------- LCD INIT -----------
i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)
lcd = I2cLcd(i2c, 2, 16)

lcd.clear()
lcd.putstr("Distance Sensor")
time.sleep(1)

# ----------- MAIN LOOP -----------
last_valid_distance = None

while True:
    distance = read_distance_cm()	

    if distance is not None:
        last_valid_distance = distance
        lcd.move_to(0, 0)
        lcd.putstr("Distance:      ")
        lcd.move_to(10, 0)
        lcd.putstr("{:>3} cm".format(distance))

    time.sleep(0.5)
