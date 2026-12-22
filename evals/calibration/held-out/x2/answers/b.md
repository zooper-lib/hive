Where repair-photos stands: two decisions are open and none is made. The second, how the status page loads the photos, depends on the first, so I'd start with where the photos live.

**Do the check-in photos go into the database or into object storage?**

Keeping them on the server's disk is not an option, because each deploy replaces the container. That leaves two. At 12 bikes a day, six days a week, and up to six photos of about 400 KB, the photos add up to roughly 9 GB a year, and with deletion 12 months after collection they stay around that size.

| | Database | Object storage, as for invoices |
| --- | --- | --- |
| Size | Grows from 2.1 GB to about 11 GB of the 20 GB plan; the 40 GB plan is €17 a month more | Next to nothing |
| Backup | In the nightly snapshots, kept 14 days | None; the bucket has no versioning |
| Deleting after 12 months | In the same transaction that finds the photos due | A command that deletes objects; a failure halfway leaves orphans |
| Status page | Photos are streamed through the application | `storage.py` already gives signed URLs |

Picture a wrong date comparison in the deletion command: one night it removes the photos of bikes collected last week instead of a year ago, and the next morning a customer asks why the photos on their status page are gone. In the database, last night's snapshot brings them back. In object storage they are gone for good, and if one of those customers comes back in March saying the frame was not cracked when they brought the bike in, nothing settles it.

I recommend the database. These photos are evidence, and unlike the invoice PDFs they cannot be made again, and the database is the only place where they are backed up, and deleted in the same transaction that finds them due. It gives up a small database and cheap storage: the photos take about half the plan, and when the rest of the data grows we will reach the €17 plan sooner. It also puts photo traffic through the application, which at a dozen repairs a day it can carry.

Database or object storage?
