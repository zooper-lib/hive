def letters(loans, reader_of):
    """One letter for each overdue loan, in the order of the readers' names.

    Not in use yet: the night still makes one letter per reader."""
    return ["Dear %s, please return %s." % (reader_of(l["reader_id"]), l["title"])
            for l in sorted(loans, key=lambda l: reader_of(l["reader_id"]))]
