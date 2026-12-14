# Door check-in: design

## Decisions

### Outstanding check-ins are kept in SQLite on the phone

One table, one row per check-in that the service has not confirmed yet. A row is deleted when the service has answered. SQLite survives a restart of the phone and needs no schema migration for a single table; files would need their own handling of partial writes.

### One endpoint takes check-ins in batches

`POST /clubs/:id/check-ins` takes a list. A check-in carries an id made on the phone, so that a batch sent twice records nothing twice. The role check sits in a new `CheckInService`, as `docs/engineering.md` requires for services.

### Check-ins get a repository of their own

`CheckInRepository`, in memory like the others.

## Open Questions

None
