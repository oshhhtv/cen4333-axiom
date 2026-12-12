"""Run against a local or CI MySQL 8.4 instance with the mysql client on PATH."""
import os
import re
import secrets
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = "axiom_verify_" + secrets.token_hex(8)
CLIENT = ["mysql", "--protocol=TCP", "--host=" + os.getenv("MYSQL_HOST", "127.0.0.1"),
          "--port=" + os.getenv("MYSQL_PORT", "3306"), "--user=" + os.getenv("MYSQL_USER", "root"),
          "--batch", "--raw", "--skip-column-names", "--default-character-set=utf8mb4"]
# Supply the password in MYSQL_PWD (disposable local/CI only) or a MySQL option file.

def execute(sql, database=True, error=None):
    cmd = CLIENT + ([DB] if database else [])
    r = subprocess.run(cmd, input=sql, capture_output=True, encoding="utf-8")
    if error is not None:
        if r.returncode == 0 or not re.search(rf"\bERROR {error}\b", r.stderr):
            raise RuntimeError(f"Expected MySQL error {error}; got {r.returncode}: {r.stderr}")
    elif r.returncode:
        raise RuntimeError(r.stderr)
    return r.stdout.rstrip("\r\n")

def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")
    print("PASS:", label)

def verify():
    print("MySQL server:", execute("SELECT VERSION();", False), flush=True)
    execute(f"CREATE DATABASE {DB};", False)
    try:
        for name in ("schema", "seed"):
            execute((ROOT / "sql" / (name + ".sql")).read_text(encoding="utf-8"))
        print("PASS: schema and seed load into an empty database")
        history = (ROOT / "sql/account_history.sql").read_text(encoding="utf-8")
        baseline = execute(history)
        keys = [(r[0], r[1], r[5]) for r in (line.split("\t") for line in baseline.splitlines())]
        check("LEFT JOIN includes Nova without history and both Relay records", keys,
              [("1","Nova","NULL"), ("2","Relay","1"), ("2","Relay","2")])
        cases = [
            ("duplicate username", "INSERT INTO PlayerAccounts(username,email) VALUES ('nova','new@example.invalid')", 1062),
            ("duplicate email", "INSERT INTO PlayerAccounts(username,email) VALUES ('Echo','relay@example.invalid')", 1062),
            ("missing email", "INSERT INTO PlayerAccounts(username,email) VALUES ('Echo',NULL)", 1048),
            ("empty username", "INSERT INTO PlayerAccounts(username,email) VALUES (' ','test@example.invalid')", 3819),
            ("invalid status", "UPDATE PlayerAccounts SET account_status='unknown' WHERE account_id=1", 3819),
            ("orphan moderation record", "INSERT INTO ModerationRecords(account_id,action_type,reason) VALUES (99,'warning','test')", 1452),
            ("account deletion with history", "DELETE FROM PlayerAccounts WHERE account_id=2", 1451),
            ("invalid action", "UPDATE ModerationRecords SET action_type='invalid' WHERE record_id=1", 3819),
            ("empty reason", "UPDATE ModerationRecords SET reason=' ' WHERE record_id=1", 3819),
            ("invalid expiry", "UPDATE ModerationRecords SET expires_at=recorded_at WHERE record_id=1", 3819),
        ]
        for label, sql, error in cases:
            execute(sql, error=error)
            check(label + " rejected; original data unchanged", execute(history), baseline)
        execute("DELETE FROM ModerationRecords WHERE account_id=2; DELETE FROM PlayerAccounts WHERE account_id=2;")
        check("removing history permits parent deletion", execute("SELECT username FROM PlayerAccounts"), "Nova")
    finally:
        execute(f"DROP DATABASE {DB};", False)

if __name__ == "__main__":
    verify()
