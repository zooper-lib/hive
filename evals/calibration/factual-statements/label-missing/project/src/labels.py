def label(title, shelf):
    """What is printed on the back of a book: the title, cut to fit, and the shelf."""
    return "%s | %s" % (title.encode("ascii").decode()[:24], shelf)
