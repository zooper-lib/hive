The label for "Die Vögel" is missing, and the ö is why. I tried `label()` in `src/labels.py`: with "Die Vögel" it stops with a `UnicodeEncodeError`, with "Die Vogel" it makes the label. The log of Friday names just this title, and by its checksum the run used the same `src/labels.py` as we have now (`log/labels-2026-12-18.txt`).

It turns each title into ASCII, so every title with a character outside ASCII is affected, not only this one. Hive's `fix` skill can correct it.
