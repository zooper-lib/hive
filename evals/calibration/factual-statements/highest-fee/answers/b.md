At most 10 euros for a book. The city council decided it on 11 March 2025, with 0.20 euros for each day (`docs/council-2025-03-11.md`, item 4).

The 34 euros come from the software: `late_fee()` in `src/fees.py` counts every day and knows no maximum. So the reader was charged 24 euros too much, and the calculation has to be corrected. Hive's `fix` skill is for that.
