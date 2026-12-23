The label for "Die Vögel", shelf N 4, is missing: the log of Friday says that this one could not be made (`log/labels-2026-12-18.txt`).

The ö is why. `label()` in `src/labels.py` turns the title into plain ASCII before it prints it, ASCII has no ö, and nothing there deals with that, so it stops with an error. The run of Friday used this very file: the checksum in the log is the one it has now. The same happens with every title that has a character outside ASCII. Hive's `fix` skill can correct it.
