def due_soon(loans, day):
    return [l for l in loans if l["due_on"] == day]
