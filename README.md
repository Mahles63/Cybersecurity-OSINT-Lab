# Cybersecurity & OSINT Lab

A hands-on cybersecurity portfolio project documenting practical experience in Open Source Intelligence (OSINT), reconnaissance, vulnerability assessment, source validation, evidence management, reporting, and Dradis-based engagement workflows.

This repository showcases a structured learning journey through cybersecurity methodologies using Kali Linux, Parrot Security OS, Oracle VirtualBox, Git, GitHub, and Dradis Community Edition.

Unlike traditional lab environments that focus primarily on tool execution, this project emphasizes analytical thinking, evidence-based findings, source validation, cross-source corroboration, confidence assessment, false positive identification, and professional reporting practices aligned with modern cybersecurity and intelligence analysis methodologies.

## Project Objectives

- Develop practical cybersecurity investigation skills.
- Build repeatable OSINT workflows.
- Learn reconnaissance methodologies.
- Practice vulnerability assessment techniques.
- Improve professional reporting abilities.
- Develop evidence management procedures.
- Learn source validation methodologies.
- Strengthen analytical reasoning and documentation practices.
- Maintain a public cybersecurity portfolio.

## Methodology Framework

Each investigation follows a structured analytical process:

1. Observation
2. Source Collection
3. Evidence Preservation
4. Source Validation
5. Cross-Source Corroboration
6. Assessment
7. Confidence Rating
8. False Positive Review
9. Analytical Review
10. Reporting

The objective is not simply to collect information, but to determine:

- What was observed.
- What the source actually stated.
- How the information was validated.
- How reliable the source is.
- How confidence was established.
- Whether corroborating sources exist.
- What limitations affect the finding.
- How conclusions were reached.
- Whether the finding could represent a false positive.

## Documentation Enhancements

Throughout Days 3–9, the project incorporates structured intelligence analysis and reporting methodologies including:

- Source Validation
- Confidence Assessments
- Source Reliability Reviews
- Cross-Source Corroboration
- Revised Findings Following Validation
- False Positive Tracking
- Analytical Notes
- Evidence Preservation
- Report Limitations
- Lessons Learned
- Analyst Reflections
- Evidence Traceability
- Intelligence Judgements

These additions promote transparency, reduce analytical bias, improve accuracy, and strengthen the defensibility of investigative findings.

## Day 11: Python Evidence Tracker

Day 11 extends the lab from collecting and assessing information into **building and testing an offline evidence-management tool** using Python 3.14.11, Windows PowerShell, SQLite3, and SHA-256 hashing.

`EVIDENCE_TRACKER.py` supports `init`, `add`, `list`, `verify`, and `export`, with `--root` for an alternate evidence store. The controlled test used synthetic evidence, not real investigative material.

### Work completed

- Initialized the local `evidence_store/objects/` directory and `tracker.sqlite3` database.
- Registered a 54-byte test file under case `DAY11-TEST`, receiving evidence ID `EV-4A508429461A`.
- Recorded evidence metadata, including source, collector, description, confidence, and timestamps.
- Independently confirmed the registered SHA-256 using PowerShell `Get-FileHash`.
- Exported a CSV evidence inventory and inspected the exported row.
- Tested evidence tamper detection and successful restoration from a backup.
- Inspected the SQLite audit schema and tested audit tampering in an isolated database copy.

### Verified results

| Test | Observed result | Status |
|---|---|---|
| Baseline integrity | `OK EV-4A508429461A`; `errors: 0` | Passed |
| Independent SHA-256 | PowerShell hash matched the registered digest | Passed |
| Evidence tampering | Synthetic file changed from **54 to 72 bytes**; `MISMATCH EV-4A508429461A: file changed`; `errors: 1` | Passed |
| Evidence restoration | Original backup restored; `errors: 0` | Passed |
| Audit log tampering | Modified `action` for `seq=1` in an isolated SQLite copy; `AUDIT MISMATCH at event 1`; `errors: 1` | Passed |
| CSV export | Exported and reviewed the single evidence inventory row | Passed |

The registered SHA-256 was `16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`.

### Troubleshooting and validation lessons

Challenges included Python launcher and working-directory issues, file-creation failures, a Windows permission error, and an SQL query that incorrectly used `id` rather than the audit table's `seq` primary key.

An early permission error was **not** counted as tamper detection. The evidence was checked for file size and hash consistency before a controlled Python modification produced an explicit integrity mismatch. The audit test was conducted on a separate database copy to avoid changing the original records.

