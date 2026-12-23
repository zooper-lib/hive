def is_overdue(loan, today):
    return loan["due_on"] < today and loan["returned_on"] is None
