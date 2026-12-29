import uuid
from server import db, send_money

def add(approved):
    i = uuid.uuid4().hex
    with db() as con:
        con.execute("INSERT INTO approvals VALUES (?,'alice',10,?,0)", (i, approved))
    return i

a = add(1)
assert send_money(a, "alice", 10).startswith("MOCK")
assert send_money(a, "alice", 10) == "BLOCKED"
assert send_money(add(0), "alice", 10) == "BLOCKED"
b = add(1)
assert send_money(b, "alice", 99) == "BLOCKED"
assert send_money(b, "bob", 10) == "BLOCKED"
print("4/4 OK")
