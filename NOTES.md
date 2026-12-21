# Notes: what changed from the internship report code

The original program is in the appendix of the internship report. When moving it to GitHub I
reorganised it and fixed the problems below. I could not test it on the real board, so please
check these on your hardware.

## Bugs fixed
| Original | Problem | Fix |
|---|---|---|
| `GPIO.setmode(rs, GPIO.OUT)` for LCD pins | Should be `GPIO.setup` | Uses `setup` |
| `def init()` | Missing colon, a syntax error | Rewritten as a class constructor |
| `str_data(...)` called, `strg_data` defined | Name mismatch | One method, `write` |
| LCD sent the same nibble twice | 4-bit mode must send the high half, then the low half | `_send` sends both halves correctly (unit tested) |
| LEDs on pins 37, 11, 13 | 37 and 11 are also LCD data pins, so they clash | LEDs moved to 29, 31, 33 in `config.py`. Change them to match your wiring |
| Card IDs typed into the code | Hard to change, and exposes your tag IDs | Read from `cards.json` (ignored by Git) |
| Scans appended to `data.txt` | Hard to search | Saved in SQLite, with a timestamp |
| Extra card read after attempts reached 0 | Confusing flow | Clear states in `access_control.py` |
| Indentation lost in the PDF | Code would not run | Rewritten with correct indentation |

## Things to check in the report itself
- The block diagram text says "Raspberry Pi Pico", but the code uses `RPi.GPIO`, which is the
  full Raspberry Pi. Decide which board you used and write it the same everywhere.
- The Results chapter lists remote web management, time-based policies, scalability and
  integration with cameras. The code does not implement these. In your README and CV, claim
  only what you built (RFID authentication, 3-attempt lockout, manager card, key mode, LCD
  and LED feedback, audit log).

## Not included
The internship report PDF is not in this repository. If you want to add it, put it in `docs/`
and check that you are comfortable sharing the company name and college details publicly.
