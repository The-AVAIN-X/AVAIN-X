import sys, time, uuid
from server import TTL, db

recipient, cents = sys.argv[1], int(sys.argv[2])
if cents <= 0:
    sys.exit("amount must be positive")
approved = input(f"{cents} cents -> {recipient!r}. Approve? (y/n) ") == "y"
approval_id = uuid.uuid4().hex
with db() as con:
    con.execute("INSERT INTO approvals VALUES (?,?,?,?,0,?)",
                (approval_id, recipient, cents, approved, time.time() + TTL))
print("approval_id:", approval_id)
