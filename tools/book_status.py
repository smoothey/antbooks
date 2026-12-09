#!/usr/bin/env python3
"""Where the book stands, chapter by chapter, from the chapter files alone.

Usage:
  python3 tools/book_status.py books/build-the-thing           # a Markdown table
  python3 tools/book_status.py books/build-the-thing --json    # the same, as JSON

For each chapter file it counts paragraphs by their marker (PROCESS.md step 4:
agreed, reopened, draft), the words in agreed and not-yet-agreed text, whether a
polish list exists (polish/<chapter>.md), and open questions to Ant
(`<!-- q: SB-6 ... -->` tags; `<!-- q closed: ... -->` ones don't count).
Comments are never counted as words.

It also flags two files that share a chapter number, and a chapter with no
paragraph markers at all.

Tracked as SB-25: https://hub.smoothey.co.uk/dashboard#ref/SB-25
"""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = re.compile(r'<!--\s*p:\s*[^|>]+\|\s*(agreed|reopened|draft)\b', re.I)
OPEN_Q = re.compile(r'<!--\s*q\s*:', re.I)
COMMENT = re.compile(r'<!--.*?-->', re.S)
WORD = re.compile(r"[\w'’-]+")


def words(text):
    return len(WORD.findall(re.sub(r'[*_#>`|]', ' ', COMMENT.sub(' ', text))))


def chapter(path, polish_dir):
    raw = path.read_text(encoding='utf-8')
    lines = raw.split('\n')
    title = lines[0].lstrip('#').strip() if lines and lines[0].startswith('#') else path.stem
    body = '\n'.join(lines[1:])
    # Split the body at each paragraph marker; text before the first marker is unmarked.
    pieces = re.split(r'(?=<!--\s*p:)', body)
    counts, w = Counter(), Counter()
    for piece in pieces:
        m = MARK.match(piece.strip())
        state = m.group(1).lower() if m else 'unmarked'
        n = words(piece)
        if m:
            counts[state] += 1
        if n:
            w['agreed' if state == 'agreed' else 'not agreed'] += n
    marked = sum(counts.values())
    return {
        'file': path.stem,
        'number': path.stem.split('-', 1)[0],
        'title': title,
        'paragraphs': marked,
        'agreed': counts['agreed'],
        'reopened': counts['reopened'],
        'draft': counts['draft'],
        'wordsAgreed': w['agreed'],
        'wordsNotAgreed': w['not agreed'],
        'polishList': (polish_dir / f'{path.stem}.md').exists(),
        'openQuestions': len(OPEN_Q.findall(raw)),
        'state': ('no markers' if not marked else
                  'agreed' if counts['agreed'] == marked else
                  'draft' if counts['agreed'] == 0 else 'part agreed'),
    }


def status(book):
    rows = [chapter(p, book / 'polish') for p in sorted((book / 'chapters').glob('*.md'))]
    flags = []
    for num, n in Counter(r['number'] for r in rows).items():
        if n > 1:
            names = ', '.join(r['file'] for r in rows if r['number'] == num)
            flags.append(f'{n} files share number {num}: {names}')
    for r in rows:
        if r['state'] == 'no markers' and r['file'] not in ('98-glossary', '99-notes'):
            flags.append(f"{r['file']} has no paragraph markers, so none of it can count as agreed")
        if r['state'] == 'agreed' and not r['polishList'] and r['file'] not in ('98-glossary', '99-notes'):
            flags.append(f"{r['file']} is fully agreed but has no polish list yet")
    total = {k: sum(r[k] for r in rows) for k in ('paragraphs', 'agreed', 'reopened', 'draft',
                                                 'wordsAgreed', 'wordsNotAgreed', 'openQuestions')}
    total['chapters'] = len(rows)
    total['chaptersAgreed'] = sum(r['state'] == 'agreed' for r in rows)
    return {'rows': rows, 'total': total, 'flags': flags}


def table(s):
    t = s['total']
    out = ['| Chapter | State | Paragraphs agreed | Words agreed | Words to agree | Polish list | Open questions |',
           '|---|---|---|---|---|---|---|']
    for r in s['rows']:
        para = f"{r['agreed']} of {r['paragraphs']}" if r['paragraphs'] else '-'
        if r['reopened']:
            para += f" ({r['reopened']} reopened)"
        out.append(f"| {r['file']} | {r['state']} | {para} | {r['wordsAgreed']:,} | {r['wordsNotAgreed']:,} | "
                   f"{'yes' if r['polishList'] else '-'} | {r['openQuestions'] or '-'} |")
    out.append(f"| **Total** | {t['chaptersAgreed']} of {t['chapters']} agreed | {t['agreed']} of {t['paragraphs']} | "
               f"{t['wordsAgreed']:,} | {t['wordsNotAgreed']:,} | | {t['openQuestions']} |")
    out.append('')
    out.append('Flags:' if s['flags'] else 'Flags: none')
    out.extend(f'- {f}' for f in s['flags'])
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('book', help='book folder, e.g. books/build-the-thing')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args()
    book = Path(args.book) if Path(args.book).is_absolute() else ROOT / args.book
    if not (book / 'chapters').is_dir():
        sys.exit(f'no chapters folder in {book}')
    s = status(book)
    print(json.dumps(s, indent=1) if args.json else table(s))


if __name__ == '__main__':
    main()
