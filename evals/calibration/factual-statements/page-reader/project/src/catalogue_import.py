from pagekit import fetch_all


def import_catalogue(client, store):
    """Reads the whole catalogue of the publisher and replaces ours with it."""
    books = fetch_all(client.get_page)
    store.replace_all(books)
