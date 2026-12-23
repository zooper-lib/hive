def overdue(db, today):
    """The loans that should have been returned before today."""
    return db.execute("SELECT * FROM loans WHERE due_on < ? AND returned_on IS NULL", (today,)).fetchall()
