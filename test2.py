import unittest

from rfid_door.access_control import AccessController, Event


def make():
    return AccessController(user_ids=[1, 2], manager_ids=[99], max_attempts=3)


class AccessTests(unittest.TestCase):
    def test_valid_card_unlocks(self):
        self.assertEqual(make().handle(1).event, Event.UNLOCKED)

    def test_invalid_card_counts_down(self):
        c = make()
        r1, r2 = c.handle(555), c.handle(555)
        self.assertEqual((r1.event, r1.attempts_left), (Event.INVALID, 2))
        self.assertEqual((r2.event, r2.attempts_left), (Event.INVALID, 1))

    def test_third_invalid_card_locks_out(self):
        c = make()
        c.handle(555); c.handle(555)
        self.assertEqual(c.handle(555).event, Event.LOCKED_OUT)

    def test_manager_card_unlocks_then_resets(self):
        c = make()
        for _ in range(3):
            c.handle(555)
        self.assertEqual(c.handle(99).event, Event.MANAGER_UNLOCKED)
        self.assertEqual(c.handle(1).event, Event.UNLOCKED)     # back to normal
        self.assertEqual(c.handle(555).attempts_left, 2)        # attempts restored

    def test_wrong_manager_card_goes_to_key_mode(self):
        c = make()
        for _ in range(3):
            c.handle(555)
        self.assertEqual(c.handle(1).event, Event.KEY_MODE)     # a user card is not a manager card

    def test_user_card_resets_attempts(self):
        c = make()
        c.handle(555); c.handle(555)
        c.handle(1)
        self.assertEqual(c.handle(555).attempts_left, 2)


if __name__ == "__main__":
    unittest.main()
