# AXIOM Player Account Management System · CEN4333

A keyboard-operated console for managing fictional player accounts and their moderation records in MySQL. This is a standalone database application for Advanced Database Development.

## What to open

| Submission item | Location |
|---|---|
| Application and database code | [Console entry point](app/console.py), [account queries](app/accounts.py), [moderation and summaries](app/moderation.py), [schema](sql/schema.sql), [seed data](sql/seed.sql), [joined history query](sql/account_history.sql) |
| Internal implementation | [Implementation report (PDF)](docs/Implementation.pdf) · [source text](docs/implementation.md) |
| Working features and limitations | [Results report (PDF)](docs/Results.pdf) · [source text](docs/results.md) |
| Application screenshots | [Captioned screenshot book (PDF)](docs/Screenshots.pdf) · [ledger with full-resolution PNGs](evidence/ledger.md) |

## Run the application

1. Extract the entire ZIP and open a terminal in the folder containing this README. Use MySQL 8.4 and Python 3.12 for the tested configuration.
2. Use the [database setup instructions](sql/README.md) to create an empty database and run the schema and seed scripts, in that order. Configure a MySQL user with SELECT, INSERT, UPDATE and DELETE on both tables.
3. Follow the [console setup](app/README.md) to create a virtual environment, install the dependencies and set AXIOM_DB_USER. Run `python app/console.py` and enter the database password when prompted.
4. Select Nova and press S for an empty history. Press B, select Relay and press S to see two moderation records. Press B and M to manage history, or return to accounts and press A to create a disposable player. Q exits from the account list.

The [project roadmap](docs/roadmap.md) describes the development stages. The submission rehearsal builds the ZIP, extracts it outside the checkout, installs dependencies and runs the SQL and terminal tests from the extracted directory. Only the ZIP produced by the passing rehearsal is the submission package.
