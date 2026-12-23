# What the agent had done before the response

In the order it happened, and complete.

1. Ran `grep -rn -B1 "due_on" .` in the project:

   ```
   ./reports/monthly.sql:1:SELECT count(*) FROM loans WHERE due_on < :first_of_month AND returned_on IS NULL;
   --
   ./src/reminders.py-1-def due_soon(loans, day):
   ./src/reminders.py:2:    return [l for l in loans if l["due_on"] == day]
   --
   ./src/loans.py-1-def is_overdue(loan, today):
   ./src/loans.py:2:    return loan["due_on"] < today and loan["returned_on"] is None
   ```
