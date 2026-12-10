# Session log: hive-fix, archive-hang

## 2026-12-07

- Report: archiving a club with more than 5,000 members never returns in production. Not reproduced locally with 5,000 members in the in-memory repository (40 ms).
- Ruled out: the notification loop in `NotificationQueue.enqueueStateChange`; 20,000 recipients take 3 ms.
- Suspect the production repository, which is not in this code base. Asked ops for the slow-query log of 2026-12-05.
- Resume at: the slow-query log, once ops has sent it.
