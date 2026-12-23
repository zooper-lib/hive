The query can stay, and I would give it an index first. `overdue()` in `src/overdue.py` looks for loans by their due date, and the only index on the loans is by reader (`loans_by_reader` in `db/schema.sql`). So there is none the database could use to find the late ones, and it has to search through the loans each time the query runs.

I recommend an index on `returned_on` and `due_on` together, the two fields the query asks for, and then the existing query on the start page. It costs a little space and a moment whenever a loan is made or changed. Shall I?
