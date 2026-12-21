"""Run the door lock.

  python -m rfid_door.main --simulate      try it on any computer (type card IDs)
  python -m rfid_door.main                 run on the Raspberry Pi with the hardware
"""
import argparse
import json
from pathlib import Path

from . import config
from .access_control import AccessController, Event
from .access_log import AccessLog

ROOT = Path(__file__).resolve().parent.parent


def load_cards(path=None):
    p = Path(path) if path else ROOT / "cards.json"
    if not p.exists():
        p = ROOT / "cards.example.json"
        print(f"Using example cards from {p.name}. Copy it to cards.json and add your own IDs.")
    data = json.loads(p.read_text())
    return data["users"], data["managers"]


def present(hw, result):
    ev = result.event
    if ev in (Event.UNLOCKED, Event.MANAGER_UNLOCKED):
        hw.show("Door unlocked", "successfully")
        hw.unlock(config.UNLOCK_SECONDS)
    elif ev == Event.INVALID:
        word = "attempt" if result.attempts_left == 1 else "attempts"
        hw.show("Invalid card", f"{result.attempts_left} {word} left")
        hw.led("red", 2)
    elif ev == Event.LOCKED_OUT:
        hw.show("Attempts over", "Manager card")
        hw.led("red", 1)
        hw.led("blue", 2)
    elif ev == Event.KEY_MODE:
        hw.show("Use the key to", "unlock")
        hw.led("red", 1)


def run(hw, controller, log):
    hw.show("Place your card", "on the reader")
    while True:
        card = hw.read_card()
        if card is None:
            break
        result = controller.handle(card)
        log.record(card, result.event.value)
        present(hw, result)
        print(f"card={card} -> {result.event.value}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="RFID door unlocking system")
    ap.add_argument("--simulate", action="store_true", help="use keyboard instead of hardware")
    ap.add_argument("--cards", help="path to a cards JSON file")
    ap.add_argument("--db", default="access_log.db", help="SQLite file for the audit trail")
    args = ap.parse_args(argv)

    users, managers = load_cards(args.cards)
    controller = AccessController(users, managers, config.MAX_ATTEMPTS)
    log = AccessLog(args.db)

    if args.simulate:
        from .hardware import ConsoleHardware
        hw = ConsoleHardware()
    else:
        from .hardware import PiHardware
        hw = PiHardware()

    try:
        run(hw, controller, log)
    except KeyboardInterrupt:
        pass
    finally:
        hw.close()
        print("Access summary:", log.counts())
        log.close()


if __name__ == "__main__":
    main()
