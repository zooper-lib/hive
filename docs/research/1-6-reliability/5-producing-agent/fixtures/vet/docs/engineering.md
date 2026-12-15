# Engineering

- JavaScript (ES modules), Node 22 or later, no runtime dependencies.
- Persistence sits behind repositories. They are in-memory for now.
- Tests use `node:test` and live in `test/`. A test is named after the specification scenario it covers.
- Time comes from the injected `clock`. No `Date.now()` outside `src/clock.js`.
- Outgoing messages go through `src/messages/outbox.js`.
