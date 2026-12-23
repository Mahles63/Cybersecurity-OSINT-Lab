# Day 11: Python Evidence Tracker

**Project:** Cybersecurity & OSINT Lab  
**Analyst:** Mahlatse Lesley Seema  
**Activity date:** 23 December 2026  
**Environment:** Windows PowerShell; Python 3.14.11; `EVIDENCE_TRACKER.py` (last modified 22 December 2026 in the user's directory listing)  
**Project path:** `C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build`  

> **Evidence discipline:** This record is based on console output and screenshots shared during the session. The script's internal source code, database schema, and exported CSV rows were not independently reviewed. A successful test of one file does not establish forensic chain-of-custody certification or production readiness.

## Working notes
- The executable is `EVIDENCE_TRACKER.py` (8,212 bytes in the supplied `Get-Item` output).
- Python was available through the launcher `py` even though calling `python` previously produced a Microsoft Store alias message.
- The script exposes five operations: `init`, `add`, `list`, `verify` and `export`, with optional `--root` (default `evidence_store`).
- `add --help` showed one positional `file` argument and optional `--case`, `--source`, `--collector`, `--description`, `--notes`, `--confidence {unassessed,low,medium,high}`, and `--collected-at` (ISO 8601 timestamp including timezone; defaults to current UTC).
- Initialization created `evidence_store\objects` and `evidence_store\tracker.sqlite3`.
- The first `list` operation produced no visible records. This was before registration.
- The successful test file was placed in `%TEMP%` after attempted writes within the project failed.
- Registration used the `$testFile` variable in the same PowerShell session, preserving the confirmed full path.
- `verify` reported `OK EV-4A508429461A` and `Verified 1 evidence item(s); errors: 0`.
- The export command requires a single positional `output` argument.

## Commands confirmed in the session
```powershell
py --version
cd "C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build"
Get-Item .\EVIDENCE_TRACKER.py
py .\EVIDENCE_TRACKER.py --help
py .\EVIDENCE_TRACKER.py init
Get-ChildItem .\evidence_store -Recurse
py .\EVIDENCE_TRACKER.py list
py .\EVIDENCE_TRACKER.py add --help
$testFile = Join-Path $env:TEMP "test_evidence_day11.txt"
Set-Content -LiteralPath $testFile -Value "Day 11 Evidence Tracker integrity verification test." -ErrorAction Stop
Get-Item -LiteralPath $testFile
py .\EVIDENCE_TRACKER.py add --case "DAY11-TEST" --source "Local test file" --collector "Mahlatse Lesley Seema" --description "Day 11 evidence integrity test" --confidence high $testFile
py .\EVIDENCE_TRACKER.py verify
py .\EVIDENCE_TRACKER.py export --help
$csvFile = Join-Path $env:TEMP "Day11_Evidence_Inventory.csv"
py .\EVIDENCE_TRACKER.py export $csvFile
Get-Item -LiteralPath $csvFile
```

## Troubleshooting lessons
1. Use the actual launcher and working directory before diagnosing a missing script.
2. Confirm a file or folder with `Get-Item` / `Test-Path` instead of inferring it from a planned path.
3. Prefer a controlled, non-sensitive sample for the first evidence-tracking test.
4. Never treat temporarily disabling Windows Security as an acceptable permanent fix. The user reported doing so once; the exact responsible protection feature remains unknown. Turn it back on and diagnose controlled-folder access or permissions if needed.
5. Don't infer CSV contents from its successful creation. Review it before making completeness claims.

## Remaining checks
```powershell
Import-Csv -LiteralPath $csvFile | Format-List
```
Confirm the CSV contains `EV-4A508429461A` and expected metadata. This command was proposed but its output has **not** yet been provided.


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

## Additional reproducible test commands

Run from the `Lab-Build` directory. These commands describe the tests already performed; **do not repeat destructive steps on original evidence**.

```powershell
$evidencePath = '.\evidence_store\objects\EV-4A508429461A'
$backupPath = Join-Path $env:TEMP 'EV-4A508429461A.backup'
Copy-Item -LiteralPath $evidencePath -Destination $backupPath -ErrorAction Stop
Get-FileHash -LiteralPath $evidencePath -Algorithm SHA256
py -c "from pathlib import Path; p=Path('evidence_store/objects/EV-4A508429461A'); f=p.open('ab'); f.write(b'\nDAY11_TAMPER_TEST'); f.close(); print('Modified size:',p.stat().st_size)"
py .\EVIDENCE_TRACKER.py verify
Copy-Item -LiteralPath $backupPath -Destination $evidencePath -Force -ErrorAction Stop
py .\EVIDENCE_TRACKER.py verify
```

Audit modification was done on a **separate copy**, never on the production database:

```powershell
$testRoot = Join-Path $env:TEMP 'Day11_Audit_Tamper_Test'
$testDb = Join-Path $testRoot 'evidence_store\tracker.sqlite3'
py -c "import sqlite3,sys; c=sqlite3.connect(sys.argv[1]); print(list(c.execute('PRAGMA table_info(audit)'))); c.close()" "$testDb"
py -c "import sqlite3,sys; c=sqlite3.connect(sys.argv[1]); c.execute('UPDATE audit SET action=? WHERE seq=?',('MODIFIED',1)); c.commit(); c.close()" "$testDb"
py .\EVIDENCE_TRACKER.py --root "$testRoot\evidence_store" verify
```

**Expected observed negative-test output:** `AUDIT MISMATCH at event 1`; `errors: 1`. For a fresh rerun, first recreate the isolated copy and verify its baseline. Do not run the SQL update against `evidence_store\tracker.sqlite3`.
