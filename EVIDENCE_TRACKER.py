#!/usr/bin/env python3
"""OSINT lab evidence tracker: offline, stdlib-only; not a forensic custody certification."""
import argparse
import csv
import hashlib
import json
import shutil
import sqlite3
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = '''
CREATE TABLE IF NOT EXISTS evidence (
 id TEXT PRIMARY KEY, case_id TEXT NOT NULL, original_name TEXT NOT NULL,
 stored_path TEXT NOT NULL, sha256 TEXT NOT NULL, size_bytes INTEGER NOT NULL,
 source TEXT NOT NULL, collected_at TEXT NOT NULL, recorded_at TEXT NOT NULL,
 collector TEXT NOT NULL, description TEXT NOT NULL, confidence TEXT NOT NULL,
 notes TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit (
 seq INTEGER PRIMARY KEY AUTOINCREMENT, event_time TEXT NOT NULL,
 action TEXT NOT NULL, evidence_id TEXT NOT NULL, details TEXT NOT NULL,
 prev_hash TEXT NOT NULL, event_hash TEXT NOT NULL
);'''
CONFIDENCE = ('unassessed', 'low', 'medium', 'high')

def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def paths(root):
    root = root.resolve()
    return root, root / 'tracker.sqlite3', root / 'objects'

def database(root, create=False):
    root, dbfile, objects = paths(root)
    if create:
        root.mkdir(parents=True, exist_ok=True)
        objects.mkdir(exist_ok=True)
    if not dbfile.is_file() and not create:
        raise ValueError('Tracker is not initialized. Run: init')
    conn = sqlite3.connect(dbfile)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys=ON')
    if create:
        conn.executescript(SCHEMA)
    return conn, root, objects

def audit(conn, action, evidence_id, details):
    prev = conn.execute('SELECT event_hash FROM audit ORDER BY seq DESC LIMIT 1').fetchone()
    prev_hash = prev['event_hash'] if prev else '0' * 64
    timestamp = utc_now()
    serialized = json.dumps(details, sort_keys=True, separators=(',', ':'))
    payload = json.dumps([timestamp, action, evidence_id, serialized, prev_hash], separators=(',', ':'))
    event_hash = hashlib.sha256(payload.encode()).hexdigest()
    conn.execute('INSERT INTO audit(event_time,action,evidence_id,details,prev_hash,event_hash) VALUES(?,?,?,?,?,?)',
                 (timestamp, action, evidence_id, serialized, prev_hash, event_hash))

def add(args):
    source_file = Path(args.file).expanduser().resolve(strict=True)
    if not source_file.is_file():
        raise ValueError('Input must be a regular file')
    if not args.source.strip():
        raise ValueError('--source is required')
    conn, root, objects = database(Path(args.root))
    if source_file == root / 'tracker.sqlite3' or objects in source_file.parents:
        raise ValueError('Cannot ingest tracker database or managed evidence files')
    evidence_id = 'EV-' + uuid.uuid4().hex[:12].upper()
    target = objects / evidence_id
    original_hash = digest(source_file)
    shutil.copyfile(source_file, target)
    stored_hash = digest(target)
    if original_hash != stored_hash or source_file.stat().st_size != target.stat().st_size:
        target.unlink(missing_ok=True)
        raise ValueError('Copy mismatch: evidence not registered')
    collected = args.collected_at or utc_now()
    try:
        parsed = datetime.fromisoformat(collected.replace('Z', '+00:00'))
        if parsed.tzinfo is None:
            raise ValueError('Timezone required')
    except ValueError as err:
        target.unlink(missing_ok=True)
        raise ValueError('--collected-at needs ISO 8601 date/time with timezone') from err
    row = (evidence_id, args.case, source_file.name, str(target.relative_to(root)),
           stored_hash, target.stat().st_size, args.source, collected, utc_now(),
           args.collector, args.description, args.confidence, args.notes)
    try:
        with conn:
            conn.execute('INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)', row)
            audit(conn, 'ADD', evidence_id, {'sha256': stored_hash, 'case': args.case,
                                            'source': args.source, 'stored_path': row[3]})
    except Exception:
        target.unlink(missing_ok=True)
        raise
    print(f'Registered {evidence_id}\nSHA-256: {stored_hash}\nStored: {target}')

