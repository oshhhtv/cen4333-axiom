-- Run once after schema.sql. Fictional coursework records; all times are UTC.
SET SESSION time_zone = '+00:00';
START TRANSACTION;
INSERT INTO PlayerAccounts (account_id, username, email, created_at, account_status) VALUES
    (1, 'Nova', 'nova@example.invalid', '2026-10-01 12:00:00', 'active'),
    (2, 'Relay', 'relay@example.invalid', '2026-10-02 12:00:00', 'active');
INSERT INTO ModerationRecords (record_id, account_id, action_type, reason, recorded_at, expires_at) VALUES
    (1, 2, 'warning', 'Repeated chat spam during the practice match.', '2026-10-04 14:00:00', NULL),
    (2, 2, 'suspension', 'Continued chat spam after the warning.', '2026-10-05 14:00:00', '2026-10-06 14:00:00');
COMMIT;
