"""Access rules, with no hardware code, so they can be tested on any computer.

Flow (from the report's flow chart):
  1. A valid user card unlocks the door.
  2. An invalid card uses up one of 3 attempts.
  3. After 3 invalid cards the system waits for a manager card.
  4. A valid manager card unlocks the door.
  5. Any other card in manager mode switches to key mode (open with a physical key).
"""
from dataclasses import dataclass
from enum import Enum


class Event(str, Enum):
    UNLOCKED = "unlocked"
    INVALID = "invalid"
    LOCKED_OUT = "locked_out"            # attempts used up, waiting for manager card
    MANAGER_UNLOCKED = "manager_unlocked"
    KEY_MODE = "key_mode"


@dataclass(frozen=True)
class Result:
    event: Event
    attempts_left: int


class AccessController:
    def __init__(self, user_ids, manager_ids, max_attempts=3):
        self.users = set(user_ids)
        self.managers = set(manager_ids)
        self.max_attempts = max_attempts
        self._attempts = max_attempts
        self._manager_mode = False

    def _reset(self):
        self._attempts = self.max_attempts
        self._manager_mode = False

    def handle(self, card_id):
        if self._manager_mode:
            ok = card_id in self.managers
            self._reset()
            return Result(Event.MANAGER_UNLOCKED if ok else Event.KEY_MODE, self._attempts)

        if card_id in self.users:
            self._reset()
            return Result(Event.UNLOCKED, self._attempts)

        self._attempts -= 1
        if self._attempts <= 0:
            self._manager_mode = True
            return Result(Event.LOCKED_OUT, 0)
        return Result(Event.INVALID, self._attempts)
