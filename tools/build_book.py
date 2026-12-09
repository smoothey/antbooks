#!/usr/bin/env python3
"""Build the Kindle (EPUB) and print (PDF) files for a book, and check them.

Usage:
  python3 tools/build_book.py books/build-the-thing            # agreed chapters only
  python3 tools/build_book.py books/build-the-thing --all      # every paragraph, drafts too
  python3 tools/build_book.py books/build-the-thing --never ~/never.txt

What it does:
  1. Reads book.json (title, subtitle, author) and build.json (order, parts, figures).
  2. Reads each chapter, drops every <!-- comment --> (sources, markers, notes),
     and keeps only agreed paragraphs unless --all is given. A chapter goes in
     only when every paragraph in it is agreed (or with --all). The glossary and
     notes always go in.
  3. Puts each figure after the paragraph build.json names.
  4. Makes book.epub with pandoc (KDP takes EPUB for Kindle) and book-print.pdf
     (6 x 9 inch paperback trim) with Chromium, then runs the checks.
  5. Writes report.md: page count, words, chapters in and out, and any problem.

Output goes in <book>/build/out/, which git ignores: these files are never
committed and never uploaded from here. Uploading to KDP is Ant's job.

Nothing here carries an imprint, series name or pen name: Ant's name only.
--never takes a file outside the repo with words that must never appear in
print (one per line); the check says which chapter, never the word itself.
"""
import argparse, html, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = re.compile(r'<!--\s*p:\s*(\d+[a-z]?-\d+[a-z]?)\s*\|\s*(\w+)')
PLACEHOLDER = re.compile(r'\[(?:[A-Z][A-Z .,\'-]{3,}|FIGURE[^\]]*)\]|TO EXPAND|\bTODO\b|\bTBC\b')

# KDP paperback inside-margin minimums by page count (no bleed), in inches.
GUTTER = [(150, 0.375), (300, 0.5), (500, 0.625), (700, 0.75), (828, 0.875)]
INSIDE_IN, OUTSIDE_IN = 0.875, 0.625   # meets every row above
TRIM = (6.0, 9.0)


def strip_comments(text):
    return re.sub(r'<!--.*?-->', '', text, flags=re.S)


def read_chapter(path):
    """Split a chapter into its title and a list of blocks: (pid, state, markdown)."""
    raw = path.read_text(encoding='utf-8')
    lines = raw.split('\n')
    title = lines[0].lstrip('#').strip() if lines and lines[0].startswith('#') else path.stem
    blocks, pid, state, buf, in_comment = [], None, 'unmarked', [], False

    def flush():
        text = '\n'.join(buf).strip()
        if text:
            blocks.append((pid, state, text))
        buf.clear()

    for line in lines[1:]:
        if in_comment:
            if '-->' in line:
                in_comment = False
                line = line.split('-->', 1)[1]
            else:
                continue
        m = MARK.search(line)
        if m:
            flush()
            pid, state = m.group(1), m.group(2).lower()
        if '<!--' in line:
            before = line.split('<!--', 1)[0]
            rest = line.split('<!--', 1)[1]
            if '-->' not in rest:
                in_comment = True
            line = before + (strip_comments('<!--' + rest) if '-->' in rest else '')
        if not line.strip():
            # blank line ends a paragraph, but keeps lists and code together
            if buf and not (buf[-1].lstrip().startswith(('-', '*', '|', '```')) or in_code(buf)):
                flush()
            elif buf:
                buf.append('')
            continue
        buf.append(line)
    flush()
    return title, blocks


def in_code(buf):
    return sum(1 for l in buf if l.strip().startswith('```')) % 2 == 1


