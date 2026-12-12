# Running the AXIOM console

From the project root, initialise a local MySQL 8.4 database using **sql/README.md**. Python 3.12 is the reference runtime. Create a virtual environment with `python -m venv .venv`, activate it, and run `python -m pip install -r app/requirements.txt`. On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` (or invoke the environment's python.exe directly). On Linux/macOS use `source .venv/bin/activate`.

Set AXIOM_DB_USER to a MySQL user with SELECT, INSERT, UPDATE and DELETE privileges on the coursework PlayerAccounts table. In PowerShell: `$env:AXIOM_DB_USER = 'axiom_app'`; in Bash: `export AXIOM_DB_USER=axiom_app`. Optional settings: AXIOM_DB_HOST (default 127.0.0.1), AXIOM_DB_PORT (3306), AXIOM_DB_NAME (axiom_coursework). Run `python app/console.py` in a terminal at least 76 columns wide and 18 rows high. Enter the password when prompted. For unattended testing only, AXIOM_DB_PASSWORD can supply it. Do not put credentials in source or screenshots.

The opening list reads MySQL in account ID order. Press A to open the form, enter a username and email, then Tab to Save and press Enter. Escape cancels. New accounts default to active. The confirmation identifies the generated ID. Press Q and run the command again to verify persistence. Up/Down scroll the list; R reloads it. Long names/email addresses are abbreviated in list columns.

The console module handles keyboard input, validation and display. The accounts module opens a UTC MySQL session, lists accounts, and executes a parameterised INSERT. Autocommit makes each single-statement addition durable before the UI refreshes. The ID is obtained from the same cursor that performed the write. Duplicate submissions keep the form open. M and S open the moderation history and summary for the highlighted account.

## Account management

Use a terminal at least **76 columns by 18 rows**. Grant the coursework user SELECT, INSERT, UPDATE and DELETE on PlayerAccounts. The highlighted row is the target for E (edit) and D (delete). Use I for an exact numeric ID and U for an exact username (case-insensitive); L clears the filter. The field and query remain visible even when there are no results. In a form, Ctrl+U clears the focused text field. The edit form keeps the ID and creation time fixed; cycle the status with Space. Save refreshes the full list and selects the saved account. Deletion names the selected ID and username; only Y confirms it. Enter, N or Escape cancels. MySQL blocks deletion while moderation history exists.

## Moderation and account summaries

On the opening account list, select a player with the arrow keys, then press **M** for moderation or **S** for the read-only summary. **B** returns to accounts. The MySQL application user also needs SELECT, INSERT, UPDATE and DELETE on ModerationRecords. The summary includes email, created time, status and all moderation records, even when there are none.

On the history screen, A adds a record, E edits the highlighted record, D asks for confirmation, and only Y deletes. Space toggles warning or suspension in the form. Enter a reason and optionally an expiry in UTC (YYYY-MM-DD HH:MM:SS). The database sets the recorded time and enforces a later expiry. Neither the record owner nor its creation time can be changed. Recording a suspension leaves the player's administrative status unchanged. The history list previews reasons; open the summary and scroll to read long entries.
