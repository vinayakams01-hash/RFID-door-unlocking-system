import unittest

from rfid_door.access_log import AccessLog
from rfid_door import lcd as lcd_module


class FakeGPIO:
    OUT = "OUT"

    def __init__(self):
        self.calls = []

    def setup(self, pin, mode):
        pass

    def output(self, pin, value):
        self.calls.append((pin, value))


class LogTests(unittest.TestCase):
    def test_record_and_counts(self):
        log = AccessLog(":memory:")
        log.record(1001, "unlocked")
        log.record(555, "invalid")
        log.record(556, "invalid")
        self.assertEqual(log.counts(), {"invalid": 2, "unlocked": 1})
        self.assertEqual(len(log.recent(10)), 3)


class LCDTests(unittest.TestCase):
    def test_high_nibble_then_low_nibble(self):
        lcd_module.time.sleep = lambda s: None          # no waiting in tests
        g = FakeGPIO()
        lcd = lcd_module.LCD(g, rs=40, en=38, data_pins=(37, 36, 10, 11))
        g.calls.clear()
        lcd._send(0xA5, rs_flag=1)                      # high nibble 0xA = 1010, low 0x5 = 0101
        data = [c for c in g.calls if c[0] in (37, 36, 10, 11)]
        self.assertEqual(data[:4], [(37, 0), (36, 1), (10, 0), (11, 1)])   # 0xA
        self.assertEqual(data[4:8], [(37, 1), (36, 0), (10, 1), (11, 0)])  # 0x5


if __name__ == "__main__":
    unittest.main()
