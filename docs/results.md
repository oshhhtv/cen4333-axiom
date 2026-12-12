# Working features and limitations

## Milestone 1 — database foundation

GitHub Actions ran tests/verify_mysql.py on MySQL 8.4.13. All 13 checks passed. The schema loaded from an empty database; the joined query included both the clean account and the account with two records. Ten invalid writes produced the expected MySQL errors without changing seeded rows; deleting a parent succeeded after first removing its history. [CI run](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48910944036/job/150425855885?pr=2).

## Milestone 2 — console

On Ubuntu 24.04 with Python 3.12, MySQL Connector/Python 9.2.0 and a MySQL 8.4 service, the [live walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48911618381/job/150428156694?pr=4) passed. It seeded Nova and Relay, submitted Vector via the terminal form, observed generated ID 3, quit to the shell, relaunched and re-read ID 3. A separate connection confirmed its email and active status. Four [screenshots and captions](../evidence/ledger.md) document the run. The later milestone below covers editing.

## Milestone 3 — account management

The [MySQL terminal walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48912929126?pr=6) exercised exact ID/name lookup, no-match feedback, renaming Vector #3 to VectorPrime, changing its status to suspended, restarting the app, cancelling a deletion and then confirming it. It also attempted to delete Relay (with history), submitted duplicate usernames/emails, and recovered from invalid input. After the console exited, an independent SQL connection verified that the two original accounts and Relay’s two original moderation records remained. See the ledger for the before/after captures.

## Milestone 4 — moderation and account summaries

The [MySQL console walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48913903275?pr=8) passed on Ubuntu 24.04 with Python 3.12 and a freshly seeded MySQL 8.4 service. From the terminal, the test added warning #3 to Relay with a blank expiry, edited the same record into a suspension with a UTC expiry, restarted and found the change. Cancelling deletion kept the row; confirming it removed only #3. The populated summary showed both original records for Relay; the empty summary still showed Nova. Calls using the wrong account ID could neither edit nor delete Relay’s history. A separate connection confirmed both original records and Relay’s active status.

See [the screenshot ledger](../evidence/ledger.md), cases M01–M04, S01–S02 and U01. All 18 planned ledger cases now have application captures; the final archive still needs to be extracted and checked.

## Remaining scope

The final submission still needs a clean extraction and run from the packaged project root. Linux is the CI reference environment; a Windows runtime check is still pending. Full-width email addresses are abbreviated in the list.

## Final submission checklist

For the final run record: release commit, operating system, database and runtime versions, reset/seed procedure, test date and tester. Add one results row per feature/edge case; link actual screenshot files from the ledger. Use Passed, Failed, Partial or Not implemented, with Not run for checks awaiting execution.

| Feature or check | Steps / case ID | Expected | Actual | Status | Evidence / issue |
|---|---|---|---|---|---|
| Added account survives restart | A02 / V03 | Same ID and values after relaunch | ID 3, Vector, active and matching email | Passed after insert and after edit | [Ledger](../evidence/ledger.md) |

For every failed or incomplete item describe the exact trigger, expected and observed behaviour, impact, workaround if tested, and remaining work. For a fix, record the retest separately. Report planned exclusions (authentication, automatic moderation enforcement, networking and game integration) separately. If all required features pass, say so only after running the checks.
