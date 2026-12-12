"""MySQL account access. Set AXIOM_DB_* variables before starting the console."""
import os

import mysql.connector


def connect(password):
    return mysql.connector.connect(
        host=os.getenv("AXIOM_DB_HOST", "127.0.0.1"),
        port=int(os.getenv("AXIOM_DB_PORT", "3306")),
        user=os.environ["AXIOM_DB_USER"], password=password,
        database=os.getenv("AXIOM_DB_NAME", "axiom_coursework"),
        connection_timeout=8, time_zone="+00:00", autocommit=True,
    )


def list_accounts(db):
    with db.cursor() as cursor:
        cursor.execute("SELECT account_id, username, email, account_status "
                       "FROM PlayerAccounts ORDER BY account_id")
        return cursor.fetchall()


def add_account(db, username, email):
    with db.cursor() as cursor:
        cursor.execute("INSERT INTO PlayerAccounts (username, email) VALUES (%s, %s)",
                       (username, email))
        return cursor.lastrowid
