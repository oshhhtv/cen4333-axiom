"""Drive the real console via tmux; capture its visible Xterm window under Xvfb."""
import os
import subprocess as sp
import sys
import time
from pathlib import Path
from shlex import quote

from mysql import connector

out = Path(os.environ.get("CAPTURE_DIR", "captures")).resolve()
out.mkdir(parents=True, exist_ok=True)
def cmd(*args):
    return sp.check_output(args, text=True)

def wait(fn, label):
    limit = time.monotonic()+18
    while time.monotonic()<limit:
        val = fn()
        if val: return val
        time.sleep(.15)
    raise AssertionError("Timed out: " + label)

def tm(*args):
    return cmd("tmux","-L","axiom-demo",*args)

def pane():
    return tm("capture-pane","-p","-t","demo:0.0")

def visible(*parts):
    return wait(lambda: all(s in pane() for s in parts),repr(parts))

def send(*keys):
    tm("send-keys","-t","demo:0.0",*keys)

def literal(s):
    tm("send-keys","-t","demo:0.0","-l",s)

def capture(name):
    time.sleep(.5)
    cmd("import","-display",os.environ["DISPLAY"],"-window","root",str(out/(name+".png")))

def start():
    literal(quote(sys.executable)+" app/console.py")
    send("Enter")

# This test writes only to the private, newly seeded CI database.
assert os.environ["AXIOM_DB_NAME"]=="axiom_console_ci"
tm("new-session","-d","-s","demo","-x","110","-y","26","bash --noprofile --norc")
proc=sp.Popen(["xterm","-geometry","110x26+0+0","-fa","DejaVu Sans Mono","-fs","13",
               "-bg","#17202a","-fg","#f7f8fa","-e","tmux","-L","axiom-demo","attach","-t","demo"])
try:
    wait(lambda: tm("list-clients").strip(),"terminal attached")
    tm("set-option","-g","status","off")
    start()
    visible("Player accounts (2)","Nova","Relay","[A] Add")
    capture("A01-list"); send("a")
    visible("Add player account","Username","Email")
    literal("Vector"); send("Tab"); literal("vector@example.invalid"); send("Tab")
    visible("Vector","vector@example.invalid","[ Save ]")
    capture("A02a-form");send("Enter")
    visible("Saved account #3: Vector.","Player accounts (3)","vector@example.invalid")
    capture("A02b-saved")
    # Verify an actual return to the shell before starting a new Python process.
    send("q");visible("AXIOM console closed.")
    literal("echo AXIOM-RESTART-CHECK");send("Enter");visible("AXIOM-RESTART-CHECK")
    start();visible("Player accounts (3)","Vector","vector@example.invalid")
    assert "Saved account #3" not in pane()
    assert any(line.split()[:2]==["3","Vector"] for line in pane().splitlines())
    capture("V03-relaunch");send("q");visible("AXIOM console closed.")
    db=connector.connect(host=os.environ["AXIOM_DB_HOST"],port=int(os.environ["AXIOM_DB_PORT"]),
        user=os.environ["AXIOM_DB_USER"],password=os.environ["AXIOM_DB_PASSWORD"],database=os.environ["AXIOM_DB_NAME"])
    with db.cursor() as cur:
        cur.execute("SELECT account_id,email,account_status FROM PlayerAccounts WHERE username=%s",("Vector",))
        assert cur.fetchall()==[(3,"vector@example.invalid","active")]
    db.close()
    print("PASS: list seeded rows; add via form; quit and relaunch; ID 3 and values persist; independent SQL read confirms row.")
    start();visible("Player accounts (3)","Vector")
    # Exercise the account workflow on the same seeded DB. Every capture comes
    # from the live process; direct SQL below verifies the final state independently.
    def search(key, term):
        send(key); visible("Search accounts by"); literal(term); send("Enter")
        visible("Search complete.", " = " + term)
    search("i","3"); visible("Player accounts (1)","Vector"); capture("A03-find-id")
    search("u","vector"); visible("Player accounts (1)","Vector"); capture("A04a-find-username")
    search("u","absent"); visible("No matching accounts."); capture("A04b-no-match")
    search("i","3");send("e");visible("Edit player account #3")
    send("C-u");literal("VectorPrime");send("Tab","Tab","Space","Tab","Enter")
    visible("Saved account #3: VectorPrime.","suspended");capture("A05-edited")
    send("q");visible("AXIOM console closed.");start()
    visible("Player accounts (3)","VectorPrime","suspended")
    assert any(line.split()[:4]==["3","VectorPrime","vector@example.invalid","suspended"] for line in pane().splitlines())
    capture("V03-edited-relaunch")
    search("i","3");send("d");visible("Delete account #3: VectorPrime?")
    capture("A06a-confirm");send("Enter");visible("Deletion cancelled.","VectorPrime");capture("A06b-cancel")
    send("d");visible("Delete account #3: VectorPrime?");send("y");visible("Deleted account #3.","No matching accounts.");capture("A07-deleted")
    search("i","2");send("d");visible("Delete account #2: Relay?");send("y")
    visible("Cannot delete #2: moderation history exists.","Relay");capture("V02-restricted")
    send("a");visible("Add player account");literal("nova");send("Tab");literal("new@example.invalid")
    send("Tab","Enter");visible("Username or email already exists.");capture("V01a-duplicate-name")
    send("Tab","Tab","C-u");literal("FreshName");send("Tab","C-u");literal("relay@example.invalid")
    send("Tab","Enter");visible("Username or email already exists.","FreshName","relay@example.invalid")
    capture("V01b-duplicate-email")
    send("Tab","Tab","C-u","Tab","Tab","Enter");visible("Username must contain");capture("V04a-required")
    send("Escape");visible("Cancelled.");send("i");visible("Search accounts by ID");literal("abc");send("Enter")
    visible("Enter a positive account ID.");capture("V04b-invalid-id")
    send("C-u");literal("1");send("Enter");visible("Search complete.","Nova")
    capture("V04c-recovery");send("q");visible("AXIOM console closed.")
    db=connector.connect(host=os.environ["AXIOM_DB_HOST"],port=int(os.environ["AXIOM_DB_PORT"]),
        user=os.environ["AXIOM_DB_USER"],password=os.environ["AXIOM_DB_PASSWORD"],database=os.environ["AXIOM_DB_NAME"])
    with db.cursor() as cur:
        cur.execute("SELECT account_id,username FROM PlayerAccounts ORDER BY account_id")
        assert cur.fetchall()==[(1,"Nova"),(2,"Relay")]
        cur.execute("SELECT record_id,account_id FROM ModerationRecords ORDER BY record_id")
        assert cur.fetchall()==[(1,2),(2,2)]
    db.close()
    print("PASS: search by ID/name; no match; edit and restart; cancel and confirm deletion; restricted parent; duplicate/invalid input; both seed accounts and history intact.")
finally:
    tm("kill-server")
    proc.wait(timeout=10)
