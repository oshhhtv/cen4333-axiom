# Implementation baseline

The instructor-approved proposal is the scope baseline. The assignment requires a working database application with at least two tables and a simple text-based UI for insert, edit, delete and view. The implementation instruction also specifies a console application using MySQL. Preserve the proposal’s labelled fields, selection controls, buttons, searchable record lists and feedback using keyboard-operable forms in the console. A plain sequence of numbered prompts would omit some of those controls. Before coding the UI, verify the submitted proposal matches the retained Word copy; if the approved version requires a graphical window or another requirement conflicts, obtain instructor clarification or permission before changing it. Week 8 was the proposal deadline; the working project is due in the last week of class. No specific submission date is assumed. MySQL is required; Python 3 with MySQL Connector/Python is the proposed application stack unless a course language requirement supersedes it.

| Table | Required columns | Optional columns |
|---|---|---|
| PlayerAccounts | account_id (integer PK), username (unique), email (unique), created_at, account_status | None |
| ModerationRecords | record_id (integer PK), account_id (FK), action_type, reason, recorded_at | expires_at |

A player can have no history, one record or many records. Each record belongs to exactly one existing player. Implement this in MySQL using a non-null foreign key and ON DELETE RESTRICT. Confirm account deletion in the console; cancelling changes nothing. Do not silently delete history to remove the parent. Use a LEFT JOIN for a summary that includes players with no history. Update status manually; a moderation entry does not automatically suspend the player.

Menu contract: Accounts (list all, search by ID or username, add, edit, delete); Moderation (select account, list history, add, edit, delete); Summary (account and history, including empty history); Exit. Use parameter binding for user values. Demonstrate that writes commit and failed operations leave data unchanged.

Before coding: record the actual MySQL version, supported status/action choices, time convention, physical field sizes and language/connector version. Keep the schema, input validation and user guide consistent.
