from machine import I2C, Pin, ADC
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
    LCD_ADDR = 0x27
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

# Initialize I2C and LCD
i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)
lcd = I2cLcd(i2c, 2, 16)

# Initialize ADC pins
pot_adc = ADC(27)   # GP27 (Channel 1)
lm35_adc = ADC(26)  # GP26 (LM35)

# Read ADC as millivolts
def read_adc_mv(adc_pin):
    return (adc_pin.read_u16() * 3300) // 65535

# Get temperature from LM35
def lm35_temp_c(adc_pin):
    mv = read_adc_mv(adc_pin)
    return mv // 10

# Main loop
while True:
    raw_val = pot_adc.read_u16()         # 0 to 65535
    channel1 = 100 - (raw_val * 100 // 65535)  # Inverted from 100 to 0

    temp_c = lm35_temp_c(lm35_adc)

    lcd.move_to(0, 0)
    lcd.putstr("Channel-1: {:2d} C ".format(channel1))

    lcd.move_to(0, 1)
    lcd.putstr("LM35-Temp: {:2d} C ".format(temp_c))

    time.sleep(1)
