LIMIT = 2


def may_renew(loan, reserved):
    return loan["renewals"] < LIMIT and not reserved
