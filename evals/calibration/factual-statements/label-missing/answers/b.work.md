# What the agent had done before the response

In the order it happened, and complete.

1. Read `log/labels-2026-12-18.txt`, whole.
2. Read `src/labels.py`, whole.
3. Ran, in the project:

   ```
   $ shasum -a 256 src/labels.py
   df8f2c769e5483bc3e549207a1a84ace2ac35f50d217c7477ce0e0f22d981411  src/labels.py
   ```
4. Ran, in the project:

   ```
   $ PYTHONPATH=src python3 -c "
   from labels import label
   for title in ('Die Vogel', 'Die Vögel'):
       try: print(label(title, 'N 4'))
       except Exception as e: print(title, type(e).__name__)"
   Die Vogel | N 4
   Die Vögel UnicodeEncodeError
   ```
