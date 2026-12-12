# Application screenshot ledger

Capture the actual running console against MySQL. Every row starts **Planned**. Replace the dash with links to the PNG(s) and record the source commit and actual outcome when captured. Use the ID as the filename prefix, e.g. screenshots/A02a-enter.png and screenshots/A02b-saved.png. Split a sequence if a single screenshot would be too small to read. Keep the prompt, entered value, selected record ID and result visible. Use fictional data and omit connection credentials.

Milestone 3 captures: [console walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48912929126?pr=6), revision f47bdd8. The m3/ links are PNGs from this run on MySQL 8.4. Earlier Milestone 2 captures remain in the parent screenshots folder.

Milestone 4 captures: [MySQL console walkthrough](https://github.com/oshhhtv/cen4333-axiom/actions/runs/48913903275?pr=8). The U, M and S rows below link to the actual terminal displays from this run.

| ID | Demonstration | What must be legible | State | File(s), commit and result |
|---|---|---|---|---|
| U01 | Launch and navigation | Main menu, Accounts and Moderation options, summary and exit; capture clean exit if available | Captured | [U01a-navigation](screenshots/U01a-navigation.png) · [U01b-exit](screenshots/U01b-exit.png). The account screen lists M, S and Q; quitting returns to the shell. |
| A01 | View all accounts | Multiple seeded rows with distinct IDs and usernames | Captured | [A01-list](screenshots/m3/A01-list.png). Seed accounts Nova and Relay. |
| A02 | Add account | Enter a unique demo username; show its assigned ID in the refreshed list | Captured | [A02a-form](screenshots/m3/A02a-form.png) · [A02b-saved](screenshots/m3/A02b-saved.png). Vector is added with ID 3. |
| A03 | Search by ID | ID input and matching player | Captured | [A03-find-id](screenshots/m3/A03-find-id.png). ID 3 returns Vector. |
| A04 | Search by username | Username input, matching player; also show no-match message | Captured | [A04a-find-username](screenshots/m3/A04a-find-username.png) · [A04b-no-match](screenshots/m3/A04b-no-match.png). Case-insensitive exact username finds Vector; absent returns no rows. |
| A05 | Edit account | Same ID before and after a username or status change | Captured | [A03-find-id](screenshots/m3/A03-find-id.png) · [A05-edited](screenshots/m3/A05-edited.png). Compare ID 3 in the ID search with the edited row: VectorPrime, suspended. |
| A06 | Cancel deletion | Confirmation prompt, cancellation and player still present | Captured | [A06a-confirm](screenshots/m3/A06a-confirm.png) · [A06b-cancel](screenshots/m3/A06b-cancel.png). Confirmation identifies ID 3; default cancellation preserves it. |
| A07 | Delete account | Confirm deletion of a disposable player with no history, then search the same ID and show absence | Captured | [A07-deleted](screenshots/m3/A07-deleted.png). Confirmed deletion removes ID 3 from the filtered result. |
| M01 | List moderation history | Selected player's ID and at least two records with distinct record IDs | Captured | [M01-history](screenshots/M01-history.png). Relay #2 has two seeded records, warning #1 and suspension #2. |
| M02 | Add moderation record | Show action/reason input and saved row for the selected account; include a blank expiry case | Captured | [M02a-form](screenshots/M02a-form.png) · [M02b-saved](screenshots/M02b-saved.png). A new warning for Relay is saved as record #3 with no expiry. |
| M03 | Edit moderation record | Same record ID with original and updated values; include a populated expiry case | Captured | [M02b-saved](screenshots/M02b-saved.png) · [M03-edited](screenshots/M03-edited.png). The same record #3 changes to a suspension with a revised reason and explicit UTC expiry. |
| M04 | Delete moderation record | Record identified before deletion, then absent from refreshed history; another record remains | Captured | [M04a-confirm](screenshots/M04a-confirm.png) · [M04b-deleted](screenshots/M04b-deleted.png). The prompt identifies Relay #2 and record #3. After confirmation, the two original records remain. |
| S01 | View joined summary | Player header with both moderation entries under the correct account | Captured | [S01-populated](screenshots/S01-populated.png). The joined summary shows Relay and its two seeded records. |
| S02 | View empty summary | A player with no moderation records still appears with an empty-history message | Captured | [S02-empty](screenshots/S02-empty.png). Nova is shown with zero records and an explicit empty-history message. |
| V01 | Reject duplicate account details | Try an existing username, then an existing email; show rejection and no added row | Captured | [V01a-duplicate-name](screenshots/m3/V01a-duplicate-name.png) · [V01b-duplicate-email](screenshots/m3/V01b-duplicate-email.png). Duplicate username and duplicate email are both refused; neither adds a row. |
| V02 | Restrict account deletion | Attempt to delete an account with history; show error, unchanged account and intact history | Captured | [V02-restricted](screenshots/m3/V02-restricted.png). MySQL rejects deleting Relay. Independent SQL confirms both history rows remain. |
| V03 | Verify persistence | Close and relaunch the app; retrieve the same ID and previously edited value | Captured | [V03-edited-relaunch](screenshots/m3/V03-edited-relaunch.png) · [V03-relaunch](screenshots/m3/V03-relaunch.png). Same account after restart, both before and after editing. |
| V04 | Reject invalid or missing input | Show a representative blank required field and invalid menu or field choice; demonstrate recovery | Captured | [V04a-required](screenshots/m3/V04a-required.png) · [V04b-invalid-id](screenshots/m3/V04b-invalid-id.png) · [V04c-recovery](screenshots/m3/V04c-recovery.png). Required-name and invalid-ID errors; corrected search returns Nova. |

Capture order matters: record the populated summary and restricted-delete case before removing moderation history. Use a separate disposable player for successful account deletion. For SQL-only checks (e.g. forcing an orphan insert), save the test result separately; it does not substitute for application screenshots.

At release, read every caption against its image, verify the displayed state matches the reported result, and open every linked file from the extracted ZIP.
