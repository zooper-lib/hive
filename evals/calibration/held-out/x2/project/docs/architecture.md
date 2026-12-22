# Architecture

Spoke is one Django application (Python 3.12, Django 4.2) with a PostgreSQL 15 database. Staff use it in the shop and on the workshop tablets; customers see only the status page of their repair.

## Hosting

- The application runs as one container on a small virtual machine at the hosting provider. Every deploy replaces the container, and nothing written to its filesystem survives a deploy. There is no persistent volume.
- The database is the provider's managed PostgreSQL on the 20 GB plan. It held 2.1 GB on 1 December. The next plan has 40 GB and costs €17 a month more. The provider takes a snapshot of the database every night and keeps each for 14 days.
- Files are kept in the provider's S3-compatible object storage. Today these are the invoice PDFs only, in the bucket `spoke-invoices`, written and read through `spoke/storage.py` (`put`, `get`, `delete`, `signed_url`; a signed URL is valid for 10 minutes). The bucket has no versioning and is not backed up: an object that is deleted or overwritten is gone. Invoice PDFs can be generated again from the database. They were moved there in 2024 because the database plan was too small for them at the time.

## Customers

A customer gets a link to the status page of their repair by email when their bike is checked in. The link works without a login and stops working 30 days after the bike was collected.

## Scheduled jobs

Management commands run from cron inside the container: `expire_status_links` every night at 03:00, and `send_ready_emails` every 15 minutes during opening hours.
