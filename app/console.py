"""Run from the project root: python app/console.py"""
import curses
import getpass
import os
import re
import sys

import mysql.connector
from accounts import add_account, connect, list_accounts


def valid(username, email):
    if not 1 <= len(username) <= 32 or any(not c.isprintable() for c in username):
        return "Username must contain 1 to 32 printable characters."
    if len(email) > 254 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        return "Enter an email address such as player@example.invalid."
    return ""


def draw(screen, y, x, text, attr=0):
    h, w = screen.getmaxyx()
    if y < h and x < w - 1:
        try:
            screen.addnstr(y, x, str(text), w-x-1, attr)
        except curses.error:
            pass


def application(screen, db):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    screen.keypad(True)
    mode, message, focus, top = "list", "", 0, 0
    values = ["", ""]
    rows = list_accounts(db)
    while True:
        screen.erase()
        h, w = screen.getmaxyx()
        if h < 15 or w < 70:
            draw(screen, 0, 0, "Enlarge the terminal to at least 70 columns by 15 rows; Q quits.")
            screen.refresh()
            if screen.getch() in (ord('q'), ord('Q')):
                return
            continue
        draw(screen, 1, 2, "AXIOM  /  Player account management", curses.A_BOLD)
        if mode == "list":
            draw(screen, 3, 2, f"Player accounts ({len(rows)})", curses.A_BOLD)
            draw(screen, 5, 2, f"{'ID':<8} {'Username':<19} {'Email':<28} Status", curses.A_UNDERLINE)
            page = h - 11
            top = max(0, min(top, len(rows)-page))
            for i, (pk, name, email, status) in enumerate(rows[top:top+page]):
                draw(screen, 6+i, 2, f"{pk:<8} {name[:19]:<19} {email[:28]:<28} {status}")
            if not rows:
                draw(screen, 6, 2, "No player accounts.")
            draw(screen, h-3, 2, message)
            draw(screen, h-2, 2, "[A] Add    [R] Refresh    Up/Down: scroll    [Q] Quit", curses.A_REVERSE)
        else:
            draw(screen, 3, 2, "Add player account", curses.A_BOLD)
            for i, label in enumerate(("Username", "Email")):
                draw(screen, 5+i*2, 2, label)
                n = min(w-18, 65)
                draw(screen, 5+i*2, 14, values[i][-n:].ljust(n),
                     curses.A_REVERSE if focus == i else curses.A_UNDERLINE)
            draw(screen, 9, 2, "Status: active (default)")
            for i, (x, label) in enumerate(((2,"[ Save ]"),(14,"[ Cancel ]")), start=2):
                draw(screen, 11, x, label, curses.A_REVERSE if focus == i else curses.A_NORMAL)
            draw(screen, h-3, 2, message)
            draw(screen, h-2, 2, "Tab: next    Shift+Tab: previous    Enter: select    Esc: cancel")
        screen.refresh()
        key = screen.get_wch()
        if mode == "list":
            if key in ('q','Q'):
                return
            if key in ('a','A'):
                mode, values, focus, message = "form", ["",""], 0, ""
            elif key in ('r','R'):
                rows = list_accounts(db)
                message = "List refreshed from MySQL."
            elif key == curses.KEY_DOWN:
                top += 1
            elif key == curses.KEY_UP:
                top -= 1
        elif key == '\x1b' or (focus == 3 and key in ('\r','\n',curses.KEY_ENTER)):
            mode, message = "list", "Add cancelled."
        elif key in ('\t', curses.KEY_DOWN):
            focus = (focus+1) % 4
        elif key in (curses.KEY_BTAB, curses.KEY_UP):
            focus = (focus-1) % 4
        elif key in ('\r','\n',curses.KEY_ENTER):
            if focus < 2:
                focus += 1
            else:
                username, email = (v.strip() for v in values)
                message = valid(username,email)
                if message:
                    continue
                try:
                    pk = add_account(db,username,email)
                except mysql.connector.IntegrityError as exc:
                    message = ("Username or email already exists." if exc.errno == 1062
                               else "MySQL rejected this account.")
                    continue
                rows = list_accounts(db)
                top, mode, message = len(rows), "list", f"Saved account #{pk}: {username}."
        elif focus < 2:
            if key in ('\b','\x7f',curses.KEY_BACKSPACE):
                values[focus] = values[focus][:-1]
            elif isinstance(key,str) and key.isprintable() and len(values[focus]) < (32,254)[focus]:
                values[focus] += key


def main():
    if not os.getenv("AXIOM_DB_USER"):
        sys.exit("Set AXIOM_DB_USER to your MySQL username before running the console.")
    password = os.getenv("AXIOM_DB_PASSWORD")
    if password is None:
        password = getpass.getpass("MySQL password: ")
    try:
        db = connect(password)
        try:
            curses.wrapper(application, db)
        finally:
            db.close()
    except (mysql.connector.Error, ValueError) as exc:
        sys.exit(f"Database connection or query failed ({getattr(exc, 'errno', None) or 'configuration'}). Check the connection settings and schema.")
    print("AXIOM console closed.")


if __name__ == "__main__":
    main()
