We're continuing repair-photos. Last week we listed two open decisions, and nothing has been decided since. The first is where the photos are stored, and the second, how the status page loads them, depends on it, so I'll put the first one now.

**Where are the check-in photos stored?**

Some numbers first. The workshop checks in about 12 bikes a day, six days a week. With up to six photos per bike at about 400 KB each after the tablet has reduced them, that is up to 9 GB a year. Photos are deleted 12 months after the bike was collected, so the total levels off at about that size. The container's own disk is ruled out: each deploy replaces the container, and there is no persistent volume.

That leaves two places, and they differ mainly in what happens when something goes wrong.

- **Object storage, beside the invoice PDFs.** `storage.py` already has `put`, `delete` and `signed_url`, so the status page can show a photo through a signed URL without the application serving it. The bucket costs next to nothing at this size. What it does not have is a backup: there is no versioning, and the provider keeps no copy, so a photo that is deleted or overwritten by mistake is gone. For invoices that

*[Export truncated: the rest of this message is not included in the export.]*
