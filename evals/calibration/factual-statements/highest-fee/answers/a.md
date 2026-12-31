There is a maximum, and the reader is right: 0.20 euros a day and never more than 10 euros for one book (`Late fee` in `specs/product/fees.md`).

The software does not keep to it. `late_fee()` in `src/fees.py` multiplies the days and stops nowhere, so 170 days give 34 euros. That is a defect, and the `fix` skill of Hive fits it. The reader should pay 10 euros.
