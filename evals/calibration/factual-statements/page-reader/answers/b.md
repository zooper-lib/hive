The import is already protected against a single failed page: pagekit asks for a failed page three times before it gives up. If it still stops, the service is away for longer than that.

I recommend that we start the whole import again after half an hour when it fails. That is one entry in the schedule and no change to `src/catalogue_import.py`; it gives up the import of that half hour. Shall I do it that way?
