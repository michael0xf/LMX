#!/usr/bin/env python3
# mark.py (mac-haiku, 30 December 2026, for mac-sonnet): the trust of every quotation of quotes.tsv.
# Output quotes-trust.tsv next to this file: the six columns of quotes.tsv and trust, one of
#   «его слова (журнал)» | «его слова, записаны агентом из чата» | «фраза книги» | «не проверено»
# Rules, in this order for each row:
#  journal rows (file without «/»):
#    a quote line («>» in the journal): 1) a book phrase → «фраза книги»; 2) the author named in before or in the record's header
#       and its first lines (Автор…, Источник: …автора, Слова автора, сообщения/ответ/текст/список автора) → «его слова (журнал)»;
#       3) otherwise «не проверено» (attributed to an agent, a question, or no attribution).
#    other journal rows: an explicit author date or «автор … дословно» on the line → «его слова (журнал)»; else book phrase or «не проверено».
#  ```text blocks of build/texts/journal/*.md, added as rows, where the 600 characters before the block name an author → «его слова (журнал)».
#  DECISIONS and other files: 1) a book phrase → «фраза книги»; 2) the quotation in «…», and an explicit author line with a date
#    («автор, 29 декабря:», «word for word», «**Слова автора…**») in its paragraph or in before → «его слова, записаны агентом из чата»;
#    3) otherwise «не проверено». A paraphrase without quotes is not «его слова».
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
DATED_MARK = re.compile(r'(?i)(автор[а-яё]*,?\s*\d{1,2}\s+[а-яё]+|автор[а-яё]*,\s*\d{4}-\d{2}-\d{2}|word for word|\*\*Слова автора)')
JOURNAL_MARK = re.compile(r'(?i)(автор[а-яё]*,?\s*\d{1,2}\s+[^\W\d_]+|автор[а-яё]*,\s*\d{4}-\d{2}-\d{2}|\b(автор|author)\b.*\b(дословно|verbatim)\b)')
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
    return [(h, ' '.join(b), norm(' '.join([h] + b))) for h, b in blocks]

DEC_BLOCKS = decisions_blocks()

def containing_block(quotation):
    q = norm_quote(quotation)
    pieces = [norm_quote(x) for x in re.findall(r'«([^»]+)»', quotation)]
    pieces = [x for x in pieces if len(x) >= 20]
    for head, raw, text in DEC_BLOCKS:
        if (len(q) >= 20 and q in text) or any(x in text for x in pieces):
            return head, text
    return None

JOURNAL_LINES = {}
def journal_lines(name):
    if name not in JOURNAL_LINES:
        JOURNAL_LINES[name] = (JOURNAL / name).read_text(encoding='utf-8', errors='replace').split('\n')
    return JOURNAL_LINES[name]

def is_quote_line(name, lineno):
    lines = journal_lines(name)
    return 1 <= lineno <= len(lines) and lines[lineno - 1].lstrip().startswith('>')

def record_text(name, lineno):
    lines = journal_lines(name)
    s = lineno - 1
    while s > 0 and not lines[s].startswith('#'):
        s -= 1
    return ' '.join(lines[s:s + 4])

def classify_journal(r):
    name, lineno, quote = r[1], int(r[2]), r[5]
    if is_quote_line(name, lineno):
        if in_book(quote):
            return BOOKT
        if ATTRIBUTION.search(r[4] + ' ' + record_text(name, lineno)):
            return JOUR
        return OPEN
    if JOURNAL_MARK.search(r[4] + ' ' + quote):
        return JOUR
    return BOOKT if in_book(quote) else OPEN

def classify_other(r, decisions):
    quote = r[5]
    if in_book(quote):
        return BOOKT
    if '«' not in quote:
        return OPEN
    if decisions:
        blk = containing_block(quote)
        if blk and (blk[0].startswith('**Слова автора') or DATED_MARK.search(blk[0] + ' ' + blk[1])):
            return AGENT
        return OPEN
    if DATED_MARK.search(r[4] + ' ' + quote):
        return AGENT
    return OPEN

def classify_row(r):
    if '/' not in r[1]:
        return 'journal>' if is_quote_line(r[1], int(r[2])) else 'journal', classify_journal(r)
    if r[1].endswith('DECISIONS.md'):
        return 'DECISIONS', classify_other(r, True)
    return 'other', classify_other(r, False)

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
print(f'```text blocks found: {total}; added: {added}; already in the table: {duplicate}; skipped (no author named before them): {skipped}')
print('by trust:')
for t in (JOUR, AGENT, BOOKT, OPEN):
    print(f'  {t}: {by_trust[t]}')
print('by source and trust:')
for (src, t), c in sorted(by_source.items()):
    print(f'  {src:14} {t}: {c}')
