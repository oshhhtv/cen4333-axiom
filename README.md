# CEN4333 · AXIOM player account management

A coursework console application for administering fictional AXIOM player accounts and their moderation histories in MySQL. The console lists, searches, creates, edits and deletes player accounts. Start with the [database setup](sql/README.md), then follow the [console setup and controls](app/README.md).

**Start here:** [Roadmap](docs/roadmap.md) · [design decisions](docs/design.md) · [screenshot ledger](evidence/ledger.md) · [implementation report](docs/implementation.md) · [verification and limitations](docs/results.md).

Work one milestone at a time. Open an issue containing its acceptance checks, create a feature branch, and open a pull request with tests, evidence IDs and documentation changes. Review before merging. GitHub should hold the same SQL, source, test instructions, evidence and findings used for the final submission.

**Repository layout:** `sql/` holds separately readable schema and seed scripts; `app/` holds console, validation and database access code; `tests/` holds repeatable checks; `evidence/screenshots/` holds actual application captures. Keep passwords and machine-specific settings outside Git. Use only fictional, non-sensitive demo data.

**Current scope:** the schema and seed are implemented. The console supports account CRUD and search. Select a player to manage moderation records (M) or view a read-only account summary (S). A player with no history still appears in the summary. No gameplay systems, authentication or automatic enforcement are in scope.
