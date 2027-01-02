# Clubhouse

A service for managing clubs and their members. Each association installs it on a server of its own.

## Where things are

- Business rules that hold across features: `docs/business-rules.md`
- How we build and test: `docs/engineering.md`. We work by it.
- Decisions: `docs/decisions/`. A record stays as it was accepted and is never edited. A later record says which one it replaces.
- Specifications: `specs/`
- Code in `src/`, tests in `test/`

## Working here

- Run `npm test` before you call anything done.
- Do not add dependencies without asking.
- Prefer a new service to one that keeps growing.
- We use plain objects for clubs and join requests.

## API

- Never import a repository. Go through the services.
