# AVAIN-X Research Standard

**Version 1.0 · December 2026**

This standard sets out how AVAIN-X will conduct research, classify evidence, handle vulnerabilities, and stay accountable. It describes commitments; it is not a record of completed studies.

Back to the Manifesto.

## 1. Research Methodology

We study one question at a time: the decision a security leader faces, the evidence, the control a team can verify, and the sources and limits.

## 2. Threat Models and Scope

Each study states its threat model, security assumptions, and scope. We test only what we own or are authorized to test.

## 3. Testing Environments and Procedures

Each experiment documents its environment, configuration, model and tool versions, test date, procedure, and number of repetitions.

## 4. Success and Failure Criteria

- Criteria are stated before testing, including what result would prove a claim wrong.
- We report consistency across repetitions, and false positives and false negatives where they apply.
- We assess control effectiveness and residual risk.
- Conclusions apply only to the documented test conditions. A passing control does not prove that a system is secure.

## 5. Evidence Types

- **Experimentally observed:** recorded during AVAIN-X testing.
- **Independently reproduced:** verified by a researcher or team independent of the original testing, with reproduction conditions documented.
- **Source-supported:** grounded in cited primary sources.
- **Vendor-confirmed:** acknowledged by the affected vendor, but not necessarily independently reproduced.

These are different kinds of evidence. They are not a ranking and are not interchangeable.

## 6. Reproducibility Requirements

Where safe and practical, we provide reproducible test cases, supporting artifacts, and enough technical detail for independent verification. Before publication, we review artifacts for credentials, personal data, confidential information, and other sensitive material, and redact or withhold what could cause harm.

## 7. Research Report Standard

1. Executive summary
2. Research question and threat model
3. Scope and assumptions
4. Test environment and methodology
5. Observed results and evidence
6. Control effectiveness
7. Framework mappings
8. Limitations and residual risks
9. Reproducibility materials, where safe
10. Recommendations

Public summaries follow Decision, Evidence, Control, Sources and limits.

## 8. OWASP and MITRE ATLAS Mapping

Each mapping names the framework or project, the category or technique, the version used at publication, and our reasoning. A mapping is an analytical reference, not proof of a vulnerability or of a mitigation’s effectiveness. Where neither framework fits, we say so.

## 9. Agent Identity and Authorization

Where relevant, we examine:

- Agent identity and attribution
- Delegated authority
- Tool and service identity
- Session boundaries
- Credential scope and expiration
- Agent-to-agent authorization
- Auditability of delegated actions

## 10. Human Approval and Execution Integrity

An approval signal alone does not prove that the executed action was authorized. We examine:

- **Approval scope:** what the approval covered.
- **Binding:** whether it was tied to the action and its parameters.
- **Execution-time authorization:** whether authority was checked when the action ran.
- **Consistency and traceability:** whether the executed action matches the approved one and can be traced to it.

## 11. Research Principles

- **Reproducibility:** document enough for others to check the work, where safe.
- **Falsifiability:** state what result would prove a claim wrong.
- **Scope discipline:** claim nothing beyond what was examined.
- **Evidence separation:** keep observations, interpretations, hypotheses, vendor statements, and recommendations distinguishable.
- **Continuous correction:** revise when the evidence changes.

## 12. Responsible Disclosure

- We notify the affected party privately and track communication and responses.
- We note remediation milestones where applicable, and follow up or escalate when needed.
- Our default disclosure period is 90 days. We may adjust it for severity, exposure, and remediation complexity, and we record the rationale.
- If we publish before remediation, we explain why.

## 13. Corrections, Limitations, and Conflicts of Interest

We publish corrections openly, with dates, and state the limits of each study. We identify paid assessments and sponsorships and disclose conflicts of interest. Client assessment data stays confidential under agreed terms.
