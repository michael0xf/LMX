#!/usr/bin/env python3
# mark.py (mac-haiku, 30 December 2026, for mac-sonnet, part of fable_pc's task): the trust of every quotation of quotes.tsv.
# Output: quotes-trust.tsv next to this file: the six columns of quotes.tsv and trust, one of
#   «его слова» | «фраза книги» | «не проверено»
# Rules (mac-sonnet, 30 December):
#  1. a journal row (file without "/") is «его слова» if before or the quotation has an explicit «Автор, <число> <месяц>»
#     (also ISO «Автор, 2026-11-23»), «Author, <day> <Month>», or «автор|author … дословно|verbatim» on the line.
#  2. every ```text block of build/texts/journal/*.md is added as a row (date from the file name, the block's first line,
#     who=author, the block as one line) if the text before it (up to 600 characters) names an author
#     (автор|author|реплик|уточнени|дословно, word start); the blocks without such a name are counted as skipped.
#  3. a row of docs/DECISIONS.md is «его слова» if the paragraph of its line starts with «**Слова автора».
#  4. every other row is «фраза книги» if the quotation, or a piece of at least 20 characters between «…», is verbatim
#     in html/LMX_*.md after normalisation (links [..](..) to their text; ` and * removed; spaces compressed; a final period
#     removed from the quotation); otherwise «не проверено».
import pathlib, re, sys, collections

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]          # dev/k3-work/mac-haiku/quotes-trust -> the repository root
QUOTES = ROOT / 'dev/k3-work/texts/book-sources/quotes.tsv'
JOURNAL = ROOT / 'build/texts/journal'
DECISIONS = ROOT / 'docs/DECISIONS.md'
BOOK = sorted((ROOT / 'html').glob('LMX_*.md'))
OUT = HERE / 'quotes-trust.tsv'

HIS, BOOKT, OPEN = '«его слова»', '«фраза книги»', '«не проверено»'
AUTHOR_DATE = re.compile(r'(?i)\b(автор|author)\s*,\s*(\d{4}-\d{2}-\d{2}|\d{1,2}\s+[^\W\d_]+)')
AUTHOR_WORD = re.compile(r'(?i)\b(автор|author)')
VERBATIM = re.compile(r'(?i)(дословно|verbatim)')
NAMES_AUTHOR = re.compile(r'(?i)\b(автор|author|реплик|уточнени|дословно)')

def clean(s):
    return s.replace('\t', ' ').replace('\r', ' ').replace('\n', ' ')

def norm(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = s.replace('`', '').replace('*', '')
    return re.sub(r'\s+', ' ', s).strip()

def norm_quote(s):
    s = norm(s)
    return s[:-1].rstrip() if s.endswith('.') else s

def has_author_marker(text):
    if AUTHOR_DATE.search(text):
        return True
    return bool(AUTHOR_WORD.search(text) and VERBATIM.search(text))

book_text = ' '.join(norm(p.read_text(encoding='utf-8', errors='replace').replace('\n', ' ')) for p in BOOK)
book_pieces = None

def in_book(quotation):
    q = norm_quote(quotation)
    if len(q) >= 20 and q in book_text:   # a whole quotation of under 20 characters is too short to count as verbatim
        return True
    for piece in re.findall(r'«([^»]+)»', quotation):
        p = norm_quote(piece)
        if len(p) >= 20 and p in book_text:
            return True
    return False

# 1. the existing table
rows = []
header = None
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

def decisions_blocks():
    # docs/DECISIONS.md cut into blocks: a block starts at a line that starts with «**», «#», «<a » or is empty (mac-sonnet, 30 December)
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

def in_author_block(quotation):
    # the quotation (normalised), or a piece of at least 20 characters between «…», is in a block that starts with «**Слова автора»
    q = norm_quote(quotation)
    pieces = [norm_quote(x) for x in re.findall(r'«([^»]+)»', quotation)]
    pieces = [x for x in pieces if len(x) >= 20]
    if len(q) < 20 and not pieces:
        return False
    for head, text in DEC_BLOCKS:
        if head.startswith('**Слова автора') and ((len(q) >= 20 and q in text) or any(x in text for x in pieces)):
            return True
    return False

out_rows = []
source_count = collections.Counter()
trust_count = collections.Counter()
examples = collections.defaultdict(list)

def add(row, trust, source):
    out_rows.append(row + [trust])
    trust_count[trust] += 1
    source_count[(source, trust)] += 1
    if len(examples[trust]) < 5:
        examples[trust].append(f'{row[1]}:{row[2]}')

for r in rows:
    file_, line_ = r[1], r[2]
    text = r[4] + ' ' + r[5]
    if '/' not in file_:
        source = 'journal'
        if has_author_marker(text):
            add(r, HIS, source)
        else:
            add(r, BOOKT if in_book(r[5]) else OPEN, source)
    elif file_.endswith('DECISIONS.md'):
        source = 'DECISIONS'
        if in_author_block(r[5]):
            add(r, HIS, source)
        else:
            add(r, BOOKT if in_book(r[5]) else OPEN, source)
    else:
        source = 'other'
        add(r, BOOKT if in_book(r[5]) else OPEN, source)

# 2. the ```text blocks of the journal that name an author
added = skipped = duplicate = total_blocks = 0
for jf in sorted(JOURNAL.glob('*.md')):
    text = jf.read_text(encoding='utf-8', errors='replace')
    lines = text.split('\n')
    offsets = []
    pos = 0
    for ln in lines:
        offsets.append(pos)
        pos += len(ln) + 1
    i = 0
    while i < len(lines):
        if lines[i].strip() == '```text':
            total_blocks += 1
            start = i
            j = i + 1
            while j < len(lines) and lines[j].strip() != '```':
                j += 1
            block = lines[start + 1:j]
            before = text[max(0, offsets[start] - 600):offsets[start]]
            date = jf.name[:10]
            key = (jf.name, str(start + 1))
            if NAMES_AUTHOR.search(before):
                if key in existing:
                    duplicate += 1
                else:
                    quotation = clean(' '.join(b.strip() for b in block))
                    row = [date, jf.name, str(start + 1), 'author', clean(before), quotation]
                    add(row, HIS, 'journal-block')
                    existing.add(key)
                    added += 1
            else:
                skipped += 1
            i = j + 1
        else:
            i += 1

with OUT.open('w', encoding='utf-8', newline='') as fh:
    fh.write('\t'.join(header + ['trust']) + '\n')
    for r in out_rows:
        fh.write('\t'.join(clean(x) for x in r) + '\n')

print(f'rows read: {len(rows)}; written: {len(out_rows)} -> {OUT.relative_to(ROOT)}')
print(f'text blocks found: {total_blocks}; added as author rows: {added}; already in the table: {duplicate}; skipped (no author named in the 600 characters before them): {skipped}')
print('by trust:')
for t in (HIS, BOOKT, OPEN):
    print(f'  {t}: {trust_count[t]}')
print('by source and trust:')
for (src, t), c in sorted(source_count.items()):
    print(f'  {src:14} {t}: {c}')
for t in (HIS, BOOKT, OPEN):
    print(f'examples {t}:')
    for e in examples[t]:
        print(f'  {e}')
