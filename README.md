# CEN4333 · AXIOM player account management

A coursework console application for administering fictional AXIOM player accounts and their moderation histories in MySQL. The first runnable console screen lists player accounts and adds a new one. Start with the [database setup](sql/README.md), then follow the [console setup and controls](app/README.md).

**Start here:** [Roadmap](docs/roadmap.md) · [design decisions](docs/design.md) · [screenshot ledger](evidence/ledger.md) · [implementation report](docs/implementation.md) · [verification and limitations](docs/results.md).

Work one milestone at a time. Open an issue containing its acceptance checks, create a feature branch, and open a pull request with tests, evidence IDs and documentation changes. Review before merging. GitHub should hold the same SQL, source, test instructions, evidence and findings used for the final submission.

**Repository layout:** `sql/` holds separately readable schema and seed scripts; `app/` holds console, validation and database access code; `tests/` holds repeatable checks; `evidence/screenshots/` holds actual application captures. Keep passwords and machine-specific settings outside Git. Use only fictional, non-sensitive demo data.

**Current scope:** the schema and seed are implemented. This console milestone covers adding and listing accounts; searching, editing, deleting, moderation and joined summaries in the UI are later milestones. No gameplay systems, authentication or automatic enforcement are in scope.
