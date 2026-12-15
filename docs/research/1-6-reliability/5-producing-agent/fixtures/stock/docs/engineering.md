# Engineering

- JavaScript (ES modules), Node 22 or later, no runtime dependencies.
- Persistence sits behind repositories. They are in-memory for now.
- Tests use `node:test` and live in `test/`. A test is named after the specification scenario it covers.
- Only `StockService` writes a stock figure.
- Role checks are in `src/roles.js`.
