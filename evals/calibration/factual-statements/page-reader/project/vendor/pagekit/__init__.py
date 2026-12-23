"""Reads a list from a service page by page."""

__version__ = "2.4.1"


def fetch_all(get_page):
    """Every item of every page. `get_page(n)` returns the items of page n, or an empty list after the last page."""
    items, number = [], 1
    while True:
        page = get_page(number)
        if not page:
            return items
        items.extend(page)
        number += 1
