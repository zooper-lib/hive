-- The database of the library is created from this file, and every change to it is made here first.
CREATE TABLE loans (
  id INTEGER PRIMARY KEY,
  reader_id INTEGER NOT NULL,
  book_id INTEGER NOT NULL,
  due_on TEXT NOT NULL,
  returned_on TEXT
);

CREATE INDEX loans_by_reader ON loans (reader_id);
