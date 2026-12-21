"""Settings. Pin numbers use BOARD numbering (the physical pin number on the header).

CHECK AGAINST YOUR WIRING. The original report code used pins 37, 11 and 13 for the
LEDs, but 37 and 11 are also LCD data pins. The LED pins below are different, free pins.
"""

# DC motor driver inputs
MOTOR_FORWARD = 3
MOTOR_BACK = 5

# RGB LED (one pin per colour)
LED_RED = 29
LED_GREEN = 31
LED_BLUE = 33

# 16x2 LCD in 4-bit mode
LCD_RS = 40
LCD_EN = 38
LCD_DATA = (37, 36, 10, 11)  # D4, D5, D6, D7

MAX_ATTEMPTS = 3      # wrong cards allowed before manager-card mode
UNLOCK_SECONDS = 1    # how long the motor runs to open the door
