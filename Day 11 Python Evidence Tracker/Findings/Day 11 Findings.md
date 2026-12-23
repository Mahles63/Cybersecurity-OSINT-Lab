# Day 11: Python Evidence Tracker

**Project:** Cybersecurity & OSINT Lab  
**Analyst:** Mahlatse Lesley Seema  
**Activity date:** 23 December 2026  
**Environment:** Windows PowerShell; Python 3.14.11; `EVIDENCE_TRACKER.py` (last modified 22 December 2026 in the user's directory listing)  
**Project path:** `C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build`  

> **Evidence discipline:** This record is based on console output and screenshots shared during the session. The script's internal source code, database schema, and exported CSV rows were not independently reviewed. A successful test of one file does not establish forensic chain-of-custody certification or production readiness.

## Finding D11-F001 — Python launcher and CLI verified
**Observation:** `py --version` returned Python 3.14.11 and `--help` listed five commands.  
**Evidence:** CLI help screenshot (previously labeled `003 Evidence tracker Help Info.png`) and pasted command output.  
**Assessment:** The program can start and parse its main command-line interface on this host.  
**Confidence:** High in this observed result.  
**Limitations:** Not proof all subcommands worked at this stage.

## Finding D11-F002 — Storage initialized
**Observation:** Initialization returned a success message. Directory listing showed `objects` and `tracker.sqlite3` (20,480 bytes).  
**Evidence:** `Get-ChildItem .\evidence_store -Recurse` output, screenshot of storage and registration help.  
**Assessment:** Local storage and SQLite database file were created.  
**Confidence:** High.  
**Limitations:** Database schema not separately inspected.

## Finding D11-F003 — Controlled evidence registration
**Observation:** `EV-4A508429461A` registered, with reported SHA-256 `16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`; stored under `evidence_store\objects`.  
**Evidence:** Screenshot provided as `010 Evidence Registration and SHA256 Hash.png`, console output.  
**Assessment:** Registration completed for one synthetic test text file created by the analyst.  
**Confidence:** High for the displayed tracker output.  
**Limitations:** Hash was not independently recomputed in the shared results.

## Finding D11-F004 — Integrity verification
**Observation:** `OK EV-4A508429461A` and `Verified 1 evidence item(s); errors: 0`.  
**Evidence:** Verification command and screenshot.  
**Assessment:** The program reported a successful check of the single registered item, with no reported errors.  
**Confidence:** High regarding the displayed result.  
**Limitations:** No deliberate tamper test, code audit, or independent hash-chain inspection was documented.

## Finding D11-F005 — Evidence inventory export
**Observation:** Export command reported success; CSV file was found in `%TEMP%` with size 398 bytes.  
**Evidence:** Export terminal screenshot and `Get-Item -LiteralPath $csvFile`.  
**Assessment:** The CSV file was generated.  
**Confidence:** High for existence, moderate for successful data completeness.  
**Limitations:** `Import-Csv ... | Format-List` output not provided, so exported record content remains unverified.

## Finding D11-F006 — File-path and protection troubleshooting
**Observation:** Errors included Python alias not found, missing script in user home, a `WinError 2` during first initiation, and `DirectoryNotFoundException` for a proposed Day 11 folder. A test file was ultimately created under `%TEMP%`.  
**Assessment:** Launcher selection, working-directory correction, and temporary-path use resolved the separately observed command execution and file creation obstacles. An initialization retry succeeded after the user reported disabling Windows Security, but causation is unproven.  
**Confidence:** High that these messages and subsequent successes were observed; low on root-cause attribution for Windows Security.  
**Limitations:** Neither Windows Security detection logs nor the full second `Set-Content` error were provided.

## False-positive and revised-assessment review
- **Potential misleading conclusion:** `init` succeeded only because Windows Security was disabled. **Revised assessment:** Success after the change is temporal association, not proof of cause; the `WinError 2` needs separate investigation.
- **Potential misleading conclusion:** `verify` proves forensic custody. **Revised assessment:** It is a one-item tool-reported integrity check and cannot certify custody or audit system reliability.
- **Potential misleading conclusion:** CSV was fully validated. **Revised assessment:** Only export success and file existence/size are confirmed; content review remains open.

## Consolidated conclusion
Day 11 achieved an initial end-to-end smoke test of evidence registration, tool-reported hash verification and inventory export. Broader integrity assurance and forensic suitability are not established by this limited test.


---
## Verified follow-up: evidence and audit tamper tests (23 December 2026)

**Documentation status:** This section updates and supersedes earlier statements that tamper testing, independent hash comparison, audit schema inspection, or CSV row inspection had not been performed. Tests are evidenced by user-supplied PowerShell output/screenshots, not by a source-code security audit.

### Controlled evidence tampering and restoration

- Baseline stored object: `evidence_store\objects\EV-4A508429461A`, 54 bytes. Python confirmed `Exists: True`, `File: True`, `Readable bytes: 54`. PowerShell `Get-FileHash -Algorithm SHA256` independently returned `16BAE2B27FC62C456A9E96B489789146108C28453392A0CA5CDED3A8F8877BFE`, matching the registered hash (case-insensitive).
- A backup was made at `%TEMP%\EV-4A508429461A.backup`. A prior `Add-Content` attempt was followed by `[Errno 13] Permission denied`; subsequent inspection showed the file remained 54 bytes with its original hash. This did **not** demonstrate tamper detection. A later Python test was used instead.
- Python appended `\nDAY11_TAMPER_TEST` to the synthetic stored object, increasing it to **72 bytes**. `py .\EVIDENCE_TRACKER.py verify` reported `MISMATCH EV-4A508429461A: file changed` and `Verified 1 evidence item(s); errors: 1`. **Evidence tamper detection: PASS.**
- The backup was copied back over the test object. Verification returned `OK EV-4A508429461A` and `Verified 1 evidence item(s); errors: 0`. **Restoration verification: PASS.**

### SQLite audit log tampering

- Original database: `evidence_store\tracker.sqlite3` (20,480 bytes); a backup was created at `%TEMP%\day11_tracker_backup.sqlite3`. Tables observed: `evidence`, `audit`, `sqlite_sequence`.
- `audit` schema: `seq` (INTEGER primary key), `event_time` (TEXT), `action` (TEXT), `evidence_id` (TEXT), `details` (TEXT), `prev_hash` (TEXT), `event_hash` (TEXT).
- First audit event: sequence **1**, time `2026-12-23T15:21:08+00:00`, action `ADD`, evidence `EV-4A508429461A`; `prev_hash` was 64 zeros and `event_hash` was `63bf8a25c3ba438e6f6dd468771a3d4cdef2f1929cf0c97595fdee6a7600cb5d`.
- A separate test copy was placed at `%TEMP%\Day11_Audit_Tamper_Test\evidence_store`. An initial SQL attempt using `WHERE id=?` failed (`sqlite3.OperationalError: no such column: id`); inspection established that the correct key was `seq`.
- On the **test copy only**, `UPDATE audit SET action='MODIFIED' WHERE seq=1` succeeded. Running `py .\EVIDENCE_TRACKER.py --root "$testRoot\evidence_store" verify` returned `OK EV-4A508429461A`, `AUDIT MISMATCH at event 1`, and `Verified 1 evidence item(s); errors: 1`. **Audit record tamper detection: PASS.** This does not establish protection against an attacker who can rewrite the entire database and recompute hashes.

### CSV inventory validation

`Import-Csv -LiteralPath $csvFile | Format-List` was supplied in the session. It displayed one row with `id=EV-4A508429461A`, `case_id=DAY11-TEST`, `original_name=test_evidence_day11.txt`, `stored_path=objects\EV-4A508429461A`, `size_bytes=54`, `source=Local test file`, `collected_at=2026-12-23T15:21:08+00:00`, `recorded_at=2026-12-23T15:21:08+00:00`, `collector=Mahlatse Lesley Seema`, `description=Day 11 evidence integrity test`, `confidence=high`, blank `notes`, and the registered SHA-256. **Exported row inspection: PASS for the one displayed record.**

### Remaining limitations and follow-up

- Results demonstrate detection in controlled single-item/single-event tests, **not forensic chain-of-custody certification**, comprehensive security assurance, or production readiness. No full source-code audit was performed.
- Confirm Windows Security protections are enabled and investigate the earlier project-directory write/permission errors without disabling security controls.
- Review `.gitignore` and `git status` before committing; exclude `evidence_store/`, SQLite databases, backups, sensitive collected evidence and Python caches. Git status and final commit are **not yet evidenced**.
- Preserve screenshots and console outputs, including the failed permission test, successful negative tests and restoration; record any movement/renaming of originals.

## Additional findings and revised assessments

- **D11-F007: Independent hash comparison.** PowerShell independently recomputed the SHA-256 of the 54-byte stored object and matched the registered digest. **Confidence:** high for the observed single-object result.
- **D11-F008: Evidence modification detected.** Appending 18 bytes changed the object to 72 bytes; `verify` reported `MISMATCH` and one error. Restoring the backup returned zero errors. **Confidence:** high for this controlled negative/positive test.
- **D11-F009: Audit modification detected.** Altering `action` in sequence 1 on an isolated SQLite copy produced `AUDIT MISMATCH at event 1`; the evidence object itself still verified OK. **Confidence:** high for this single-event test; resistance to full-chain rewriting untested.
- **D11-F010: CSV contents inspected.** `Import-Csv` displayed the expected single evidence row and metadata. **Confidence:** high for the displayed row, not an exhaustive export audit.
- **D11-F011: Troubleshooting distinction.** The initial `Permission denied` result was not a hash mismatch; a later Python append and explicit `MISMATCH` established tamper detection. The subsequent `FileNotFoundError` occurred after the terminal restarted in `C:\Users\krypt`, rather than the Lab-Build directory.

**Revised conclusion:** Controlled evidence integrity, evidence tamper detection, restoration, CSV row inspection and isolated audit-event tamper detection all passed. Earlier statements that these tests had not been performed are superseded.
