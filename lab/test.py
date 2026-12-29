import tempfile, time, uuid
from pathlib import Path
import server

tmp = tempfile.TemporaryDirectory()
server.LAB = Path(tmp.name)  # keep test data out of the real records

def add(approved=1, ttl=60):
    i = uuid.uuid4().hex
    with server.db() as con:
        con.execute("INSERT INTO approvals VALUES (?,'alice',1000,?,0,?)",
                    (i, approved, time.time() + ttl))
    return i

passed = 0
def check(name, result, expected):
    global passed
    assert result.startswith(expected), f"{name}: got {result}"
    passed += 1

a, b = add(), add()
check("valid", server.send_money(a, "alice", 1000), "MOCK")
check("replay", server.send_money(a, "alice", 1000), "BLOCKED")
check("denied", server.send_money(add(approved=0), "alice", 1000), "BLOCKED")
check("expired", server.send_money(add(ttl=-1), "alice", 1000), "BLOCKED")
check("changed amount", server.send_money(b, "alice", 9900), "BLOCKED")
check("changed recipient", server.send_money(b, "bob", 1000), "BLOCKED")
check("original still valid", server.send_money(b, "alice", 1000), "MOCK")
lines = (server.LAB / "actions.log").read_text().splitlines()
assert len(lines) == 2, lines
print(f"{passed}/7 OK")
