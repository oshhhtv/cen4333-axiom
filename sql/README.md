# Milestone 1: reproduce the MySQL foundation

**Target:** MySQL Server 8.4 with the mysql command-line client. No application or connector is needed yet. The SQL files define the two tables from the proposal; expiry is the only nullable field. All stored times represent UTC. Set the session time zone to +00:00 on every application connection. Names and emails compare case-insensitively. User-facing validation for email syntax belongs to the console application. A moderation action does not automatically change account status.

From the project root, open the MySQL client using a local development account. Use an unused schema name for a fresh run; these commands intentionally do not drop existing data.

    mysql -h 127.0.0.1 -u YOUR_USER -p
    CREATE DATABASE axiom_coursework;
    USE axiom_coursework;
    SOURCE sql/schema.sql
    SOURCE sql/seed.sql
    SOURCE sql/account_history.sql

Expected: three joined rows: Nova with NULL record ID, then Relay with record IDs 1 and 2. Both players are active; Relay's suspension shown here is historical. Allowed statuses are active, suspended and closed; allowed moderation actions are warning and suspension. A suspension may have an expiry; every supplied expiry must follow the action time.

**Automated checks:** Put the mysql client on PATH. Use a disposable local MySQL instance with an account allowed to create and drop test databases. Set MYSQL_USER, MYSQL_HOST and MYSQL_PORT if different from root / 127.0.0.1 / 3306. Configure credentials in your local MySQL client option file, or use a temporary MYSQL_PWD in an isolated test environment. Do not commit real credentials. From the project root run:

    python tests/verify_mysql.py

The runner creates an exclusively named axiom_verify_* database and drops only the one it successfully created. It checks the actual MySQL error code for each invalid write and compares joined data against the original rows. Its positive deletion case removes history first. A nonzero exit means validation did not complete or a check failed. The pull request workflow runs this same script with a disposable MySQL 8.4 service. Record the actual server version and result before closing Issue #1. SQL test output supplements, but does not replace, screenshots of the future application.
