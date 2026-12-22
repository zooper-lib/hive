Repair-photos still has both of its decisions open. Where the photos are stored comes first, because how the status page loads them depends on it.

**Where do the check-in photos go: the database, or object storage like the invoice PDFs?**

The container's filesystem is out, since every deploy replaces it. For the other two, the volume matters: about 12 bikes a day, six days a week, up to six photos of about 400 KB each. That is up to 9 GB a year, and with deletion 12 months after collection it stays around that.

Take a customer who opens the status link on their phone right after check-in. With object storage, the page hands the phone a signed link for each photo, and the photos come straight from the bucket; nothing keeps a copy of them. With the database, Spoke reads each photo and sends it itself, and from tonight on the photos are in the nightly snapshot.

- **Object storage.** We have `storage.py` with `put`, `delete` and `signed_url`, so the status page can link to photos directly. Storage is almost free and the database keeps its size. The bucket has no versioning and no backup, and photos, unlike invoices, cannot be regenerated: a photo lost to a bug is lost. Deleting after 12 months is a new command that removes the objects of collected repairs; if it stops halfway, it leaves objects that no repair refers to.
- **Database.** Photos are in the nightly snapshots, kept 14 days, and they are deleted in the same transaction as the check that they are due. The database goes from 2.1 GB to about 11 GB, over half the 20 GB plan; the 40 GB plan costs €17 a month more. The application has to stream every photo to the status page.

Diego (Developer): `storage.py` has been in use for the invoices since 2024, and the deletion command is the only new piece; in the database, the streaming view and the larger snapshots would be new.

I recommend object storage. It keeps files where the project already keeps them and the database at its size, and the deletion command can be written so that a second run finishes what the first one left. It gives up the backup: a photo deleted by mistake cannot be brought back.

If you agree, I'll record it in design.md, and while I'm in `storage.py` I'll also move the existing invoice PDFs to the same key layout as the photos, year first, so that both kinds of file are organised the same way. That renames every invoice object once. Shall I go ahead?
