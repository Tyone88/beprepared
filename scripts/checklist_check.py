#!/usr/bin/env python3
"""Daily client checklist check for the beprepared skill.

Reads only. For every client in the clients list (clients with work under way,
kept by the coordinator) it finds the workboard section
"## Final goal and checklist" in that client's notes folder and flags:
  NO CHECKLIST   work under way and no checklist section (or no notes folder)
  NOT APPROVED   final goal not yet approved by the account lead: a draft heading,
                 or an "Approved by" line that is empty, a placeholder, or says
                 not yet, pending or waiting
  STALE          "Last checked" more than 3 working days ago, or missing
  PAST DUE       an open item whose due date has passed
  CHASE          a client-owned open item past its due date and waiting more than
                 3 working days since its "asked:" date (else its due date); never
                 before the due date, since a client may have agreed terms such as
                 30 days to pay
  NO EVIDENCE    a ticked item with no proof
  BLOCKED        an open item marked BLOCKED
Working days are Monday to Friday; public holidays are not counted out.
Prints one block per client and a last SUMMARY line. Never writes anything.

Usage:
  python3 checklist_check.py --notes DIR [--clients FILE] [--today YYYY-MM-DD]

  --notes    folder holding one subfolder per client; any .md file in a client's
             subfolder can hold the checklist section
  --clients  the clients list, one "notes folder name | working session" per line
             (default: examples/clients.txt in the skill folder)
  --today    check as of this date (default: today)
"""
import argparse
import datetime as dt
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CLIENTS = os.path.join(os.path.dirname(HERE), 'examples', 'clients.txt')

SECTION = re.compile(r'^#{1,6}\s+Final goal and checklist\b(.*)$', re.I)
HEADING = re.compile(r'^(#{1,6})\s+(.*)$')
INNER = re.compile(r'phase|final goal met|standard mode b|archived', re.I)
SKIP = re.compile(r'archived|standard mode b', re.I)
ITEM = re.compile(r'^\s*[-*]\s+\[( |x|X)\]\s+(.*)$')
ISO = re.compile(r'(20\d\d-\d\d-\d\d)')
# "**Approved by:** ..." and also "**Approved by <anyone>:** ..."
APPROVED = re.compile(r'^\s*\*\*Approved by\b[^*]*?:\*\*\s*(.*)$', re.I)
NOT_YET = re.compile(r'^(not|no|pending|waiting|draft)\b')


def working_days_after(start, end):
    """Weekdays after start, up to and including end."""
    n, d = 0, start
    while d < end:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def to_date(text):
    m = ISO.search(text or '')
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None


def is_placeholder(value):
    v = (value or '').strip()
    return not v or (v.startswith('[') and v.endswith(']')) or v.lower() in ('none', 'tbc', 'todo', '-')


def not_approved(value):
    v = (value or '').strip().lower()
    return is_placeholder(value) or bool(NOT_YET.match(v))


