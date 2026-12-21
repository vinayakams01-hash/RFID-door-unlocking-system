"""Two interchangeable hardware layers:
  PiHardware      real Raspberry Pi: RFID reader, LCD, LEDs, motor driver
  ConsoleHardware keyboard and screen, for trying the project on any computer
"""
import time

from . import config


class ConsoleHardware:
    def show(self, line1, line2=""):
        print(f"  [LCD] {line1:<16}|\n        {line2:<16}|")

    def led(self, color, seconds=0):
        print(f"  [LED] {color}")

    def unlock(self, seconds=0):
        print("  [MOTOR] door unlocked, green LED on")

    def read_card(self):
        try:
            raw = input("Card ID (q to quit): ").strip()
        except EOFError:
            return None
        if raw.lower() in ("q", "quit", ""):
            return None
        try:
            return int(raw)
        except ValueError:
            return -1  # not a number, treated as an unknown card

    def close(self):
        pass


class PiHardware:
    def __init__(self):
        import RPi.GPIO as GPIO
        from mfrc522 import SimpleMFRC522
        from .lcd import LCD

        self.gpio = GPIO
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BOARD)
        self.leds = {"red": config.LED_RED, "green": config.LED_GREEN, "blue": config.LED_BLUE}
        for pin in (config.MOTOR_FORWARD, config.MOTOR_BACK, *self.leds.values()):
            GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)
        self.lcd = LCD(GPIO, config.LCD_RS, config.LCD_EN, config.LCD_DATA)
        self.reader = SimpleMFRC522()

    def show(self, line1, line2=""):
        self.lcd.show(line1, line2)

    def led(self, color, seconds=1):
        pin = self.leds[color]
        self.gpio.output(pin, 1)
        time.sleep(seconds)
        self.gpio.output(pin, 0)

    def unlock(self, seconds=config.UNLOCK_SECONDS):
        g = self.gpio
        g.output(config.MOTOR_FORWARD, 1)
        g.output(config.MOTOR_BACK, 0)
        g.output(self.leds["green"], 1)
        time.sleep(seconds)
        g.output(config.MOTOR_FORWARD, 0)
        g.output(config.MOTOR_BACK, 0)
        g.output(self.leds["green"], 0)

    def read_card(self):
        card_id, _text = self.reader.read()  # waits until a card is placed
        return card_id

    def close(self):
        self.gpio.cleanup()
