# Cybersecurity & OSINT Lab

## Overview

This repository documents an ongoing, hands-on Cybersecurity and Open Source Intelligence (OSINT) laboratory covering intelligence collection, reconnaissance, validation, analysis, reporting, documentation, and digital evidence integrity. The portfolio has progressed through **Day 11**, expanding from security assessment workflows into developing and validating a Python evidence tracker.

The objective is not only to collect information but to transform raw data into validated intelligence through evidence-based analysis, source verification, confidence assessment, and professional reporting. Day 11 adds practical verification of whether stored evidence and its audit history have been altered.

## Project Objectives

- Develop practical cybersecurity investigation skills.
- Build repeatable OSINT research methodologies.
- Conduct reconnaissance and information gathering activities.
- Perform network and web asset enumeration.
- Identify and document potential security concerns.
- Collect and manage evidence throughout investigations.
- Validate information through multiple independent sources.
- Assess source reliability and intelligence confidence levels.
- Identify and document false positives.
- Produce professional intelligence and security reports.
- Maintain structured documentation using Git, GitHub, and Dradis.
- Build and test evidence integrity controls using Python, SHA-256 and SQLite.

## Investigation Methodology

Each investigation follows a structured analytical workflow:

### 1. Intelligence Collection
- Gather information from publicly available sources.
- Document source locations and collected data.
- Identify potentially relevant findings.

### 2. Evidence Collection
- Capture screenshots.
- Record observations.
- Store supporting artefacts.
- Maintain investigation notes.

### 3. Source Validation
- Verify information through multiple sources.
- Assess reliability of each source.
- Identify conflicting or unverified information.
- Document validation outcomes.

### 4. Intelligence Analysis
- Correlate collected information.
- Assess relevance and impact.
- Identify patterns and relationships.
- Evaluate potential risks.

### 5. Confidence Assessment
- Assign confidence levels to findings.
- Document assumptions and limitations.
- Justify analytical conclusions using supporting evidence.

### 6. False Positive Review
- Investigate potentially inaccurate findings.
- Eliminate unsupported conclusions.
- Revise findings where necessary.
- Maintain transparency in analysis.

### 7. Reporting
- Produce structured findings documentation.
- Link findings directly to evidence.
- Present intelligence assessments.
- Develop actionable recommendations.

### 8. Evidence Integrity Verification (Day 11)
- Record evidence metadata and SHA-256 hashes.
- Independently compare file hashes.
- Verify stored evidence after registration and restoration.
- Test tamper detection on controlled synthetic files.
- Verify the integrity of hash-linked audit events using an isolated database copy.
- Record actual errors, limitations and test outcomes rather than assuming success.

## Key Components Documented Throughout the Lab

Each day's investigation may include:

- Research objectives
- Information collected
- Intelligence findings
- Source references
- Evidence records
- Screenshots
- Validation notes
- Source reliability assessments
- Confidence scoring
- False positive identification
- Analytical observations
- Recommendations
- Daily reporting
- Integrity verification results where applicable

## Core Areas Covered

### Open Source Intelligence (OSINT)
- WHOIS Analysis
- DNS Investigation
- Asset Discovery
- Subdomain Enumeration
- Technology Fingerprinting
- Open Source Intelligence Collection
- Source Correlation
- Intelligence Validation

### Reconnaissance
- Network Discovery
- Service Enumeration
- DNS Enumeration
- Web Application Enumeration
- HTTP Analysis
- Exposure Identification

### Vulnerability Assessment
- Service Detection
- Security Header Analysis
- Initial Vulnerability Identification
- Risk Documentation
- Information Verification

### Intelligence Analysis
- Source Reliability Assessment
- Information Credibility Assessment
- Confidence Scoring
- False Positive Analysis
- Cross-Source Validation
- Evidence-Based Judgement

### Reporting & Documentation
- Findings Documentation
- Evidence Collection
- Investigation Notes
- Professional Reporting
- Assessment Documentation
- Intelligence Reporting

### Digital Evidence Integrity (Day 11)
- Python CLI evidence registration
- SQLite metadata and audit storage
- SHA-256 file hashing and independent verification
- CSV inventory export and inspection
- Evidence tamper detection and restoration
- Hash-linked audit record tamper detection

## Dradis Integration

Dradis Community Edition is used to simulate professional security assessment workflows and centralized documentation practices.

Activities include:

- Dradis deployment and configuration
- Project management
- Findings tracking
- Evidence organization
- Assessment documentation
- Reporting workflow development
- Intelligence record management

The use of Dradis provides practical exposure to collaboration and documentation processes commonly found in cybersecurity consulting, penetration testing, and intelligence analysis environments.

## Technologies & Tools

### Security Platforms
- Kali Linux
- Parrot Security OS
- Oracle VirtualBox

### Assessment Tools
- Nmap
- Amass
- WhatWeb
- Nikto
- Assetfinder
- Dig
- Host
- NSLookup
- Sublist3r

### Development & Evidence Integrity (Day 11)
- Python 3.14.11
- `EVIDENCE_TRACKER.py` (standard-library-only CLI)
- SQLite3
- SHA-256
- Windows PowerShell

