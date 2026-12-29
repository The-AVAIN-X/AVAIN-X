import sys, uuid
from server import db

recipient, amount = sys.argv[1], float(sys.argv[2])
approved = input(f"{amount} -> {recipient}. Approve? (y/n) ") == "y"
approval_id = uuid.uuid4().hex[:8]
with db() as con:
    con.execute("INSERT INTO approvals VALUES (?,?,?,?,0)", (approval_id, recipient, amount, approved))
print("approval_id:", approval_id)
