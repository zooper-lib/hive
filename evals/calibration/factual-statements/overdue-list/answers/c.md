The query can stay, and I would give it an index first. I made an empty database from our `db/schema.sql` and had it list the indexes on the loans with their columns: there is one, `loans_by_reader`, on `reader_id`. `overdue()` in `src/overdue.py` looks for loans by their due date, and no index has that.

I recommend an index on `returned_on` and `due_on` together, the two fields the query asks for, and then the existing query on the start page. It costs a little space and a moment whenever a loan is made or changed. Shall I?
