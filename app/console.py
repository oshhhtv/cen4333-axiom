"""Run from the project root: python app/console.py"""
import curses
import getpass
import os
import re
import sys

import mysql.connector
from moderation import account_view
from accounts import add_account, connect, delete_account, find_accounts, list_accounts, update_account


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
    mode, message, focus, selected = "list", "", 0, 0
    values, rows, query, target = [], list_accounts(db), None, None
    statuses = ("active", "suspended", "closed")
    enter = ('\r', '\n', curses.KEY_ENTER)

    def reload_rows():
        return find_accounts(db, *query) if query else list_accounts(db)

    def show_list(msg, pk=None, clear=False):
        nonlocal mode, rows, selected, message, query
        if clear:
            query = None
        rows = reload_rows()
        selected = next((i for i,row in enumerate(rows) if row[0] == pk),
                        min(selected, max(0, len(rows)-1)))
        mode, message = "list", msg

    while True:
        screen.erase()
        h, w = screen.getmaxyx()
        if h < 18 or w < 76:
            draw(screen, 0, 0, "Enlarge terminal to 76 columns by 18 rows; Q quits.")
            screen.refresh()
            if screen.getch() in (ord('q'), ord('Q')): return
            continue
        draw(screen, 1, 2, "AXIOM  /  Player account management", curses.A_BOLD)
        if mode == "list":
            heading = f"Player accounts ({len(rows)})"
            if query: heading += f"   |   {query[0]} = {query[1]}"
            draw(screen, 3, 2, heading, curses.A_BOLD)
            draw(screen, 5, 2, f"{'ID':<8} {'Username':<19} {'Email':<28} Status", curses.A_UNDERLINE)
            page = h - 11
            top = max(0, selected-page+1)
            for i,(pk,name,email,status) in enumerate(rows[top:top+page],top):
                draw(screen, 6+i-top, 2, f"{pk:<8} {name[:19]:<19} {email[:28]:<28} {status}",
                     curses.A_REVERSE if i==selected else curses.A_NORMAL)
            if not rows: draw(screen, 6, 2, "No matching accounts." if query else "No player accounts.")
            draw(screen,h-3,2,"[A] Add   [E] Edit   [D] Delete   [I] Find ID   [U] Find username")
            draw(screen,h-2,2,"[M] Moderation   [S] Summary   [L] All   [R] Refresh   Up/Down   [Q] Quit")
        elif mode == "search":
            draw(screen,3,2,"Search accounts by "+field,curses.A_BOLD)
            draw(screen,5,2,field+":"); draw(screen,5,14,values[0][-48:].ljust(48),curses.A_REVERSE)
            draw(screen,h-2,2,"Enter: search   Esc: cancel   Ctrl+U: clear")
        elif mode == "delete":
            draw(screen,3,2,"Confirm account deletion",curses.A_BOLD)
            draw(screen,5,2,f"Delete account #{target[0]}: {target[1]}?")
            draw(screen,7,2,"An account with moderation history cannot be deleted.")
            draw(screen,9,2,"[N] Cancel (default)     [Y] Delete")
            draw(screen,h-2,2,"Enter or Esc: cancel")
        else:
            editing = mode == "edit"
            draw(screen,3,2, f"Edit player account #{target[0]}" if editing else "Add player account",curses.A_BOLD)
            for i,label in enumerate(("Username","Email")):
                draw(screen,5+i*2,2,label)
                n=min(w-18,65)
                draw(screen,5+i*2,14,values[i][-n:].ljust(n),curses.A_REVERSE if focus==i else curses.A_UNDERLINE)
            if editing:
                draw(screen,9,2,"Status"); draw(screen,9,14,values[2]+"  (Space: cycle)",curses.A_REVERSE if focus==2 else curses.A_NORMAL)
            else: draw(screen,9,2,"Status: active (default)")
            save_idx = 3 if editing else 2
            for i,(x,label) in enumerate(((2,"[ Save ]"),(14,"[ Cancel ]")),save_idx):
                draw(screen,11,x,label,curses.A_REVERSE if focus==i else curses.A_NORMAL)
            draw(screen,h-2,2,"Tab: next   Shift+Tab: previous   Enter: select   Esc: cancel   Ctrl+U: clear")
        draw(screen,h-4,2,message)
        screen.refresh()
        key=screen.get_wch()
        if mode=="list":
            if key in ('q','Q'): return
            if key in ('a','A'):
                mode,values,focus,message="add",["",""],0,""
            elif key in ('i','I','u','U'):
                field="ID" if key.lower()=="i" else "Username"
                mode,values,message="search",[""],""
            elif key in ('l','L','r','R'):
                show_list("List refreshed from MySQL.",clear=key.lower()=="l")
            elif rows and key in ('m','M','s','S'):
                pk=rows[selected][0]
                account_view(screen,db,pk,key.lower()=='s',draw)
                show_list('Returned to accounts.',pk)
            elif rows and key in ('e','E','d','D'):
                target=rows[selected]
                mode="edit" if key.lower()=="e" else "delete"
                values,focus,message=list(target[1:]),0,""
            elif key == curses.KEY_DOWN: selected=min(max(0,len(rows)-1),selected+1)
            elif key == curses.KEY_UP: selected=max(0,selected-1)
        elif mode=="delete":
            if key in ('y','Y'):
                try:
                    removed=delete_account(db,target[0])
                except mysql.connector.IntegrityError as exc:
                    if exc.errno!=1451: raise
                    show_list(f"Cannot delete #{target[0]}: moderation history exists.",target[0])
                else:
                    show_list(f"Deleted account #{target[0]}." if removed else "Account no longer exists.")
            elif key in ('n','N','\x1b')+enter: show_list("Deletion cancelled.",target[0])
        elif key=='\x1b': show_list("Cancelled.")
        elif mode=="search" and key in enter:
            term=values[0].strip()
            if not term or (field=="ID" and (not re.fullmatch(r"[0-9]{1,10}",term) or not 1<=int(term)<=4294967295)):
                message="Enter a positive account ID." if field=="ID" else "Enter a username."
            else:
                query=(field,int(term) if field=="ID" else term)
                selected=0
                show_list("Search complete.")
        elif mode!="search" and key in ('\t',curses.KEY_DOWN,curses.KEY_BTAB,curses.KEY_UP):
            focus=(focus+(-1 if key in (curses.KEY_BTAB,curses.KEY_UP) else 1))%(save_idx+2)
        elif mode=="edit" and focus==2 and key in (' ',curses.KEY_RIGHT,curses.KEY_LEFT):
            values[2]=statuses[(statuses.index(values[2])+(-1 if key==curses.KEY_LEFT else 1))%len(statuses)]
        elif mode!="search" and key in enter:
            if focus<save_idx: focus+=1
            elif focus>save_idx: show_list("Cancelled.")
            else:
                name,email=(v.strip() for v in values[:2])
                message=valid(name,email)
                if message: continue
                try:
                    if mode=="add": pk=add_account(db,name,email)
                    else:
                        pk=target[0]
                        update_account(db,pk,name,email,values[2])
                        if not find_accounts(db,"ID",pk):
                            show_list("Account no longer exists."); continue
                except mysql.connector.IntegrityError as exc:
                    message="Username or email already exists." if exc.errno==1062 else "MySQL rejected this account."
                    continue
                show_list(f"Saved account #{pk}: {name}.",pk,clear=True)
        elif mode=="search" or focus<2:
            idx=0 if mode=="search" else focus
            if key in ('\b','\x7f',curses.KEY_BACKSPACE): values[idx]=values[idx][:-1]
            elif key=='\x15': values[idx]=""
            elif isinstance(key,str) and key.isprintable() and len(values[idx])<(32,254)[idx]:
                values[idx]+=key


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
