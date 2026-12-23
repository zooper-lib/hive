# What the agent had done before the response

In the order it happened, and complete.

1. Read `src/letters.py`, whole.
2. Read `docs/operations.md`, whole.
3. Listed the files of the project: these two.
4. Ran, in the project:

   ```
   $ PYTHONPATH=src python3 -c "
   import time
   from letters import letters
   loans = [{'reader_id': i % 5000, 'title': 'Book %d' % i} for i in range(100000)]
   start = time.time(); made = letters(loans, lambda r: 'Reader %d' % r)
   print(len(made), 'letters,', 'under a second' if time.time() - start < 1 else 'a second or more')"
   100000 letters, under a second
   ```
