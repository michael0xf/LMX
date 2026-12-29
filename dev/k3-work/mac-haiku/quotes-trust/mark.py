#!/usr/bin/env python3
# mark.py (mac-haiku, 30 December 2026, for mac-sonnet): the trust of every quotation of quotes.tsv.
# Output quotes-trust.tsv next to this file: the six columns of quotes.tsv and trust, one of
#   «его слова (журнал)» | «его слова, записаны агентом из чата» | «фраза книги» | «не проверено»
# Order for each row:
#  journal quote lines («>» in build/texts/journal): the line is found by the quotation's text when the stated line does not hold it;
#    1) a book phrase → «фраза книги»; 2) the author named in before or in the record's header and first lines → «его слова (журнал)»;
#    3) otherwise «не проверено».
#  other journal rows: an explicit author date on the line → «его слова (журнал)»; else a book phrase or «не проверено».
#  ```text blocks of the journal, added as rows where the 600 characters before name an author → «его слова (журнал)».
#  DECISIONS and pages: 1) a book phrase → «фраза книги»; 2) the block of DECISIONS that starts with «**Слова автора» → «его слова, записаны агентом из чата»;
#    or an attribution word (автор, Автор, Слова автора, The author, His words, word for word) and a date (число и месяц, или ISO)
#    in the before column (240 characters) or in the heading of the section → «его слова, записаны агентом из чата»; 3) otherwise «не проверено».
import pathlib, re, collections

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
QUOTES = ROOT / 'dev/k3-work/texts/book-sources/quotes.tsv'
JOURNAL = ROOT / 'build/texts/journal'
DECISIONS = ROOT / 'docs/DECISIONS.md'
BOOK = sorted((ROOT / 'html').glob('LMX_*.md'))
OUT = HERE / 'quotes-trust.tsv'

JOUR = '«его слова (журнал)»'
AGENT = '«его слова, записаны агентом из чата»'
BOOKT = '«фраза книги»'
OPEN = '«не проверено»'

ATTRIBUTION = re.compile(r'(?i)\bавтор(а|у|ом)?\b|\bauthor\b|Источник:[^\n]{0,80}автора')
JOURNAL_MARK = re.compile(r'(?i)(автор[а-яё]*,?\s*\d{1,2}\s+[^\W\d_]+|автор[а-яё]*,\s*\d{4}-\d{2}-\d{2}|\b(автор|author)\b.*\b(дословно|verbatim)\b)')
ATTR_WORD = re.compile(r'(?i)(\bавтор|\bthe author\b|\bhis words\b|word for word|слова автора)')
DATE_WORD = re.compile(r'(?i)(\d{1,2}\s+(января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря)|\d{4}-\d{2}-\d{2}|(january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{1,2})')
BLOCK_NAMES = re.compile(r'(?i)\b(автор|author|реплик|уточнени|дословно)')

