"""Write grundgesetz/notes.json: transitional provisions of the Grundgesetz spent by their own time limits.

Run from the repository root (a sparse checkout of grundgesetz/ is enough), with standard-library Python 3.10+:

    python -X utf8 tools/constitution/notes.py --src DIR

What it does:

1. Fetches the Articles in STATUS from gesetze-im-internet.de (Bundesministerium der Justiz) into DIR (unless
   already there).
2. Checks that each entry's `quote` (the words that set its time limit) is in its Article's text there (tags removed,
   whitespace normalised), and that each note in NOTES is printed on its Article's page. It stops if any is not.
3. Writes grundgesetz/notes.json: {"status": [...], "notes": [...]}. A provision is "spent" when the period its own
   words allow has ended; `date` is the first day after it. The words stay in the Grundgesetz as printed.
"""
import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path.cwd()
GII = 'https://www.gesetze-im-internet.de/gg/art_{}.html'
BY = 'its own time limit'
STATUS = [
    ('117', 'Art. 117 Abs. 1', '1953-04-01', 'jedoch nicht länger als bis zum 31. März 1953'),
    ('143', 'Art. 143 Abs. 1', '1993-01-01', 'kann längstens bis zum 31. Dezember 1992 von Bestimmungen dieses Grundgesetzes abweichen'),
    ('143', 'Art. 143 Abs. 2', '1996-01-01', 'Abweichungen von den Abschnitten II, VIII, VIIIa, IX, X und XI sind längstens bis zum 31. Dezember 1995 zulässig'),
    ('143c', 'Art. 143c', '2020-01-01', 'Den Ländern stehen ab dem 1. Januar 2007 bis zum 31. Dezember 2019'),
    ('143d', 'Art. 143d Abs. 2', '2020-01-01', 'für den Zeitraum 2011 bis 2019 Konsolidierungshilfen aus dem Haushalt des Bundes'),
    ('143e', 'Art. 143e Abs. 1', '2021-01-01', 'längstens bis zum 31. Dezember 2020 in Auftragsverwaltung durch die Länder'),
    ('143g', 'Art. 143g', '2020-01-01', 'Für die Regelung der Steuerertragsverteilung, des Länderfinanzausgleichs und der Bundesergänzungszuweisungen bis zum 31. Dezember 2019'),
]
NOTES = [('117', 'Art. 117 Abs. 1', 'Art. 117 Abs. 1: Wirksam gem. BVerfGE v. 18.12.1953, 1954 I 10')]


def page_text(f: Path) -> str:
    t = f.read_bytes().decode('iso-8859-1')
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=Path)
    a = ap.parse_args()
    a.src.mkdir(parents=True, exist_ok=True)
    texts = {}
    for art in sorted({s[0] for s in STATUS} | {n[0] for n in NOTES}):
        f = a.src / f'art_{art}.html'
        if not f.exists():
            req = urllib.request.Request(GII.format(art), headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=60) as r:
                f.write_bytes(r.read())
        texts[art] = page_text(f)
    status, notes = [], []
    for art, prov, day, quote in STATUS:
        if quote not in texts[art]:
            sys.exit(f'{prov}: quote not found')
        status.append({'provision': prov, 'state': 'spent', 'by': BY, 'date': day, 'source': GII.format(art),
                       'quote': quote})
    for art, prov, note in NOTES:
        if note not in texts[art]:
            sys.exit(f'{prov}: note not found')
        notes.append({'provision': prov, 'note': note, 'source': GII.format(art)})
    print(f'{len(status)}/{len(STATUS)} time limits and {len(notes)}/{len(NOTES)} notes found on gesetze-im-internet.de')
    (ROOT / 'grundgesetz' / 'notes.json').write_text(
        json.dumps({'status': status, 'notes': notes}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
