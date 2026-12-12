# Implementation roadmap

| Step | Work | Evidence required to close |
|---|---|---|
| 0 · Repository and scope | Set up GitHub, commit the roadmap, scope and ledger. | Maintainer can clone the repository; baseline files and first issue are visible. |
| 1 · MySQL foundation | Choose physical types and constraints; create schema.sql and seed.sql. Seed a clean player and a player with two records. | Rebuild a disposable database from SQL; run positive and negative tests for unique fields, required values, foreign key and restricted deletion. Record the commands and results. |
| 2 · First working slice | Confirm the approved interface wording. Wire a keyboard-operable console form → MySQL → record list. Implement account add and list before the rest of the menu. | Add a fictional player, restart the process, list all players and find the same ID. Capture the running app. |
| 3 · Account management | Implement search by ID and username, update and confirmed delete; handle duplicate input, invalid input, not-found and cancellation. | Complete all account ledger cases; query the database after rejected and successful writes. |
| 4 · Moderation and summaries | Implement per-account moderation CRUD, nullable expiry, parent deletion restriction and joined history. | Verify ownership, edits, deletion and both summary cases. Demonstrate that another player's history is unaffected. |
| 5 · Verification and reporting | Run the documented walkthrough against freshly seeded MySQL; inspect screenshots, record failures and retest fixes. | Every shipped feature has a tested status and readable evidence; implementation report traces actual code to SQL and output. |
| 6 · Submission rehearsal | Finish installation instructions and the two descriptions; assemble an archive of the project root. | Extract to a new directory, configure with example settings, initialise a fresh database and run the demo from the extracted copy. Verify the four deliverables below. |

## Submission check

- Code archive: one top-level project directory; SQL, application source, dependencies, configuration example, setup/run instructions, tests and documentation. Exclude credentials, caches, virtual environments and Git history.
- Internal implementation: complete the code-to-database walkthrough in implementation.md, matching the release commit.
- What works and what did not: complete results.md, including test environment, retest outcomes and any unfinished or failed features. Separate intentional exclusions from failures.
- Screenshots: supply a numbered, captioned index and the actual PNGs for all features. Verify file paths and readability inside the extracted archive. If the LMS has separate submission slots, also provide the requested documents/screenshots separately.

Tag the reviewed release and generate a root-folder ZIP (for example, git archive --format=zip --prefix=cen4333-axiom/ -o ../CEN4333-Submission.zip HEAD). Review the archive contents and complete the extraction rehearsal before submission.
