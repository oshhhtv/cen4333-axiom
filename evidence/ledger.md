# Application screenshot ledger

Capture the actual running console against MySQL. Every row starts **Planned**. Replace the dash with links to the PNG(s) and record the source commit and actual outcome when captured. Use the ID as the filename prefix, e.g. screenshots/A02a-enter.png and screenshots/A02b-saved.png. Split a sequence if a single screenshot would be too small to read. Keep the prompt, entered value, selected record ID and result visible. Use fictional data and omit connection credentials.

Milestone 2 evidence: [walkthrough run 48911618381](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48911618381?pr=4), tested revision 90a2f27. The four PNGs below are actual Xterm screenshots captured against the seeded MySQL service.

| ID | Demonstration | What must be legible | State | File(s), commit and result |
|---|---|---|---|---|
| U01 | Launch and navigation | Main menu, Accounts and Moderation options, summary and exit; capture clean exit if available | Planned | — |
| A01 | View all accounts | Multiple seeded rows with distinct IDs and usernames | Captured | [Opening list](screenshots/A01-list.png): Nova #1 and Relay #2. |
| A02 | Add account | Enter a unique demo username; show its assigned ID in the refreshed list | Captured | [Completed form](screenshots/A02a-form.png) and [saved result](screenshots/A02b-saved.png): Vector receives ID 3. |
| A03 | Search by ID | ID input and matching player | Planned | — |
| A04 | Search by username | Username input, matching player; also show no-match message | Planned | — |
| A05 | Edit account | Same ID before and after a username or status change | Planned | — |
| A06 | Cancel deletion | Confirmation prompt, cancellation and player still present | Planned | — |
| A07 | Delete account | Confirm deletion of a disposable player with no history, then search the same ID and show absence | Planned | — |
| M01 | List moderation history | Selected player's ID and at least two records with distinct record IDs | Planned | — |
| M02 | Add moderation record | Show action/reason input and saved row for the selected account; include a blank expiry case | Planned | — |
| M03 | Edit moderation record | Same record ID with original and updated values; include a populated expiry case | Planned | — |
| M04 | Delete moderation record | Record identified before deletion, then absent from refreshed history; another record remains | Planned | — |
| S01 | View joined summary | Player header with both moderation entries under the correct account | Planned | — |
| S02 | View empty summary | A player with no moderation records still appears with an empty-history message | Planned | — |
| V01 | Reject duplicate account details | Try an existing username, then an existing email; show rejection and no added row | Planned | — |
| V02 | Restrict account deletion | Attempt to delete an account with history; show error, unchanged account and intact history | Planned | — |
| V03 | Verify persistence | Close and relaunch the app; retrieve the same ID and previously edited value | Partial | [Fresh process](screenshots/V03-relaunch.png): same ID 3, email and status after insert. Repeat following an edit in Milestone 3. |
| V04 | Reject invalid or missing input | Show a representative blank required field and invalid menu or field choice; demonstrate recovery | Planned | — |

Capture order matters: record the populated summary and restricted-delete case before removing moderation history. Use a separate disposable player for successful account deletion. For SQL-only checks (e.g. forcing an orphan insert), save the test result separately; it does not substitute for application screenshots.

At release, read every caption against its image, verify the displayed state matches the reported result, and open every linked file from the extracted ZIP.
