"""16x2 LCD driver, 4-bit mode (HD44780).

Each byte is sent as two 4-bit halves: the high nibble first, then the low nibble.
The GPIO object is passed in, so this file can be tested without a Raspberry Pi.
"""
import time


class LCD:
    def __init__(self, gpio, rs, en, data_pins):
        self.gpio = gpio
        self.rs = rs
        self.en = en
        self.data = tuple(data_pins)  # D4, D5, D6, D7
        for pin in (rs, en, *self.data):
            gpio.setup(pin, gpio.OUT)
        for cmd in (0x33, 0x32, 0x28, 0x0C, 0x01):  # 4-bit, 2 lines, display on, clear
            self._send(cmd, rs_flag=0)
        time.sleep(0.005)

    def _pulse(self):
        self.gpio.output(self.en, 1)
        time.sleep(0.0005)
        self.gpio.output(self.en, 0)
        time.sleep(0.0005)

    def _nibble(self, value):
        for i, pin in enumerate(self.data):
            self.gpio.output(pin, (value >> i) & 1)
        self._pulse()

    def _send(self, byte, rs_flag):
        self.gpio.output(self.rs, rs_flag)
        self._nibble(byte >> 4)      # high half first
        self._nibble(byte & 0x0F)    # then low half

    def command(self, byte):
        self._send(byte, 0)

    def write(self, text):
        for ch in text:
            self._send(ord(ch), 1)

    def show(self, line1, line2=""):
        self.command(0x01)           # clear
        time.sleep(0.002)
        self.command(0x80)           # line 1
        self.write(line1[:16])
        self.command(0xC0)           # line 2
        self.write(line2[:16])
