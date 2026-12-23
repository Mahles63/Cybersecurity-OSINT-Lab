# Day 11: Python Evidence Tracker

**Project:** Cybersecurity & OSINT Lab  
**Analyst:** Mahlatse Lesley Seema  
**Activity date:** 23 December 2026  
**Environment:** Windows PowerShell; Python 3.14.11; `EVIDENCE_TRACKER.py` (last modified 22 December 2026 in the user's directory listing)  
**Project path:** `C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build`  

> **Evidence discipline:** This record is based on console output and screenshots shared during the session. The script's internal source code, database schema, and exported CSV rows were not independently reviewed. A successful test of one file does not establish forensic chain-of-custody certification or production readiness.

## Objective
Validate the Windows execution of an offline, standard-library-only evidence tracker: initialize storage, register a controlled test file, check its recorded SHA-256 integrity, and export an evidence inventory.

## Method and results
1. **Interpreter and CLI:** `py --version` reported `Python 3.14.11`. The working command `py .\EVIDENCE_TRACKER.py --help` displayed `init`, `add`, `list`, `verify`, and `export`.
2. **Initialization:** `py .\EVIDENCE_TRACKER.py init` eventually reported `Initialized ...\Lab-Build\evidence_store`. Directory inspection showed `objects` and `tracker.sqlite3` (20,480 bytes at inspection).
3. **Initial inventory:** `py .\EVIDENCE_TRACKER.py list` returned to the prompt without records displayed; consistent with an initially empty registry.
4. **Controlled test file:** Created `test_evidence_day11.txt` at `C:\Users\krypt\AppData\Local\Temp` via PowerShell `Set-Content`. `Get-Item` showed a 54-byte file at 5:19 PM on 23 December 2026.
5. **Registration:** The tracker returned `Registered EV-4A508429461A`, the SHA-256 hash below, and a stored-object location under `evidence_store\objects`.
6. **Verification:** `py .\EVIDENCE_TRACKER.py verify` reported `OK EV-4A508429461A` and `Verified 1 evidence item(s); errors: 0`.
7. **CSV export:** `py .\EVIDENCE_TRACKER.py export $csvFile` reported the registry exported to `C:\Users\krypt\AppData\Local\Temp\Day11_Evidence_Inventory.csv`. `Get-Item` showed a 398-byte file at 5:34 PM on 23 December 2026. **The CSV rows were not shown or checked in the provided session.**

## Registered evidence details
- **Evidence ID:** `EV-4A508429461A`
- **Case:** `DAY11-TEST`
- **Source descriptor:** `Local test file` (user-supplied label, not a URL)
- **Collector:** Mahlatse Lesley Seema
- **Description:** `Day 11 evidence integrity test`
- **Confidence supplied at registration:** `high` (analyst-entered metadata, not an independently established confidence score)
- **Test source file:** `C:\Users\krypt\AppData\Local\Temp\test_evidence_day11.txt`
- **Stored object:** `C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build\evidence_store\objects\EV-4A508429461A`
- **SHA-256 reported on registration:** `16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`

## Error and resolution log
| Stage | Observed error or condition | Action taken and outcome | Limitation |
|---|---|---|---|
| Initial script execution | `Python was not found; run without arguments to install from the Microsoft Store...` when using `python` | Ran `py --version`, obtaining `Python 3.14.11`; used `py` thereafter. | The `python` alias/PATH issue was bypassed, not conclusively repaired. |
| Wrong working directory | Python could not open `C:\Users\krypt\EVIDENCE_TRACKER.py` (`[Errno 2] No such file or directory`) | Changed to the verified `Lab-Build` directory and executed `py .\EVIDENCE_TRACKER.py --help` successfully. | None observed for that step. |
| First initialization | `[WinError 2] The system cannot find the file specified` referring to `...\Lab-Build\evidence_store` | User reported disabling Windows Security protection, then reran `init` and obtained success. | **Cause unconfirmed:** Windows Security causality is a user hypothesis; error text alone indicates a missing file/path. Protection should be re-enabled and a safe configuration investigated. |
| First test file path | `Set-Content` reported `DirectoryNotFoundException` under `...\Lab-Build\Day 11 Evidence Tracker\test_evidence_day11.txt` | Attempted a shorter path in project root; the user said the same error occurred. | Exact folder name/location and second full error were not captured. |
| Root file check | `Test-Path -LiteralPath ".\test_evidence_day11.txt"` returned `False` | Switched to the Windows temporary folder via `$testFile = Join-Path $env:TEMP "test_evidence_day11.txt"`; `Set-Content` and `Get-Item` succeeded. | Why writes under `Lab-Build` initially failed was not proven. |
| CSV export | No error observed | Export completed and file existence/size checked. | Column values and record consistency not yet inspected. |

## Outcome
**Completed:** CLI execution, storage initialization, controlled file registration, one-file verification with zero reported errors, and CSV file creation.  
**Pending:** Inspect CSV data; confirm Windows protection has been restored; establish the actual cause of earlier write failures; test repeatability and negative/tamper cases without endangering original evidence.

## Scope and trust notes
The tracker itself describes its function as `offline, stdlib-only; not a forensic custody certification.` The verification output is a tool-reported result. No independent recomputation of the hash or direct review of the audit chain was captured in the supplied outputs. Avoid describing this as a certified chain of custody.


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

## Final technical outcome

The tracker successfully registered a controlled 54-byte sample, verified its SHA-256, exported and displayed its CSV inventory row, detected deliberate modification of the stored object, verified restoration, and detected alteration of an isolated SQLite audit event. These outcomes supersede the earlier report's pending tamper and CSV checks. Documentation/Git publication and Windows protection confirmation remain open.
