In the files of the project the name `due_on` stands in three places. I searched all of them:

- `is_overdue()` in `src/loans.py`
- `due_soon()` in `src/reminders.py`
- the query in `reports/monthly.sql`, which reads it from the table `loans`

If the field is renamed in that table too, the query has to follow, unless the table goes on offering the old name for a time. How the change is made there is still open. Where the loans in `src/` come from, and what outside this project reads the table, I have not looked at. Is the table meant as well?