def chapter_heading(title):
    if ':' in title and title.lower().startswith(('chapter', 'closing')):
        label, name = title.split(':', 1)
        return label.strip(), name.strip()
    return '', title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('book', help='book folder, e.g. books/build-the-thing')
    ap.add_argument('--all', action='store_true', help='include draft paragraphs and unfinished chapters')
    ap.add_argument('--never', help='file outside the repo listing words that must never be printed')
    ap.add_argument('--no-pdf', action='store_true')
    args = ap.parse_args()

    book = (ROOT / args.book).resolve() if not Path(args.book).is_absolute() else Path(args.book)
    meta = json.loads((book / 'book.json').read_text())
    plan = json.loads((book / 'build.json').read_text())
    out = book / 'build' / 'out'
    if out.exists():
        shutil.rmtree(out)
    (out / 'figures').mkdir(parents=True)

    figs = {}
    for f in plan.get('figures', []):
        figs.setdefault(f['after'], []).append(f)
    always = set(plan.get('alwaysInclude', []))
    never = []
    if args.never:
        never = [w.strip() for w in Path(args.never).expanduser().read_text().splitlines() if w.strip()]

    md, report, problems = [], [], []
    included, left_out, placed = [], [], set()
    words = 0

    for group in plan['parts']:
        part_written = False
        for name in group['chapters']:
            path = book / 'chapters' / f'{name}.md'
            if not path.exists():
                problems.append(f'{name}: file missing')
                continue
            title, blocks = read_chapter(path)
            marked = [b for b in blocks if b[0]]
            states = {b[1] for b in marked}
            agreed_all = bool(marked) and states == {'agreed'}
            if not (args.all or agreed_all or name in always):
                n_ok = sum(1 for b in marked if b[1] == 'agreed')
                left_out.append(f'{name} ({n_ok} of {len(marked)} paragraphs agreed)')
                continue
            if group.get('part') and not part_written:
                label, pname = group['part'].split(':', 1)
                md.append(f'\n# {pname.strip()} {{.part .unnumbered data-label="{label.strip()}"}}\n')
                part_written = True
            label, cname = chapter_heading(title)
            attr = f' data-label="{label}"' if label else ''
            md.append(f'\n# {cname} {{.chapter .unnumbered{attr}}}\n')
            for pid, state, text in blocks:
                if pid and not args.all and state != 'agreed' and name not in always:
                    continue
                if PLACEHOLDER.search(text):
                    problems.append(f'{name} {pid or ""}: placeholder text left in')
                for w in never:
                    if re.search(r'\b' + re.escape(w) + r'\b', text, re.I):
                        problems.append(f'{name} {pid or ""}: a word on the never list')
                md.append(text + '\n')
                words += len(re.findall(r"[\w'’-]+", re.sub(r'[*_#>`|]', ' ', text)))
                for f in figs.get(pid, []):
                    src = book / 'figures' / f['file']
                    if not src.exists():
                        problems.append(f'{name}: figure {f["file"]} missing')
                        continue
                    shutil.copy(src, out / 'figures' / f['file'])
                    md.append(f'![{f["caption"]}](figures/{f["file"]})\n')
                    placed.add(f['file'])
            included.append(name)

    unplaced = [f['file'] for f in plan.get('figures', []) if f['file'] not in placed]
    head = (f"---\ntitle: \"{meta['title']}\"\nsubtitle: \"{meta['subtitle']}\"\n"
            f"author: \"{meta['author']}\"\nlang: en-GB\nrights: \"{plan.get('copyright', '')}\"\n---\n\n"
            f"# Copyright {{.unnumbered .unlisted .copyright}}\n\n{plan.get('copyright', '')}\n")
    (out / 'book.md').write_text(head + '\n'.join(md), encoding='utf-8')
    (out / 'print-body.md').write_text('\n'.join(md), encoding='utf-8')
    e = html.escape
    (out / 'front.html').write_text(
        f'<section class="titlepage"><p class="title">{e(meta["title"])}</p>'
        f'<p class="subtitle">{e(meta["subtitle"])}</p><p class="author">{e(meta["author"])}</p></section>\n'
        f'<section class="copyright"><p>{e(plan.get("copyright", ""))}</p></section>\n', encoding='utf-8')
    css = ROOT / 'tools' / 'book.css'

    # ---- Kindle: EPUB 3
    epub = out / 'book.epub'
    run(['pandoc', 'book.md', '-o', epub.name, '--toc', '--toc-depth=1', '--split-level=1',
         f'--css={css}', '--resource-path=.', '--metadata', f'title={meta["title"]}'], out)
    report_epub = check_epub(epub, problems)

    # ---- Print: 6 x 9 PDF through Chromium
    pages = None
    if not args.no_pdf:
        page_html = out / 'print.html'
        run(['pandoc', 'print-body.md', '-s', '-o', page_html.name, '--toc', '--toc-depth=1',
             f'--css={ROOT / "tools" / "print.css"}', '--embed-resources', '--resource-path=.',
             '--include-before-body=front.html', '--metadata', 'lang=en-GB',
             '--metadata', f'pagetitle={meta["title"]}'], out)
        pdf = out / 'book-print.pdf'
        make_pdf(page_html, pdf)
        pages = check_pdf(pdf, problems)

    # ---- Report
    report.append(f'# Build report: {meta["title"]}\n')
    report.append(f'Mode: {"every paragraph, drafts included" if args.all else "agreed chapters only"}.\n')
    report.append(f'- Chapters in ({len(included)}): {", ".join(included)}')
    report.append(f'- Left out ({len(left_out)}): {"; ".join(left_out) or "none"}')
    report.append(f'- Words printed: about {words:,}')
    report.append(f'- Figures placed: {len(placed)}; not placed (chapter left out or paragraph missing): {", ".join(unplaced) or "none"}')
    report.append(f'- Kindle file: {report_epub}')
    if pages is not None:
        report.append(f'- Print file: {pages} pages at {TRIM[0]:g} x {TRIM[1]:g} inches; inside margin {INSIDE_IN} in, outside {OUTSIDE_IN} in')
    report.append(f'\n## Problems ({len(problems)})\n')
    report.extend(f'- {p}' for p in problems) if problems else report.append('- none')
    (out / 'report.md').write_text('\n'.join(report) + '\n', encoding='utf-8')
    print('\n'.join(report))


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'failed: {" ".join(map(str, cmd))}\n{r.stderr}')
    for line in r.stderr.splitlines():
        if line.strip():
            print('  ' + line, file=sys.stderr)


