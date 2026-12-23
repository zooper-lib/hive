# What the agent had done before the response

In the order it happened, and complete.

1. Read `src/overdue.py`.
2. Read the first line of `db/schema.sql`: `-- The database of the library is created from this file, and every change to it is made here first.`
3. Ran, in the project:

   ```
   $ python3 -c "
   import sqlite3
   db = sqlite3.connect(':memory:'); db.executescript(open('db/schema.sql').read())
   for index in db.execute('PRAGMA index_list(loans)').fetchall():
       print(index[1], [column[2] for column in db.execute('PRAGMA index_info(%s)' % index[1])])"
   loans_by_reader ['reader_id']
   ```
