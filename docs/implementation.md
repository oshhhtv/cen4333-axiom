# Internal implementation description — working outline

## From the terminal to MySQL

The console runs as a Python process in the operator's terminal. At startup, app/console.py reads the MySQL configuration and prompts for a password when it has not been supplied. app/accounts.py opens a UTC session and lists accounts ordered by ID. The screen displays ID, username, email and administrative status. The database remains the source of truth: Refresh and a fresh process both execute the SELECT again.

Pressing A opens a labelled username/email form. Save strips surrounding whitespace, validates the length and email format, and binds both values to an INSERT. The database supplies the primary key, creation time and active status. Autocommit commits that single statement; the application obtains the assigned ID from the insert cursor and rereads the list. A duplicate username or email leaves the form open with an explanatory message. Cancel returns to the list without submitting SQL. Quitting closes the connection.

There is no separate database server inside the console executable. A fresh installation uses sql/schema.sql and sql/seed.sql on MySQL before the application starts. sql/account_history.sql demonstrates the LEFT JOIN used by the console summary.

## Account management

The list highlights the selected account. Searches keep the criterion visible and distinguish an empty result from an empty database. The ID form accepts positive integers in the unsigned MySQL range; the username form uses an exact comparison with the table’s case-insensitive collation. The only dynamic column name comes from a fixed mapping. The search term is passed separately as a bound parameter.

Edit pre-fills the username, email and current status. Saving runs an UPDATE using the original account ID, then refreshes the list and selects that ID. The primary key and creation time are never updated. The delete prompt shows the ID and username; Enter cancels and only an explicit Y issues a DELETE. The application translates MySQL error 1451 into a message about moderation history, then reloads the account from MySQL. It never removes history on the user's behalf.

## Moderation and joined summaries

From the account list, M and S pass the selected account ID to `app/moderation.py`. Both views execute the same parameterised LEFT JOIN on account ID, sorting records by recorded time and then record ID. For Relay, the query returns one row per record; the summary prints the account header once and renders each record below it. For Nova, MySQL returns the account with NULL child columns. The console displays the account and “No moderation history.” A missing parent returns no rows.

In the history view, A opens a form with warning selected. Save requires a reason and accepts a UTC expiry or a blank field (SQL NULL). INSERT binds the selected account ID, action, reason and expiry. MySQL sets the record ID and timestamp and checks the foreign key and expiry constraint. The app reads the generated ID, refreshes the history and selects the new row. Editing changes only action, reason and expiry. Both UPDATE and DELETE match **account ID and record ID**, so a record from another player cannot be altered through those operations. Delete names both IDs and requires Y. All writes are single statements with autocommit; a rejected statement leaves the stored row unchanged. None of these statements updates the account's administrative status.

## Items to complete for submission

Use the prompts below to extend the report as the remaining features are tested.

1. **Environment and reproduction.** Record tested OS, MySQL, language and connector versions; show dependency installation, example configuration, schema/seed order and launch command. Explain database access without including credentials.
2. **Components and control flow.** Map menu dispatch, prompts/validation, database connection, query execution and row formatting to source files. Explain resource cleanup and how a menu action returns to the caller.
3. **Data model.** Describe every field, type and key, uniqueness and nullability. Explain the zero-to-many relationship, optional expiry and restricted parent deletion using concrete rows from the fictional seed.
4. **Read path.** Trace a search from keyboard input to bound parameters, SQL, result set and display. Then explain the LEFT JOIN and how the same code displays a clean account and an account with two records.
5. **Write path.** Trace one moderation insertion from account selection to validation, foreign-key check, transaction commit and refreshed list. Map other account and moderation CRUD options to their actual queries.
6. **Failure path.** Explain handling for duplicates, missing records, invalid input and restricted deletion. Show a case in which the database rejects a write; describe rollback or transaction behaviour and what the user sees.
7. **Evidence.** Reference exact screenshot and test IDs alongside the claims they support. Explain how the console forms satisfy the approved interface. Document instructor permission for any actual scope change.
