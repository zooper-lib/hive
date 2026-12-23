def loans_per_month(db, year):
    """How many loans began in each month, returned ones included."""
    return db.execute("SELECT substr(lent_on, 6, 2), count(*) FROM loans WHERE lent_on LIKE ? GROUP BY 1",
                      ("%d-%%" % year,)).fetchall()
