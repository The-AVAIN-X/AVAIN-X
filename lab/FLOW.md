# Approval Flow

```mermaid
flowchart TD
  U["User<br/>Permission: approve / deny"]
  C["AI client<br/>Permission: call send_money only"]
  A[("Approval record<br/>recipient, amount, single use")]
  S{"MCP server<br/>★ APPROVAL CHECK ★"}
  L["actions.log<br/>Written by server"]
  X["BLOCKED"]
  U -->|request| C
  U -->|approve.py| A
  A -->|approval_id, passed on by user| C
  C -->|id, recipient, amount| S
  S <-->|check and mark used| A
  S -->|match| L
  S -->|denied, changed, used| X
```

## Limitation
The AI client must not have terminal or file access. Otherwise it could create its own approval. This lab does not technically prevent that.

Tests call the function directly. Not yet tested with a real MCP client.

## Identity Map

| Actor | Identity | Permission | Verified today? |
|---|---|---|---|
| User | local operator | approve / deny | No |
| AI client | the agent | call send_money | No |
| MCP server | mock-bank | check approval, write log | No |

Gap: approvals and logs do not record which agent acted or for whom.
