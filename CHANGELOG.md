# Changelog

All notable changes to this project will be documented in this file.

## Day 11 - Python Evidence Tracker

### Added
- Offline, standard-library-only Python CLI: `EVIDENCE_TRACKER.py`.
- `init`, `add`, `list`, `verify`, and `export` commands, with optional `--root` for isolated stores.
- SQLite evidence register and hash-linked audit history.
- SHA-256 evidence integrity verification, collection metadata and CSV inventory export.
- Five Markdown records: Day 11 Report, Evidence Register, Findings, Technical Notes, and Validation.

### Validated
- Registered one synthetic 54-byte file as `EV-4A508429461A` under `DAY11-TEST`.
- Confirmed the recorded SHA-256 with an independent PowerShell `Get-FileHash` calculation.
- Inspected the exported CSV evidence inventory row.
- Deliberately modified the stored test file from 54 to 72 bytes; verification reported `MISMATCH EV-4A508429461A: file changed` and one error.
- Restored the original file from backup; verification returned zero errors.
- Modified the `action` field for audit sequence 1 in an **isolated SQLite copy**; verification reported `AUDIT MISMATCH at event 1` and one error while the evidence object itself still verified successfully.

### Troubleshooting and lessons learned
- Resolved Python launcher and working-directory issues.
- Investigated failed file creation and a Windows permission error; did not confuse permission failure with successful tamper detection.
- Inspected SQLite audit schema and corrected a query using nonexistent `id` to use the `seq` primary key.
- Recorded test limitations: controlled single-file and single-audit-event validation does not establish forensic chain-of-custody certification or comprehensive resistance to database rewriting.

### Remaining
- Confirm Windows security protection settings and investigate earlier write restrictions.
- Review `.gitignore` and repository status before committing any evidence-related files. Do not publish live `evidence_store/`, SQLite databases, backups or sensitive evidence.

## Day 10 - Phishing Infrastructure Investigation

### Focus
- Phishing infrastructure investigation as part of the Cybersecurity & OSINT Lab.
- Applying OSINT investigation and evidence-based reporting methodology to phishing-related infrastructure.

### Documentation approach
- Record observable indicators and source references.
- Distinguish confirmed findings from leads requiring corroboration.
- Assess source reliability, confidence, and possible false positives.
- Preserve investigation notes and supporting evidence for review.

*This entry describes the Day 10 topic and intended analytical approach; it does not claim specific tools, indicators, targets, or detection results that have not been provided here.*

## Day 9 - Parrot Security Deployment & Validation

### Added
- Parrot Security OS virtual machine deployment
- System validation procedures
- Workspace provisioning
- Network connectivity verification
- Tool validation and operational testing

### Tools Validated
- Nmap
- WhatWeb
- Amass
- Nikto

## Day 8 - Vulnerability Assessment

### Added
- Nmap service version detection
- Vulnerability assessment using NSE scripts
- HTTP service enumeration
- Evidence collection procedures
- Findings documentation

### Documentation Enhancements
- Source validation
- Confidence assessments
- Source reliability analysis
- False positive review
- Revised findings after validation

## Day 7 - Dradis Integration

### Added
- Dradis Community Edition deployment
- Project creation and management
- Evidence tracking workflow
- Finding management workflow
- Assessment documentation process

## Day 6 - Web Reconnaissance (Practical)

### Added
- Scanme.nmap.org reconnaissance exercise
- Network connectivity verification
- Host resolution analysis
- DNS validation
- Port scanning activities
- Evidence preservation procedures

### Documentation Enhancements
- Source validation
- Analytical notes
- Confidence assessments
- Revised findings

## Day 5 - Web Reconnaissance & Discovery

### Added
- Technology fingerprinting
- HTTP header analysis
- DNS investigation
- Mail routing analysis
- Web infrastructure discovery

### Documentation Enhancements
- Source reliability assessments
- Validation methodology
- Analytical reporting improvements

## Day 4 - Subdomain Enumeration & Documentation

### Added
- Assetfinder enumeration
- Amass enumeration
- Passive reconnaissance techniques
- DNS resolution validation
- Evidence management workflow

### Documentation Enhancements
- False positive tracking
- Revised findings
- Source validation procedures
- Analytical review process

## Day 3 - OSINT Fundamentals

### Added
- WHOIS investigation
- DNS intelligence gathering
- Open-source intelligence collection
- Initial evidence preservation

### Documentation Enhancements
- Source validation framework
- Confidence assessments
- Source reliability reviews

## Day 2 - Tool Deployment

### Added
- Nmap installation and validation
- Amass installation and validation
- WhatWeb installation and validation
- Assessment workspace preparation

## Day 1 - Lab Setup

### Added
- Kali Linux deployment
- Lab environment configuration
- Initial tooling validation
- Project repository initialization
