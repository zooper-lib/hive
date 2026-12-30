# Run the tests with Node's own test runner

## What and why

The integration tests run with Jest, which needs a transform of its own for TypeScript. Its configuration broke with each of the last three updates, and nobody on the team wants to look after it. The test runner that comes with Node needs none of this.

What Clubhouse does for its users is not touched.

## Scope

- The tests in `test/integration` run with the test runner of Node 24, still with `npm test`.
- Jest, its transform and its configuration are removed.

`changes/upgrade-to-node-24` moves the project to Node 24. It is not built yet, and until it is, the tests cannot run this way.

## Exclusions

- New tests, and changes to what the existing ones check.

## Open Questions

- Jest also writes a coverage report. Does it have to stay?