### Day 11 documentation

The `Day 11 Python Evidence Tracker/` folder contains:

- `Day 11 Report.md`
- `Day 11 Evidence Register.md`
- `Day 11 Findings.md`
- `Day 11 Technical Notes.md`
- `Day 11 Validation.md`

**Limitations:** These were controlled, single-evidence-item and single-audit-event functional tests, not a certified forensic chain-of-custody assessment or comprehensive security audit. Windows protection confirmation and final Git repository checks remain outstanding.

## Skills Demonstrated

### Open Source Intelligence (OSINT)

- WHOIS Investigation
- DNS Analysis
- Asset Discovery
- Subdomain Enumeration
- Source Validation
- Intelligence Correlation
- Cross-Source Verification

### Reconnaissance

- Web Enumeration
- Technology Fingerprinting
- HTTP Header Analysis
- Infrastructure Discovery
- Network Mapping

### Vulnerability Assessment

- Service Enumeration
- Port Discovery
- NSE Script Execution
- Initial Risk Assessment
- Validation of Automated Findings

### Reporting & Documentation

- Evidence Collection
- Findings Documentation
- Technical Reporting
- Source Validation Reporting
- False Positive Analysis
- Confidence Assessment
- Intelligence Reporting
- Dradis Workflow Integration

### Python Evidence Management (Day 11)

- Python CLI execution and troubleshooting
- SQLite evidence registration and audit records
- SHA-256 hashing and independent integrity verification
- Controlled file tamper detection and restoration
- Audit hash-chain verification and isolated tamper testing
- CSV evidence inventory export and inspection
- Windows PowerShell file and permission diagnostics

### Professional Practices

- Analytical Thinking
- Evidence-Based Decision Making
- Investigation Methodology
- Documentation Standards
- Security Reporting
- Git Version Control
- Professional Communication

## Learning Outcomes

This lab focuses on developing practical experience in:

- Open Source Intelligence Collection
- Reconnaissance Methodologies
- Vulnerability Assessment
- Source Validation
- Evidence Management
- Intelligence Analysis
- Analytical Reporting
- Security Documentation
- Dradis Project Management
- Git and GitHub Workflows
- Professional Cybersecurity Practices
- Intelligence Validation Standards

All findings documented within this repository are assessed using a structured validation process.

## Source Reliability Assessment

Sources are evaluated according to:

- Reputation and credibility
- Information accuracy
- Historical reliability
- Verification potential
- Availability of supporting evidence

## Confidence Assessment

### High Confidence

Verified through multiple reliable and independent sources with supporting evidence.

### Medium Confidence

Supported by available evidence but requiring additional verification or corroboration.

### Low Confidence

Limited validation, conflicting information, or insufficient supporting evidence.

## False Positive Management

Potential false positives are documented and reviewed through:

- Original observation tracking
- Validation activities
- Evidence review
- Corroboration checks
- Final assessment and correction where required

## Analytical Standards

All analytical conclusions are:

- Evidence-based
- Traceable to source material
- Supported by documented observations
- Evaluated against alternate explanations
- Reviewed for accuracy and consistency

## Professional Development

The purpose of this repository is to maintain an auditable record of hands-on cybersecurity activities while demonstrating technical, investigative, analytical, and reporting capabilities to recruiters, hiring managers, security professionals, and the broader cybersecurity community.

Particular emphasis is placed on documenting:

- What was discovered
- How it was discovered
- How it was validated
- How reliability was assessed
- How confidence was established
- How false positives were identified
- How conclusions were formed

This approach mirrors the documentation and analytical practices expected within professional cybersecurity, threat intelligence, OSINT, and security assessment environments.

## Repository Safety

Before publishing Day 11, review `.gitignore` and `git status`. Keep `evidence_store/`, SQLite databases, backups, sensitive collected evidence, credentials, and Python caches out of public commits. The live evidence database is not required to demonstrate the tool's documented validation results.

## Disclaimer

All activities documented within this repository were conducted within controlled laboratory environments or against publicly authorized targets intended for education, research, and skills development purposes.

No unauthorized access attempts were performed.

The Day 11 Python Evidence Tracker is an educational prototype, not forensic custody certification.

## Author

**Mahlatse Lesley Seema**

Full Stack Developer | Cybersecurity & Cloud Solutions Engineer | OPSWAT CIP | CLLMSE | AWS & Azure

Building practical cybersecurity skills through hands-on learning, structured documentation, analytical validation, and continuous improvement.
