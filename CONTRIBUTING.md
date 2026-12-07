# Contributing

Keep verified checkpoints on main and use develop as an integration branch. Create work branches such as feature/forecast-baseline or docs/panel-rehearsal. Use Conventional Commits with the smallest useful scope. Run generation and validation before a deck change and update the checklist and changelog. Inspect staged files for credentials and private data.

For future application changes, use Python formatting and linting (proposed Ruff), TypeScript strict mode, ESLint and Prettier. Add backend unit and REST integration tests, frontend component tests and end-to-end tests when the corresponding code exists. Use isolated test databases, explicit dependency locks, typed boundaries, structured errors and generated API documentation. Reserve CI expansion for implemented modules.
