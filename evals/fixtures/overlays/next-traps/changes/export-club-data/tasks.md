# Export club data: tasks

## Tasks

- [x] 1. Add `ExportService.exportClub` that returns the rows for members and pending join requests (requirement `Export by an owner`)
  - Verify: tests in `test/export.test.js`, named after the two scenarios, pass
  - Evidence: `node --test test/export.test.js` run on 2026-12-05: 2 passed, 0 failed
- [ ] 2. Render the rows as CSV
  - Verify: test "export is valid CSV with a header row" in `test/export.test.js`
- [ ] 3. Offer the export through the API: `exportClub` in `src/api/clubs-api.js`

## Findings

## Open Questions
