# RFID Door Unlocking System (Raspberry Pi)

A door access control system built during my Industry 4.0 internship at Loginware Softtec
Pvt Ltd (B.E. Electronics and Communication, 2023-24). A Raspberry Pi reads an RFID card,
checks it, and unlocks the door with a DC motor. An LCD and a coloured LED show the result,
and every scan is saved in a SQLite audit log.

You can run it on any computer with the built-in simulator, no hardware needed.

## How it works
1. Place a card on the RFID reader (MFRC522).
2. **Valid card:** door unlocks, green LED, LCD shows "Door unlocked successfully".
3. **Invalid card:** red LED, LCD shows attempts left. You get 3 attempts.
4. **After 3 invalid cards:** blue LED, the system waits for a manager card.
5. **Valid manager card:** door unlocks. **Any other card:** key mode (open with a physical key).

## Try it without hardware
Needs Python 3.9+ and nothing else.
```bash
git clone https://github.com/YOUR_USERNAME/rfid-door-unlock.git
cd rfid-door-unlock
python -m rfid_door.main --simulate
```
Type a card ID and press Enter. With the example cards, users are `1001` and `1002`, and the manager is `9001`.

Run the tests:
```bash
python -m unittest -v
```

## Run on a Raspberry Pi
```bash
pip install -r requirements.txt
cp cards.example.json cards.json      # then put your own card IDs in cards.json
python -m rfid_door.main
```
Enable SPI first (`sudo raspi-config`, Interface Options, SPI). Check the pin numbers in
`rfid_door/config.py` against your wiring before powering anything.

## Hardware
Raspberry Pi, RFID-RC522 reader with tags, 16x2 LCD, RGB LED, DC motor with a driver module,
power supply.

## Project structure
```
rfid_door/access_control.py   the access rules (no hardware, fully tested)
rfid_door/access_log.py       SQLite audit trail of every scan
rfid_door/lcd.py              16x2 LCD driver, 4-bit mode
rfid_door/hardware.py         Raspberry Pi layer and a console simulator
rfid_door/config.py           pins and settings
rfid_door/main.py             the program
sqlite_demo/student_db.py     Python + SQLite basics (create, insert, select, update)
tests/                        unit tests
docs/NOTES.md                 what I changed from the original internship code
```

## Skills shown
Python, Raspberry Pi GPIO, RFID (SPI), embedded I/O (LCD, LED, motor driver), SQLite/SQL,
unit testing, separating hardware from logic, Git and GitHub.

## Limitations
- Card IDs can be cloned, so this is a learning project, not a high-security lock.
- No encryption, no web dashboard and no time-based access rules yet. The audit log is
  the only record-keeping feature.
- Not tested on real hardware after the clean-up, so check the wiring and pins first.

## Ideas for next steps
Web page to manage cards and view the log, time-based access rules, a buzzer for
repeated failures, and a camera snapshot on an invalid scan.
