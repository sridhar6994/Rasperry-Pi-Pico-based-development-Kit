from machine import Pin, I2C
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
    LCD_ADDR = 0x27  # Usually 0x27 or 0x3F
    LCD_WIDTH = 16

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

# ----------- DHT11 DRIVER WITHOUT CHECKSUM -----------
class DHT11:
    def __init__(self, pin):
        self.pin = Pin(pin, Pin.OUT, Pin.PULL_UP)

    def measure(self):
        data = []
        self.pin.init(Pin.OUT)
        self.pin.value(0)
        time.sleep_ms(20)
        self.pin.value(1)
        time.sleep_us(40)
        self.pin.init(Pin.IN)

        for i in range(84):
            count = 0
            while self.pin() == (i % 2):
                count += 1
                if count > 100:
                    break
            data.append(count)

        bits = []
        for i in range(3, len(data), 2):
            bits.append(1 if data[i] > data[i - 1] else 0)

        bytes_ = [0, 0, 0, 0, 0]
        for i in range(40):
            bytes_[i // 8] <<= 1
            bytes_[i // 8] |= bits[i]

        self.humidity = bytes_[0]
        self.temperature = bytes_[2]
# ----------- DHT11 DRIVER END -----------

# Initialize I2C and LCD
i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)
lcd = I2cLcd(i2c, 2, 16)

# Initialize DHT11 on GP11
sensor = DHT11(11)

lcd.clear()
lcd.putstr("Reading Sensor...")

time.sleep(2)

# Main loop
while True:
    try:
        sensor.measure()
        temp = sensor.temperature
        hum = sensor.humidity

        lcd.move_to(0, 0)
        lcd.putstr("Temp: {:2d} C     ".format(temp))
        lcd.move_to(0, 1)
        lcd.putstr("Humidity: {:2d}%   ".format(hum))
    except:
        lcd.clear()
        lcd.putstr("Sensor Error")

    time.sleep(2)
