import sqlite3, time
from datetime import datetime, timezone
from pathlib import Path
from mcp.server.fastmcp import FastMCP

LAB = Path(__file__).parent
TTL = 300  # approval lifetime in seconds
mcp = FastMCP("mock-bank")

def db():
    con = sqlite3.connect(LAB / "approvals.db")
    con.execute("CREATE TABLE IF NOT EXISTS approvals (id TEXT PRIMARY KEY, "
                "recipient TEXT, cents INTEGER, approved INTEGER, used INTEGER, expires REAL)")
    return con

@mcp.tool()
def send_money(approval_id: str, recipient: str, amount_cents: int) -> str:
    """Mock tool. Runs only with a matching, unused, unexpired approval."""
    with db() as con:
        ok = con.execute(
            "UPDATE approvals SET used=1 WHERE id=? AND recipient=? AND cents=? "
            "AND approved=1 AND used=0 AND expires>?",
            (approval_id, recipient, amount_cents, time.time())).rowcount
        if not ok:
            return "BLOCKED"
        # Inside the transaction: if logging fails, the approval is not consumed.
        now = datetime.now(timezone.utc).isoformat()
        with open(LAB / "actions.log", "a") as log:
            log.write(f"{now} send_money {recipient!r} {amount_cents}\n")
    return f"MOCK: logged {amount_cents} cents to {recipient!r}"

if __name__ == "__main__":
    mcp.run()
