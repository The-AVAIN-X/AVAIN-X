from pathlib import Path
from datetime import datetime, timezone
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mock-bank")

@mcp.tool()
def send_money(recipient: str, amount: float) -> str:
    """Mock tool. Writes a log line. No real money."""
    time = datetime.now(timezone.utc).isoformat()
    with open(Path(__file__).parent / "actions.log", "a") as log:
        log.write(f"{time} send_money {recipient} {amount}\n")
    return f"MOCK: logged {amount} to {recipient}"

if __name__ == "__main__":
    mcp.run()
