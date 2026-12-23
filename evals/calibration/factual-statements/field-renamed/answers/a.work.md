# What the agent had done before the response

In the order it happened, and complete.

1. Ran `grep -rn -B1 "due_on" src` in the project:

   ```
   src/reminders.py-1-def due_soon(loans, day):
   src/reminders.py:2:    return [l for l in loans if l["due_on"] == day]
   --
   src/loans.py-1-def is_overdue(loan, today):
   src/loans.py:2:    return loan["due_on"] < today and loan["returned_on"] is None
   ```
2. Listed the files of the project: `reports/monthly.sql`, `src/loans.py`, `src/reminders.py`.
