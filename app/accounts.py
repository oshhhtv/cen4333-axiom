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


def find_accounts(db, field, value):
    # Select the identifier from a fixed mapping; bind the user's value independently.
    column = {"ID": "account_id", "Username": "username"}[field]
    with db.cursor() as cursor:
        cursor.execute("SELECT account_id, username, email, account_status "
                       f"FROM PlayerAccounts WHERE {column} = %s", (value,))
        return cursor.fetchall()


def update_account(db, pk, username, email, status):
    with db.cursor() as cursor:
        cursor.execute("UPDATE PlayerAccounts SET username=%s, email=%s, account_status=%s "
                       "WHERE account_id=%s", (username, email, status, pk))


def delete_account(db, pk):
    with db.cursor() as cursor:
        cursor.execute("DELETE FROM PlayerAccounts WHERE account_id=%s", (pk,))
        return cursor.rowcount == 1
