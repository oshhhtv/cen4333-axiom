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
finally:
    tm("kill-server")
    proc.wait(timeout=10)
