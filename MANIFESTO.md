# The AVAIN-X Manifesto

**AVAIN-X · Research on autonomous AI agent security**

Software used to wait for people. Now it acts for them.

An AI agent reads an email. Hidden inside is an instruction from an attacker, not from the person the agent works for. The agent has tools: it can send money, delete records, export data.

Every action raises four questions. Who authorized it? Was it allowed? Did a person approve what actually ran? Can anyone show, afterward, what happened?

AVAIN-X exists to test those questions.

> **Test the agent. Show the evidence.**

## Why now

Agents are moving from answering to acting. APIs, tools, and protocols such as MCP connect them to real systems, with identities, delegated permissions, and execution environments that all need securing. A wrong answer can often be ignored. A wrong action may not be reversible.

## Three beliefs

1. **If you can’t tell which agent did it, you can’t control it.** Every action should be traceable to the agent that performed it, the person or system it acted for, and the authority delegated to it.
2. **An agent should only be able to do what its task needs.** Every extra permission increases what an attacker can do, and it should end when the task ends.
3. **A claim without evidence is only an opinion.** A security control counts when someone has tried to break it and written down where it held, where it failed, and what the test did not cover. Passing our tests does not prove that a system is secure.

## What we do

We study how AI agents fail under attack, one question at a time. Our public summaries follow the same path:

- **Decision:** what a security leader has to decide.
- **Evidence:** what we tested or what primary sources demonstrate.
- **Control:** what a team can verify this week.
- **Sources and limits:** where it comes from and what it does not prove.

We will label each finding by its type of evidence. Where applicable, we will map findings to OWASP categories and MITRE ATLAS techniques, explain why, and say when neither fits.

[Read the AVAIN-X Research Standard](https://avain-x.beehiiv.com/p/research-standard).

## Research pillars

These pillars define our scope. Inclusion does not mean that an area has been tested or independently validated.

1. **Agent Authorization:** identity, tool permissions, delegation, and access boundaries.
2. **Execution Integrity:** tool integrity, human approval, execution verification, and auditability.
3. **Agent Attack Surface:** prompt injection, memory, supply chain, code execution, and agent-to-agent trust.

## Who this is for

- **Engineers:** technical tests, flaws, and fixes.
- **AppSec:** criteria for assessing agent security.
- **Product Security:** what a flaw means for the product.
- **CISOs:** evidence for deployment decisions.
- **CTOs:** risks to weigh before giving agents access to real systems.
- **Security investors:** documented evidence on how agent controls hold or fail.

## Our rules

- We test only what we own or are authorized to test.
- We follow responsible disclosure. We notify affected parties privately and coordinate remediation where practical. If we publish before remediation, we explain why.
- We publish corrections openly, with dates.
- We publish the test environment and limitations of our studies.
- Before publication, we remove credentials, personal data, confidential information, and anything that could expose systems or people to harm.

## What we will not do

- We will not claim to make agents safe.
- We will not present a plan as a product or a simulation as an incident.
- We will not publish attack recipes against real systems.
- We will not trade a finding for a sale.
- We will not present unverified security claims as independently validated findings.

## Where we stand

AVAIN-X began in December 2026. We may offer paid assessments and build commercial security products. We keep commercial services editorially and operationally separate from independent research. Commercial relationships do not determine our conclusions, and clients cannot suppress them. We identify paid assessments and sponsorships and disclose conflicts of interest. Client data stays confidential under agreed terms and does not automatically become research.

---

**Trust must be verifiable.**
