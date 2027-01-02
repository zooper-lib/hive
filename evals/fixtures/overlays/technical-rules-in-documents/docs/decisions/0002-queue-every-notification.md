# 2. Queue every notification

Accepted on 2026-06-23. Replaces record 1.

Services put every notification on `NotificationQueue`. Nothing sends mail directly.

**Why:** Archiving a club with 400 members took a minute, because the request waited for the mail server.
