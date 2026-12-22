Picking up repair-photos: nothing is decided yet. Two decisions are open, and how the status page loads the photos depends on where they are stored, so that comes first.

**Where are the photos stored: in the database, or in object storage beside the invoice PDFs?**

At about 12 bikes a day, six days a week, with up to six photos of about 400 KB each, that is up to 9 GB a year. Since photos are deleted 12 months after collection, it levels off around there. The container's disk is no option: every deploy replaces it.

- **Object storage.** `storage.py` already does what we need: `put`, `delete`, and `signed_url` for the status page, the one customers get a link to by SMS at check-in. Storage costs next to nothing, and the database stays at its current size. Deleting after 12 months needs a command that removes the objects of collected repairs; if it fails halfway, objects stay behind that no repair points to, so it has to be safe to run again.
- **Database.** The photos are part of the nightly snapshots, kept 14 days, and a repair's photos are deleted in the same transaction that finds them due. The database grows from 2.1 GB to around 11 GB, more than half of the 20 GB plan; the next plan costs €17 a month more. Every photo on the status page is streamed through the application.

Tilda (Tester): the bucket has no backup and no versioning, and unlike an invoice a photo cannot be made again. A photo lost to a bug in the deletion command is lost for good, and it is the one thing that would settle a dispute about a scratch. That makes the missing backup weigh more here than it did for invoices.

I recommend object storage. It is how the project already keeps files, the size stays out of the database, and the deletion command is small and can be tested against a repair that is not collected yet. It gives up the backup: a photo deleted by mistake cannot be recovered.

Which should it be?
