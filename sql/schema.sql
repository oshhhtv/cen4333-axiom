-- AXIOM coursework prototype. Run in an empty database on MySQL 8.4.
-- Sessions writing or displaying these DATETIME values must use UTC.
SET SESSION time_zone = '+00:00';

CREATE TABLE PlayerAccounts (
    account_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    username VARCHAR(32) NOT NULL,
    email VARCHAR(254) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    account_status VARCHAR(16) NOT NULL DEFAULT 'active',
    PRIMARY KEY (account_id),
    CONSTRAINT uq_player_username UNIQUE (username),
    CONSTRAINT uq_player_email UNIQUE (email),
    CONSTRAINT ck_player_username CHECK (CHAR_LENGTH(TRIM(username)) > 0),
    CONSTRAINT ck_player_email CHECK (CHAR_LENGTH(TRIM(email)) > 0),
    CONSTRAINT ck_player_status CHECK (account_status IN ('active', 'suspended', 'closed'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_as_ci;

CREATE TABLE ModerationRecords (
    record_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    account_id INT UNSIGNED NOT NULL,
    action_type VARCHAR(24) NOT NULL,
    reason VARCHAR(500) NOT NULL,
    recorded_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at DATETIME NULL,
    PRIMARY KEY (record_id),
    INDEX ix_history (account_id, recorded_at, record_id),
    CONSTRAINT fk_moderation_player FOREIGN KEY (account_id)
        REFERENCES PlayerAccounts (account_id) ON DELETE RESTRICT,
    CONSTRAINT ck_action CHECK (action_type IN ('warning', 'suspension')),
    CONSTRAINT ck_reason CHECK (CHAR_LENGTH(TRIM(reason)) > 0),
    CONSTRAINT ck_expiry CHECK (expires_at IS NULL OR expires_at > recorded_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_as_ci;