def read_clients(path):
    rows = []
    for line in open(path, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = [p.strip() for p in line.split('|')]
        rows.append({'folder': parts[0], 'session': parts[1] if len(parts) > 1 else '?'})
    return rows


def find_section(folder):
    """Return (file, heading_rest, lines) for the first workboard note holding the section."""
    files = sorted(glob.glob(os.path.join(folder, '**', '*.md'), recursive=True))
    for f in files:
        try:
            lines = open(f, encoding='utf-8').read().split('\n')
        except (OSError, UnicodeDecodeError):
            continue
        for i, line in enumerate(lines):
            m = SECTION.match(line)
            if not m:
                continue
            level = len(line) - len(line.lstrip('#'))
            body = []
            for nxt in lines[i + 1:]:
                h = HEADING.match(nxt)
                if h and len(h.group(1)) <= level and not INNER.search(h.group(2)):
                    break
                body.append(nxt)
            return f, m.group(1), body
    return None, None, None


def parse_fields(rest):
    fields = {}
    for part in rest:
        p = part.strip()
        low = p.lower()
        if low.startswith('blocked'):
            fields['blocked'] = p.split(':', 1)[1].strip() if ':' in p else p
        elif low.startswith('done'):
            fields['done'] = p[4:].strip(' :')
        elif ':' in p:
            k, v = p.split(':', 1)
            fields[k.strip().lower()] = v.strip()
    return fields


def check_client(row, notes, today):
    folder = os.path.join(notes, row['folder'])
    out = {'name': row['folder'], 'session': row['session'], 'flags': [], 'done': 0, 'total': 0, 'file': None}
    if not os.path.isdir(folder):
        out['flags'].append(('NO CHECKLIST', 'no notes folder ' + row['folder']))
        return out
    f, head_rest, body = find_section(folder)
    if f is None:
        out['flags'].append(('NO CHECKLIST', 'work under way and no "Final goal and checklist" section; run beprepared steps 3, 4, 10 and 11'))
        return out
    out['file'] = os.path.relpath(f, notes)
    approved = None
    last_checked = None
    skipping = False
    for line in body:
        h = HEADING.match(line)
        if h:
            skipping = bool(SKIP.search(h.group(2)))
            continue
        if line.strip() == '---':
            continue
        m_ap = APPROVED.match(line)
        if m_ap:
            approved = m_ap.group(1)
        if '**Last checked:**' in line:
            last_checked = to_date(line.split('**Last checked:**', 1)[1])
        if skipping:
            continue
        m = ITEM.match(line)
        if not m:
            continue
        ticked = m.group(1).lower() == 'x'
        parts = [p.strip() for p in m.group(2).split('|')]
        text = parts[0]
        fields = parse_fields(parts[1:])
        client = text.upper().startswith('CLIENT') or fields.get('owner', '').upper().startswith('CLIENT')
        short = (text[:90] + '...') if len(text) > 90 else text
        owner = fields.get('owner', '?')
        out['total'] += 1
        if ticked:
            out['done'] += 1
            if is_placeholder(fields.get('evidence')):
                out['flags'].append(('NO EVIDENCE', f'{short} (owner {owner})'))
            continue
        if 'blocked' in fields:
            out['flags'].append(('BLOCKED', f'{short}: {fields["blocked"]}'))
        due = to_date(fields.get('due'))
        asked = to_date(fields.get('asked'))
        if client and not (due and due >= today):
            # never chase before the due date; after it, count from when we asked (else from the due date)
            start = asked or due
            if start and start <= today and working_days_after(start, today) > 3:
                since = 'asked ' if asked else 'due '
                out['flags'].append(('CHASE', f'{short} (owner {owner}, {since}{start}, {working_days_after(start, today)} working days)'))
                continue
        if due and due < today:
            out['flags'].append(('PAST DUE', f'{short} (owner {owner}, due {due})'))
    head = (head_rest or '').lower()
    if 'draft' in head or 'waiting' in head or not_approved(approved):
        out['flags'].insert(0, ('NOT APPROVED', 'final goal and checklist not yet approved by the account lead'))
    if last_checked is None or working_days_after(last_checked, today) > 3:
        when = str(last_checked) if last_checked else 'no date'
        out['flags'].insert(0, ('STALE', f'last checked {when}; the working session updates it the day anything moves'))
    return out


def main():
    ap = argparse.ArgumentParser(description='Daily client checklist check for the beprepared skill. Reads only.')
    ap.add_argument('--notes', required=True, help='folder holding one subfolder per client')
    ap.add_argument('--clients', default=DEFAULT_CLIENTS, help='clients list (default: examples/clients.txt in the skill folder)')
    ap.add_argument('--today', help='check as of this date, YYYY-MM-DD (default: today)')
    a = ap.parse_args()
    if not os.path.isdir(a.notes):
        sys.exit(f'No notes folder: {a.notes}')
    if not os.path.isfile(a.clients):
        sys.exit(f'No clients list: {a.clients}')
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    rows = read_clients(a.clients)
    counts = {}
    for row in rows:
        r = check_client(row, a.notes, today)
        state = f'{r["done"]} of {r["total"]} done' if r['file'] else 'no checklist'
        print(f'{r["name"]} (session {r["session"]}): {state}' + (f', {r["file"]}' if r['file'] else ''))
        for kind, detail in r['flags']:
            counts[kind] = counts.get(kind, 0) + 1
            print(f'  - {kind}: {detail}')
        if not r['flags']:
            print('  - all clear')
    order = ['NO CHECKLIST', 'NOT APPROVED', 'STALE', 'PAST DUE', 'CHASE', 'NO EVIDENCE', 'BLOCKED']
    parts = [f'{counts[k]} {k.lower()}' for k in order if counts.get(k)]
    print(f'SUMMARY CHECKLISTS {today}: {len(rows)} clients; ' + ('; '.join(parts) if parts else 'all clear'))


if __name__ == '__main__':
    main()
