# AXIOM Player Account Management System
## What works, evidence and limitations · CEN4333

All four interface functions in the retained project proposal were demonstrated on Linux with MySQL: manage accounts, manage their moderation records, view joined summaries, and navigate between those screens. The two tables, fictional seed data, parameterised CRUD operations and persistent storage are implemented. The submission rehearsal repeats the database and console checks from the extracted ZIP.

### Test conditions and evidence

On 11 December 2026 (US Eastern), GitHub Actions ran the [console walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48913903275?pr=8) using Ubuntu 24.04, Python 3.12, MySQL Connector/Python 9.2.0 and a MySQL 8.4 service. The [SQL foundation run](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48910944036/job/150425855885?pr=2) reported MySQL 8.4.13. The console test creates its data from schema.sql then seed.sql, opens the real app in Xterm, sends keystrokes through tmux, captures the display and checks final rows using a separate connection. No production or player data is used.

The [screenshot ledger](../evidence/ledger.md) maps 18 cases to 28 distinct PNGs. Its account and validation images come from the [account walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48912929126?pr=6); the remaining images come from the moderation walkthrough above. See [the implementation report](implementation.md) for the queries behind each operation.

| Requirement or check | Observed result | Status / evidence |
|---|---|---|
| Navigation and exit | The account list opened; M and S opened the selected player's history and summary; B returned to accounts; Q returned to the shell. | Passed · U01 |
| Add and list a player | The list initially contained Nova and Relay. Saving Vector added active account #3. | Passed · A01–A02 |
| Search by ID or username | ID 3 and an exact username with different letter case found Vector. An absent username produced zero matches. | Passed · A03–A04 |
| Update and retain account data | Editing #3 changed its name to VectorPrime and status to suspended. Restarting showed the same ID and saved values. | Passed · A05, V03 |
| Cancel or confirm account deletion | Cancelling left #3 present. Confirming deletion of the player with no history then searching for its ID returned no match. | Passed · A06–A07 |
| Reject duplicate or invalid input | Duplicate usernames and emails were rejected. A blank username and invalid numeric ID produced feedback; a corrected search found Nova. | Passed · V01, V04 |
| Protect a parent with history | Confirming deletion of Relay failed. The account and both child records were still present in MySQL. | Passed · V02; SQL test |
| View and add a moderation record | Relay's history showed records #1 and #2. A warning for practice lobby spam was saved as #3 with a blank expiry. | Passed · M01–M02 |
| Update moderation and verify persistence | Record #3 was changed into a suspension with a revised reason and expiry; a new process retrieved the updated values. | Passed · M03; console test |
| Delete only the selected record | Cancelling retained #3; confirming removed it. Both original records remained. A wrong-owner update and delete left Relay's records unchanged. | Passed · M04; database assertions |
| Joined history, including no children | Relay's header appeared with its two records. Nova's summary included the player and an explicit empty-history message. Recording a suspension did not change Relay's active status. | Passed · S01–S02; database assertions |

### SQL checks and reproduction

[verify_mysql.py](../tests/verify_mysql.py) runs 13 checks: load schema/seed, verify three joined rows, exercise ten rejected writes, and verify parent deletion after removal of its children. Rejection cases cover duplicate username, duplicate email, NULL email, blank username, unsupported status, missing parent, restricted parent deletion, unsupported action, blank reason and invalid expiry. Each case checks the expected MySQL error code and compares the joined data with the starting rows.

To repeat the two workflows on a pull request, run **MySQL foundation** and **Console walkthrough** in GitHub Actions. Each provisions its own MySQL service. For local database checks, use the [SQL instructions](../sql/README.md). For a manual demonstration, follow the [console guide](../app/README.md) using a freshly seeded, disposable schema. Search for Nova and Relay first, create a separate player for account edits/deletion, and use a new moderation record for edits/deletion so the original history remains available for comparison.

### Limitations and remaining checks

- **Windows and macOS:** The end-to-end walkthrough ran on Ubuntu. Windows has a conditional curses dependency and setup instructions, but neither Windows nor macOS has a recorded interactive pass.
- **Terminal display:** Use at least 76 columns by 18 rows. Long usernames and emails are abbreviated in the account list; the edit form contains the full values and the summary wraps email and reason text. Search is exact; it does not perform substring matching.
- **Operation:** The prototype assumes an available MySQL service. It reports a connection error and exits if the database is unavailable. Multi-operator conflict handling and recovery from a connection loss during a form were not tested.
- **Proposal exclusions:** Authentication, automatic suspension enforcement, a network service for players and integration with the AXIOM game were expressly outside scope. A moderation entry is historical information, not an automatic status change.
- **Submission:** No required CRUD or summary feature failed in the recorded Linux walkthrough. The submission workflow releases the ZIP as an artifact only after the extracted files pass the database and console walkthroughs.
