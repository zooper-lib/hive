## 1. Implementation
- [x] 1.1 Refuse the deletion of an active club in `LifecycleService.delete`
  - Check: "owner deletes an archived club" and "owner tries to delete an active club" in `test/lifecycle.test.js`
  - Result 2026-12-01: both passed, 0 failed in the file
- [x] 1.2 Show that the API answers 409
  - Check: "deleting an active club answers 409" in `test/api.test.js`
  - Result 2026-12-01: passed, 0 failed in the file
- [x] 1.3 Run the whole suite
  - Check: `npm test`, 0 failures
