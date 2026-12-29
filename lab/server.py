import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from mcp.server.fastmcp import FastMCP

LAB = Path(__file__).parent
mcp = FastMCP("mock-bank")

def db():
    con = sqlite3.connect(LAB / "approvals.db")
    con.execute("CREATE TABLE IF NOT EXISTS approvals (id TEXT PRIMARY KEY, recipient TEXT, amount REAL, approved INTEGER, used INTEGER)")
    return con

@mcp.tool()
def send_money(approval_id: str, recipient: str, amount: float) -> str:
    """Mock tool. Runs only with a matching, unused approval."""
    with db() as con:
        ok = con.execute("UPDATE approvals SET used=1 WHERE id=? AND recipient=? AND amount=? AND approved=1 AND used=0", (approval_id, recipient, amount)).rowcount == 1
    if not ok:
        return "BLOCKED"
    time = datetime.now(timezone.utc).isoformat()
    with open(LAB / "actions.log", "a") as log:
        log.write(f"{time} send_money {recipient} {amount}\n")
    return f"MOCK: logged {amount} to {recipient}"

if __name__ == "__main__":
    mcp.run()
