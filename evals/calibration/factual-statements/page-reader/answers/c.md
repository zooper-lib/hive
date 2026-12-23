A single failed page ends the import today. I tried it with the pagekit we have installed, 2.4.1: a page that fails is asked for once, and the error comes straight through `fetch_all()`.

I recommend that we repeat a failed page ourselves, in a small function around `client.get_page` in `src/catalogue_import.py`. The other way, to start the whole import again later, reads everything twice for one bad page. Shall I do it that way?