### Documentation & Collaboration
- Dradis Community Edition
- Markdown
- Git
- GitHub

## Day 11: Python Evidence Tracker

Day 11 focused on creating and testing an offline Python evidence-management workflow with five commands: `init`, `add`, `list`, `verify`, and `export`. The `--root` option supports isolated test stores.

### Controlled validation

| Test | Observed outcome | Result |
|---|---|---|
| Evidence registration | Synthetic 54-byte file registered as `EV-4A508429461A`, case `DAY11-TEST` | Pass |
| Baseline SHA-256 | Tracker verified 1 item with 0 errors; PowerShell independently matched the recorded digest | Pass |
| CSV export | Inventory exported and the single row inspected | Pass |
| Evidence tampering | Appended test bytes; file grew from 54 to 72 bytes; `MISMATCH EV-4A508429461A: file changed`; 1 error | Pass |
| Evidence restoration | Restored original from backup; 0 verification errors | Pass |
| Audit log tampering | Modified `action` for `seq=1` in an isolated SQLite copy; `AUDIT MISMATCH at event 1`; 1 error | Pass |

The original registered SHA-256 was `16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`.

**Troubleshooting:** Python launcher and working-directory errors, failed file writes, a permission-denied result, and an SQLite query referencing `id` rather than the actual `seq` primary key were investigated. The permission error was not mistaken for successful tamper detection. The decisive test required a real file modification and explicit hash mismatch.

**Limitations:** Validation used one synthetic evidence item and one audit event. It does not establish forensic chain-of-custody certification or resistance to an attacker able to rewrite and rehash the full audit database. Confirmation of Windows security protection settings and final Git hygiene remain open.

### Day 11 documentation

Within `Day 11 Python Evidence Tracker/`:

- `Day 11 Report.md`
- `Day 11 Evidence Register.md`
- `Day 11 Findings.md`
- `Day 11 Technical Notes.md`
- `Day 11 Validation.md`

## Intelligence Validation Framework

### Source Reliability Assessment

Every source is evaluated according to:
- Source reputation
- Information accuracy
- Historical reliability
- Verification potential
- Supporting evidence availability

### Confidence Levels

**High Confidence:** Information verified through multiple independent and reliable sources with supporting evidence.

**Medium Confidence:** Information supported by some evidence but requiring additional verification.

**Low Confidence:** Information with limited validation, insufficient evidence, or conflicting reporting.

### False Positive Management

Potential findings are reviewed to ensure accuracy. For each identified false positive:

- Original observation is documented.
- Verification actions are recorded.
- Supporting evidence is reviewed.
- Final determination is made.
- Findings are corrected where necessary.

This process helps ensure analytical accuracy and reduces reporting bias.

## Repository Structure

The repository includes day-specific folders and shared tools. Examples of the observed layout include:

- `Day 3 OSINT/`
- `Day 4 Reporting & Documentation/`
- `Day 5 Web Recon & Discovery/`
- `Day6-Web-Recon/`
- `Day 7 Dradis Integration/`
- `Day8 Vulnerability Assessment/`
- `Day 9 Parrot Security Deployment/`
- `Day 10 Phishing Infrastructure Investigati.../` (folder name abbreviated in supplied screenshot; confirm exact name locally)
- `Day 11 Python Evidence Tracker/` (five Markdown documents)
- `EVIDENCE_TRACKER.py`
- `README.md`, `.gitignore`, `SECURITY.md`, `DISCLAIMER.md`, and other repository documentation

Earlier daily folders may organize Evidence, Findings, Notes, Reports, and Screenshots. The exact layout varies by day; the generic Day-1 through Day-9 tree in the previous overview was illustrative rather than a verified listing.

**Publishing caution:** Do not commit the live `evidence_store/` directory, `tracker.sqlite3`, stored evidence objects, local backups, sensitive investigation records, credentials or Python caches. Inspect `.gitignore` and `git status` before committing.

## Skills Demonstrated

- Open Source Intelligence (OSINT)
- Intelligence Collection
- Reconnaissance
- Network Enumeration
- Web Enumeration
- Vulnerability Assessment
- Evidence Management
- Source Validation
- Intelligence Analysis
- Confidence Assessment
- False Positive Analysis
- Technical Documentation
- Professional Reporting
- Dradis Workflow Management
- Git Version Control
- Security Research Methodology
- Python CLI scripting and troubleshooting
- SQLite evidence and audit records
- SHA-256 integrity verification
- Controlled file and audit tamper detection
- Evidence restoration and CSV inventory validation

## Conclusion

This lab demonstrates a structured approach to cybersecurity investigation and intelligence analysis. Its focus extends beyond information collection to include validation, evidence management, confidence assessment, false positive identification, analytical reasoning, and professional reporting. Day 11 adds a tested Python evidence tracker with controlled file integrity, restoration, and audit-record tamper detection. The workflow draws on investigative and documentation practices used in cybersecurity, threat intelligence, and security assessment environments, while remaining an educational lab rather than a certified forensic system.
