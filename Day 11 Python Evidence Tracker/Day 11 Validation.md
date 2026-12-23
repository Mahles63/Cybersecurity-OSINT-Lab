# Day 11: Python Evidence Tracker

## Validation Record

**Project:** Cybersecurity & OSINT Lab  
**Analyst:** Mahlatse Lesley Seema  
**Activity date:** 23 December 2026  
**Environment:** Windows PowerShell; Python 3.14.11; `EVIDENCE_TRACKER.py`  
**Project directory:** `C:\Users\krypt\Documents\Git\Cybersecurity & OSNIT Lab\Lab-Build`  
**Scope:** Offline, Python standard-library evidence tracker. Controlled functional validation, **not forensic chain-of-custody certification**.

## Validation objective

Confirm that the tracker can initialize storage, register and inventory a synthetic evidence item, independently match its SHA-256 digest, detect modification of stored evidence, restore the original bytes, and detect modification of an audit event in an isolated database copy.

## Test environment and baseline

- CLI subcommands observed: `init`, `add`, `list`, `verify`, `export`; `--root` selects an alternate tracker store.
- Storage: `evidence_store/objects/` and `evidence_store/tracker.sqlite3` (20,480 bytes at inspection).
- Database tables: `evidence`, `audit`, `sqlite_sequence`.
- Test evidence ID: `EV-4A508429461A`; case: `DAY11-TEST`; collector: Mahlatse Lesley Seema.
- Synthetic source: `%TEMP%\test_evidence_day11.txt`; stored object: `evidence_store/objects/EV-4A508429461A`.
- Original size: **54 bytes**; registered SHA-256: `16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`.

## Validation matrix

| ID | Validation | Observed result | Status |
|---|---|---|---|
| D11-V01 | CLI help | Five subcommands displayed | PASS |
| D11-V02 | Initialize SQLite storage | `Initialized ...\evidence_store`; objects directory and DB present | PASS |
| D11-V03 | Register synthetic evidence | `Registered EV-4A508429461A` and SHA-256 reported | PASS |
| D11-V04 | Baseline verification | `OK EV-4A508429461A`; `errors: 0` | PASS |
| D11-V05 | CSV export and row inspection | 398-byte CSV; `Import-Csv` displayed expected single row and metadata | PASS (one record) |
| D11-V06 | Independent SHA-256 comparison | PowerShell `Get-FileHash` matched registered digest | PASS |
| D11-V07 | Evidence tamper detection | File grew from 54 to 72 bytes; `MISMATCH ... file changed`; `errors: 1` | PASS |
| D11-V08 | Evidence restoration | Original backup restored; `OK ...`; `errors: 0` | PASS |
| D11-V09 | Audit record tamper detection | Isolated DB `action` modified; `AUDIT MISMATCH at event 1`; `errors: 1` | PASS |
| D11-V10 | Windows protection and write-error root cause | Cause not established; protection re-enable not confirmed | OPEN |
| D11-V11 | Git hygiene and commit | `.gitignore`, `git status`, commit not evidenced | OPEN |

## Evidence tamper detection procedure and results

1. Backed up stored object to `%TEMP%\EV-4A508429461A.backup`.
2. Python read test confirmed `Exists: True`, `File: True`, `Readable bytes: 54`.
3. `Get-FileHash -Algorithm SHA256` returned the original registered digest.
4. Python appended the bytes `\nDAY11_TAMPER_TEST`; file size became **72 bytes**.
5. `py .\EVIDENCE_TRACKER.py verify` reported:

```text
MISMATCH EV-4A508429461A: file changed
Verified 1 evidence item(s); errors: 1
```

6. Restored the backup with `Copy-Item -Force` and verified again:

```text
OK EV-4A508429461A
Verified 1 evidence item(s); errors: 0
```

**Assessment:** The tracker detected this controlled change and accepted the restored original. A previous `Add-Content` attempt led to a `Permission denied` verification error, not a proven hash mismatch; subsequent inspection found the original 54-byte file and matching hash. The Python append was the decisive negative test.

## Audit log tamper detection procedure and results

- Audit schema inspected using `PRAGMA table_info(audit)`:
  `seq` (INTEGER primary key), `event_time`, `action`, `evidence_id`, `details`, `prev_hash`, `event_hash` (TEXT).
- Original audit event: `seq=1`, `event_time=2026-12-23T15:21:08+00:00`, `action=ADD`, `evidence_id=EV-4A508429461A`.
- Genesis `prev_hash`: 64 zeros; `event_hash`: `63bf8a25c3ba438e6f6dd468771a3d4cdef2f1929cf0c97595fdee6a7600cb5d`.
- Original DB backed up to `%TEMP%\day11_tracker_backup.sqlite3`; testing used `%TEMP%\Day11_Audit_Tamper_Test\evidence_store`.
- Initial update with `WHERE id=?` failed (`no such column: id`); the correct primary key was `seq`.
- Updated **only the isolated copy** using `UPDATE audit SET action='MODIFIED' WHERE seq=1`.
- Ran `py .\EVIDENCE_TRACKER.py --root "$testRoot\evidence_store" verify`:

```text
OK EV-4A508429461A
AUDIT MISMATCH at event 1
Verified 1 evidence item(s); errors: 1
```

**Assessment:** Modification of the recorded audit action was detected while the stored evidence still passed verification. This establishes a single-event negative test, not resistance to an adversary who can rewrite the database and recompute all hashes.

## CSV validation

`Import-Csv -LiteralPath $csvFile | Format-List` displayed one record with `id=EV-4A508429461A`, `case_id=DAY11-TEST`, `original_name=test_evidence_day11.txt`, `stored_path=objects\EV-4A508429461A`, `sha256=16bae2b27fc62c456a9e96b489789146108c28453392a0ca5cded3a8f8877bfe`, `size_bytes=54`, `source=Local test file`, `collected_at=2026-12-23T15:21:08+00:00`, `recorded_at=2026-12-23T15:21:08+00:00`, `collector=Mahlatse Lesley Seema`, `description=Day 11 evidence integrity test`, `confidence=high`, and blank `notes`.

## Limitations and remaining actions

- Findings are based on shared terminal output and screenshots; no independent full source-code audit, multi-item test suite or forensic custody certification was conducted.
- Confirm Windows Security protection has been restored. Investigate earlier project-directory write errors and the `[Errno 13] Permission denied` incident without weakening system security.
- Before publication, inspect `git status` and `.gitignore`; exclude `evidence_store/`, SQLite DBs, evidence objects, backups, sensitive case information and `__pycache__/`.
- Preserve original screenshots and command outputs with accurate filenames and timestamps; avoid altering originals. A Git commit has **not** been confirmed.

## Validation conclusion

**Technical validation: PASS for the nine observed functional tests (D11-V01 through D11-V09).** The tracker demonstrated controlled evidence and audit tamper detection plus successful evidence restoration. **Overall lab closeout: PENDING** Windows security confirmation, repository review and final documentation/commit.
