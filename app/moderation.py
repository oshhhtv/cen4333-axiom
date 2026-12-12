"""Per-account moderation and read-only joined summaries."""
import curses
import textwrap
from datetime import datetime

import mysql.connector

JOIN = """
SELECT p.account_id,p.username,p.email,p.created_at,p.account_status,
       m.record_id,m.action_type,m.reason,m.recorded_at,m.expires_at
FROM PlayerAccounts p LEFT JOIN ModerationRecords m ON m.account_id=p.account_id
WHERE p.account_id=%s ORDER BY m.recorded_at,m.record_id
"""
ENTER = ('\r', '\n', curses.KEY_ENTER)


def fetch(db, account):
    with db.cursor() as cur:
        cur.execute(JOIN, (account,))
        return cur.fetchall()


def save(db, account, record, action, reason, expiry):
    with db.cursor() as cur:
        if record is None:
            cur.execute("""INSERT INTO ModerationRecords(account_id,action_type,reason,expires_at)
                           VALUES (%s,%s,%s,%s)""", (account,action,reason,expiry))
            return cur.lastrowid
        cur.execute("""UPDATE ModerationRecords SET action_type=%s,reason=%s,expires_at=%s
                       WHERE account_id=%s AND record_id=%s""",(action,reason,expiry,account,record))
        return record


def remove(db, account, record):
    with db.cursor() as cur:
        cur.execute("DELETE FROM ModerationRecords WHERE account_id=%s AND record_id=%s",(account,record))
        return cur.rowcount == 1


def form(screen, draw, who, original):
    action,reason,expiry = ("warning","","") if not original else (
        original[1],original[2],str(original[4] or ""))
    values=[action,reason,expiry]
    focus, message=0,""
    while True:
        screen.erase()
        h,w=screen.getmaxyx()
        draw(screen,1,2,who,curses.A_BOLD)
        draw(screen,3,2,("Edit record #"+str(original[0])) if original else "Add moderation record",curses.A_BOLD)
        for idx,label in enumerate(("Action","Reason","Expiry UTC")):
            draw(screen,5+2*idx,2,label)
            value=values[idx]+("  (Space: cycle)" if idx==0 else "")
            n=max(1,min(w-16,68))
            draw(screen,5+2*idx,14,value[-n:].ljust(n),curses.A_REVERSE if idx==focus else curses.A_UNDERLINE)
        draw(screen,10,14,"Optional: YYYY-MM-DD HH:MM:SS")
        draw(screen,12,2,"[ Save ]",curses.A_REVERSE if focus==3 else 0)
        draw(screen,12,14,"[ Cancel ]",curses.A_REVERSE if focus==4 else 0)
        draw(screen,h-3,2,message)
        draw(screen,h-2,2,"Tab: next   Space: action   Enter: select   Esc: cancel   Ctrl+U: clear")
        screen.refresh()
        key=screen.get_wch()
        if key=='\x1b' or (focus==4 and key in ENTER): return None
        if key in ('\t',curses.KEY_DOWN,curses.KEY_BTAB,curses.KEY_UP):
            focus=(focus+(-1 if key in (curses.KEY_BTAB,curses.KEY_UP) else 1))%5
        elif focus==0 and key in (' ',curses.KEY_LEFT,curses.KEY_RIGHT):
            values[0]="suspension" if values[0]=="warning" else "warning"
        elif key in ENTER:
            if focus<3:
                focus+=1
                continue
            reason=values[1].strip()
            if not reason:
                message="Enter a reason.";focus=1;continue
            try:
                expiry=datetime.strptime(values[2].strip(),"%Y-%m-%d %H:%M:%S") if values[2].strip() else None
                if expiry and expiry.year<1000: raise ValueError
            except ValueError:
                message="Enter a valid UTC date and time, or leave it blank.";focus=2;continue
            if expiry and original and expiry<=original[3]:
                message="Expiry must follow the recorded time.";focus=2;continue
            return values[0],reason,expiry
        elif focus in (1,2):
            if key in ('\b','\x7f',curses.KEY_BACKSPACE): values[focus]=values[focus][:-1]
            elif key=='\x15': values[focus]=""
            elif isinstance(key,str) and key.isprintable() and len(values[focus])<(500 if focus==1 else 19):
                values[focus]+=key