def check_epub(epub, problems):
    with zipfile.ZipFile(epub) as z:
        size = epub.stat().st_size
        names = z.namelist()
    note = f'{size / 1024:,.0f} KB, {len(names)} files inside'
    if shutil.which('epubcheck'):
        r = subprocess.run(['epubcheck', str(epub)], capture_output=True, text=True)
        errors = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(('ERROR', 'FATAL'))]
        note += f'; epubcheck {"passed" if not errors else "found " + str(len(errors)) + " errors"}'
        problems.extend(f'epubcheck: {e[:200]}' for e in errors[:10])
    else:
        note += '; epubcheck not installed (pip install epubcheck), so not validated'
    return note


def make_pdf(page_html, pdf):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(page_html.as_uri(), wait_until='load')
        pg.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        b.close()


def check_pdf(pdf, problems):
    from pypdf import PdfReader
    r = PdfReader(str(pdf))
    n = len(r.pages)
    w, h = (float(x) / 72 for x in (r.pages[0].mediabox.width, r.pages[0].mediabox.height))
    if abs(w - TRIM[0]) > 0.01 or abs(h - TRIM[1]) > 0.01:
        problems.append(f'print: page size {w:.2f} x {h:.2f} in, not {TRIM[0]} x {TRIM[1]}')
    if not 24 <= n <= 828:
        problems.append(f'print: {n} pages; KDP paperback needs 24 to 828')
    need = next((g for top, g in GUTTER if n <= top), 0.875)
    if INSIDE_IN < need:
        problems.append(f'print: inside margin {INSIDE_IN} in is under the {need} in KDP asks for at {n} pages')
    unembedded = set()
    for page in r.pages:
        fonts = (page.get('/Resources') or {}).get('/Font') or {}
        for f in fonts.values():
            f = f.get_object()
            desc = f.get('/FontDescriptor')
            if f.get('/Subtype') == '/Type0':
                desc = f['/DescendantFonts'][0].get_object().get('/FontDescriptor')
            if desc is not None:
                d = desc.get_object()
                if not any(k in d for k in ('/FontFile', '/FontFile2', '/FontFile3')):
                    unembedded.add(str(f.get('/BaseFont')))
    if unembedded:
        problems.append(f'print: fonts not embedded: {", ".join(sorted(unembedded))}')
    return n


if __name__ == '__main__':
    main()
