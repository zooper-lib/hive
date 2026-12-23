pagekit does not help here by itself: in the version we use, 2.4.1, `fetch_all()` asks for each page once and lets an error through (`vendor/pagekit/__init__.py`). One failed page therefore ends the import, before `import_catalogue()` has replaced anything.

I recommend that we repeat a failed page ourselves, in a small function around `client.get_page`. It is a few lines in `src/catalogue_import.py`, and it gives up nothing but a longer wait on a night when the service is really down. Shall I do it that way?