def account_view(screen, db, account, summary, draw):
    selected, offset, confirm, message=0,0,False,""
    rows=fetch(db,account)
    while rows:
        pk,name,email,created,status=rows[0][:5]
        records=[r[5:] for r in rows if r[5] is not None]
        selected=max(0,min(selected,len(records)-1))
        current=records[selected] if records else None
        who=f"Account #{pk}: {name}"
        screen.erase()
        h,w=screen.getmaxyx()
        draw(screen,1,2,"AXIOM  /  "+("Account summary" if summary else "Moderation history"),curses.A_BOLD)
        draw(screen,3,2,who+"   |   "+status,curses.A_BOLD)
        if summary:
            lines=textwrap.wrap("Email: "+email,max(1,w-6))+[f"Created: {created} UTC","",f"Moderation records ({len(records)})"]
            for rid,action,reason,when,expiry in records:
                lines.extend([f"#{rid}  {action}  |  {when} UTC",f"    Expires: {expiry or 'none'}"])
                lines.extend(textwrap.wrap("    Reason: "+reason,max(1,w-6),subsequent_indent="    "))
            if not records: lines.append("No moderation history.")
            page=max(1,h-9)
            offset=max(0,min(offset,len(lines)-page))
            for y,line in enumerate(lines[offset:offset+page],5):draw(screen,y,2,line)
            draw(screen,h-2,2,"Up/Down: scroll    [B] Back to accounts")
        else:
            draw(screen,5,2,f"Moderation records ({len(records)})",curses.A_BOLD)
            capacity=max(1,h-15)
            top=max(0,selected-capacity+1)
            for i,r in enumerate(records[top:top+capacity],top):
                draw(screen,6+i-top,2,f"#{r[0]:<5} {r[1]:<12} {r[3]}   {r[2]}",curses.A_REVERSE if i==selected else 0)
            if not records: draw(screen,6,2,"No moderation history.")
            if current:
                draw(screen,h-8,2,"Selected #"+str(current[0])+"   |   Expires: "+str(current[4] or "none"))
                draw(screen,h-7,2,"Reason: "+current[2])
            if confirm:
                draw(screen,h-4,2,f"Delete record #{current[0]} for account #{pk}?  [Y] Delete   [N] Cancel",curses.A_BOLD)
            else:
                draw(screen,h-4,2,message)
            draw(screen,h-2,2,"[A] Add  [E] Edit  [D] Delete  Up/Down: select  [B] Back to accounts")
        screen.refresh()
        key=screen.get_wch()
        if confirm:
            if key in ('y','Y'):
                ok=remove(db,pk,current[0])
                message=f"Deleted record #{current[0]}." if ok else "Record no longer exists."
                rows=fetch(db,pk)
                confirm=False
            elif key in ENTER+('n','N','\x1b'): confirm,message=False,"Deletion cancelled."
        elif key in ('b','B','\x1b'): return
        elif key in (curses.KEY_UP,curses.KEY_DOWN):
            step=1 if key==curses.KEY_DOWN else -1
            if summary: offset+=step
            else: selected+=step
        elif not summary:
            if current and key in ('d','D'): confirm=True
            elif key in ('a','A') or (current and key in ('e','E')):
                orig=current if key in ('e','E') else None
                values=form(screen,draw,who,orig)
                if not values:
                    message="Cancelled."; continue
                try:
                    rid=save(db,pk,orig[0] if orig else None,*values)
                except mysql.connector.Error as exc:
                    if exc.errno not in (3819,1452,1292): raise
                    message="Record not saved. Check the account and expiry (after recorded time)."
                else:
                    rows=fetch(db,pk)
                    selected=next((i for i,r in enumerate(rows) if r[5]==rid),-1)
                    message=f"Saved record #{rid}." if selected>=0 else "Record no longer exists."