def list_items(args):
    conn, _, _ = database(Path(args.root))
    query = 'SELECT id,case_id,original_name,sha256,confidence,recorded_at FROM evidence'
    params = ()
    if args.case:
        query += ' WHERE case_id=?'
        params = (args.case,)
    for row in conn.execute(query + ' ORDER BY recorded_at, id', params):
        print(' | '.join(str(v) for v in row))

def verify(args):
    conn, root, _ = database(Path(args.root))
    errors = 0; checked = 0
    for row in conn.execute('SELECT * FROM evidence ORDER BY id'):
        checked += 1
        file = root / row['stored_path']
        if not file.is_file():
            print(f'MISSING {row["id"]}: {file}')
            errors += 1
        elif digest(file) != row['sha256'] or file.stat().st_size != row['size_bytes']:
            print(f'MISMATCH {row["id"]}: file changed')
            errors += 1
        else:
            print(f'OK {row["id"]}')
    prev = '0' * 64
    for row in conn.execute('SELECT * FROM audit ORDER BY seq'):
        payload = json.dumps([row['event_time'], row['action'], row['evidence_id'],
                              row['details'], row['prev_hash']], separators=(',', ':'))
        expected = hashlib.sha256(payload.encode()).hexdigest()
        if row['prev_hash'] != prev or row['event_hash'] != expected:
            print(f'AUDIT MISMATCH at event {row["seq"]}')
            errors += 1
        prev = row['event_hash']
    print(f'Verified {checked} evidence item(s); errors: {errors}')
    return 1 if errors else 0

def export(args):
    conn, _, _ = database(Path(args.root))
    output = Path(args.output).expanduser().resolve()
    if output.exists():
        raise ValueError('Output exists; choose a new filename')
    rows = conn.execute('SELECT * FROM evidence ORDER BY recorded_at,id')
    columns = [desc[0] for desc in rows.description]
    with output.open('w', encoding='utf-8', newline='') as fp:
        writer = csv.writer(fp); writer.writerow(columns)
        writer.writerows(rows)
    print(f'Exported evidence register to {output}')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='evidence_store', help='Local tracker directory (default: evidence_store)')
    command = parser.add_subparsers(dest='command', required=True)
    command.add_parser('init', help='Create storage and database')
    pa = command.add_parser('add', help='Copy and register evidence')
    pa.add_argument('file'); pa.add_argument('--case', required=True)
    pa.add_argument('--source', required=True, help='Source URL or collection origin')
    pa.add_argument('--collector', required=True)
    pa.add_argument('--description', default=''); pa.add_argument('--notes', default='')
    pa.add_argument('--confidence', choices=CONFIDENCE, default='unassessed')
    pa.add_argument('--collected-at', help='ISO 8601 timestamp including timezone; defaults to now UTC')
    pl = command.add_parser('list', help='List items'); pl.add_argument('--case')
    command.add_parser('verify', help='Check file hashes and audit hash chain')
    pe = command.add_parser('export', help='Export evidence as CSV'); pe.add_argument('output')
    args = parser.parse_args()
    try:
        if args.command == 'init':
            conn, root, _ = database(Path(args.root), create=True)
            conn.close(); print(f'Initialized {root}')
        elif args.command == 'add': add(args)
        elif args.command == 'list': list_items(args)
        elif args.command == 'verify': return verify(args)
        elif args.command == 'export': export(args)
    except (OSError, ValueError, sqlite3.Error) as err:
        print('ERROR:', err, file=sys.stderr)
        return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
