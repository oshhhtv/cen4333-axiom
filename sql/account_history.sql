-- Include players with no moderation history. In the UI, bind the chosen
-- account ID in a WHERE clause before ORDER BY to retrieve one summary.
SELECT p.account_id, p.username, p.email, p.created_at, p.account_status,
       m.record_id, m.action_type, m.reason, m.recorded_at, m.expires_at
FROM PlayerAccounts AS p
LEFT JOIN ModerationRecords AS m ON m.account_id = p.account_id
ORDER BY p.account_id, m.recorded_at, m.record_id;