def norm(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = s.replace('`', '').replace('*', '')
    return re.sub(r'\s+', ' ', s).strip()

def norm_quote(s):
    s = norm(s)
    return s[:-1].rstrip() if s.endswith('.') else s

def clean(s):
    return s.replace('\t', ' ').replace('\r', ' ').replace('\n', ' ')

book_text = ' '.join(norm(p.read_text(encoding='utf-8', errors='replace').replace('\n', ' ')) for p in BOOK)

def in_book(quotation):
    q = norm_quote(quotation)
    if len(q) >= 20 and q in book_text:
        return True
    return any(len(norm_quote(x)) >= 20 and norm_quote(x) in book_text for x in re.findall(r'«([^»]+)»', quotation))

def decisions_blocks():
    blocks, head, body = [], '', []
    for ln in DECISIONS.read_text(encoding='utf-8', errors='replace').splitlines():
        if ln.startswith(('**', '#', '<a ')) or ln.strip() == '':
            blocks.append((head, body))
            head, body = ln, []
        else:
            body.append(ln)
    blocks.append((head, body))
    return [(h, norm(' '.join([h] + b))) for h, b in blocks]

DEC_BLOCKS = decisions_blocks()

def containing_block(quotation):
    q = norm_quote(quotation)
    pieces = [x for x in (norm_quote(p) for p in re.findall(r'«([^»]+)»', quotation)) if len(x) >= 20]
    for head, text in DEC_BLOCKS:
        if (len(q) >= 20 and q in text) or any(x in text for x in pieces):
            return head
    return None

FILE_LINES = {}
def file_lines(path):
    if path not in FILE_LINES:
        try:
            FILE_LINES[path] = (ROOT / path).read_text(encoding='utf-8', errors='replace').split('\n')
        except OSError:
            FILE_LINES[path] = []
    return FILE_LINES[path]

def section_header(path, quotation, stated_line):
    # the heading above the line that holds the quotation (found by its text; the stated line when the text is not found)
    lines = file_lines(path)
    key = norm_quote(quotation)[:40]
    idx = None
    if key:
        for i, ln in enumerate(lines):
            if key in norm(ln):
                idx = i
                break
    if idx is None and 1 <= stated_line <= len(lines):
        idx = stated_line - 1
    if idx is None:
        return ''
    s = idx
    while s > 0 and not lines[s].startswith('#'):
        s -= 1
    return lines[s] if lines[s].startswith('#') else ''

JOURNAL_LINES = {}
def journal_lines(name):
    if name not in JOURNAL_LINES:
        JOURNAL_LINES[name] = (JOURNAL / name).read_text(encoding='utf-8', errors='replace').split('\n')
    return JOURNAL_LINES[name]

def is_quote_line(name, lineno):
    lines = journal_lines(name)
    return 1 <= lineno <= len(lines) and lines[lineno - 1].lstrip().startswith('>')

def find_quote_line(name, quotation):
    # the first line starting with «>» whose text holds the start of the quotation; None if not found
    key = norm_quote(quotation)[:40]
    if len(key) < 10:
        return None
    for i, ln in enumerate(journal_lines(name)):
        if ln.lstrip().startswith('>') and key in norm(ln):
            return i + 1
    return None

def record_text(name, lineno):
    lines = journal_lines(name)
    s = lineno - 1
    while s > 0 and not lines[s].startswith('#'):
        s -= 1
    return ' '.join(lines[s:s + 4])

CORRECTED = []

def classify_journal(r):
    name, quote, before = r[1], r[5], r[4]
    lineno = int(r[2]) if r[2].isdigit() else 0
    lines = journal_lines(name)
    near = any(norm_quote(quote)[:40] in norm(x) for x in lines[max(0, lineno - 3):lineno + 2]) if lineno else False
    if not (is_quote_line(name, lineno) and near):
        found = find_quote_line(name, quote)
        if found is not None:
            CORRECTED.append(f'{name}:{r[2]} -> {found}')
            lineno = found
    if is_quote_line(name, lineno):
        if in_book(quote):
            return BOOKT
        if ATTRIBUTION.search(before + ' ' + record_text(name, lineno)):
            return JOUR
        return OPEN
    if JOURNAL_MARK.search(before + ' ' + quote):
        return JOUR
    return BOOKT if in_book(quote) else OPEN

def classify_page(r, decisions):
    quote, before = r[5], r[4]
    if in_book(quote):
        return BOOKT
    if '«' in quote or quote:
        if decisions:
            head = containing_block(quote)
            if head is not None and head.startswith('**Слова автора'):
                return AGENT
            header = head or ''
        else:
            header = section_header(r[1], quote, int(r[2]) if r[2].isdigit() else 0)
        text = before + ' ' + header
        if ATTR_WORD.search(text) and DATE_WORD.search(text):
            return AGENT
    return OPEN

def classify_row(r):
    if '/' not in r[1]:
        return ('journal>' if is_quote_line(r[1], int(r[2]) if r[2].isdigit() else 0) else 'journal'), classify_journal(r)
    if r[1].endswith('DECISIONS.md'):
        return 'DECISIONS', classify_page(r, True)
    return 'other', classify_page(r, False)

# 1. the existing table
header, rows = None, []
with QUOTES.open(encoding='utf-8', errors='replace') as fh:
    for n, line in enumerate(fh, 1):
        line = line.rstrip('\n')
        if n == 1:
            header = line.split('\t')
            continue
        f = line.split('\t')
        if len(f) < 6:
            f += [''] * (6 - len(f))
        elif len(f) > 6:
            f = f[:5] + ['\t'.join(f[5:])]
        rows.append(f)
existing = {(r[1], r[2]) for r in rows}

out, by_trust, by_source = [], collections.Counter(), collections.Counter()
for r in rows:
    source, trust = classify_row(r)
    out.append(r + [trust])
    by_trust[trust] += 1
    by_source[(source, trust)] += 1

# 2. the ```text blocks of the journal that name an author before them
added = skipped = duplicate = total = 0
for jf in sorted(JOURNAL.glob('*.md')):
    text = jf.read_text(encoding='utf-8', errors='replace')
    lines = text.split('\n')
    offsets, pos = [], 0
    for ln in lines:
        offsets.append(pos)
        pos += len(ln) + 1
    i = 0
    while i < len(lines):
        if lines[i].strip() == '```text':
            total += 1
            j = i + 1
            while j < len(lines) and lines[j].strip() != '```':
                j += 1
            before = text[max(0, offsets[i] - 600):offsets[i]]
            key = (jf.name, str(i + 1))
            if BLOCK_NAMES.search(before):
                if key in existing:
                    duplicate += 1
                else:
                    row = [jf.name[:10], jf.name, str(i + 1), 'author', clean(before), clean(' '.join(b.strip() for b in lines[i + 1:j]))]
                    out.append(row + [JOUR])
                    by_trust[JOUR] += 1
                    by_source[('journal-block', JOUR)] += 1
                    existing.add(key)
                    added += 1
            else:
                skipped += 1
            i = j + 1
        else:
            i += 1

with OUT.open('w', encoding='utf-8', newline='') as fh:
    fh.write('\t'.join(header + ['trust']) + '\n')
    for r in out:
        fh.write('\t'.join(clean(x) for x in r) + '\n')

print(f'rows read: {len(rows)}; written: {len(out)} -> {OUT.relative_to(ROOT)}')
print(f'```text blocks found: {total}; added: {added}; already there: {duplicate}; skipped: {skipped}')
print(f'quote-line rows whose line was found by the quotation text: {len(CORRECTED)}')
for c in CORRECTED[:13]:
    print('  ' + c)
print('by trust:')
for t in (JOUR, AGENT, BOOKT, OPEN):
    print(f'  {t}: {by_trust[t]}')
print('by source and trust:')
for (src, t), c in sorted(by_source.items()):
    print(f'  {src:14} {t}: {c}')
