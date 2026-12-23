"""Check paired grammar, preserved source examples, links, and imported bytes."""
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import parse_qs, unquote, urlsplit
from build_docs import render
from build_semantics import build as check_semantics

ROOT=Path(__file__).resolve().parents[1]

def doc_link_targets(text):
    '''Targets of the `](...)` links of a document text (fences already removed). A `](` after an odd number of backticks in
    its paragraph (counted from the last blank line) stands in inline code and is not a link; the search goes on after it.'''
    targets=[];scan=0
    while True:
        first=text.find('](',scan)
        if first<0:break
        blank=text.rfind('\n\n',0,first);start=blank+2 if blank>=0 else 0
        if text.count('`',start,first)%2:
            scan=first+2;continue
        first+=2;after=text.find(')',first)
        if after<0:break
        if after>first:targets.append(text[first:after])
        scan=after+1
    return targets

def check_link_target(path, target, root=ROOT):
    """Validate a local URL, resolving source-reader fragments on its document."""
    address=urlsplit(target)
    if address.scheme or address.netloc:return
    file=unquote(address.path)
    dest=(path.parent/file).resolve() if file else path.resolve()
    assert dest.exists(),f'Broken link in {path}: {target}'
    anchor=unquote(address.fragment)
    query=parse_qs(address.query,keep_blank_values=True)
    if dest==(root/'html/read.html').resolve() and 'doc' in query:
        assert dest.is_file(),f'Broken viewer link in {path}: {target}'
        documents=query['doc']
        assert len(documents)==1 and documents[0],f'Ambiguous or empty viewer document in {path}: {target}'
        document=documents[0]
        assert '\x00' not in document and '\\' not in document,f'Invalid viewer document in {path}: {target}'
        relative=Path(document)
        assert not relative.is_absolute(),f'Viewer document must be repository-relative in {path}: {target}'
        dest=(root/relative).resolve()
        assert dest.is_relative_to(root.resolve()),f'Viewer document escapes repository in {path}: {target}'
        assert dest.is_file(),f'Broken viewer document in {path}: {target}'
        line=re.fullmatch(r'(?:line-|L)([0-9]+)',anchor)
        if line:
            # Bytes keep form feeds and Unicode separators inside their source
            # line, as in the reader's CR/LF-based source display.
            count=len(dest.read_bytes().splitlines())
            assert 1<=int(line[1])<=count,f'Source line outside 1..{count} in {path}: {target}'
            return
    if anchor:
        assert f'id="{anchor}"' in dest.read_text(encoding='utf-8'),f'Missing anchor {target}'


def check_links(root=ROOT):
    # Check only authored documentation; historical fixture links belong to their source trees.
    docs=[*root.glob('README*.md'),*root.glob('docs/spec/*.md'),*root.glob('steps/*.md'),*root.glob('claude_chat/*.md'),root/'AGENTS.md',*root.glob('tests/parser/README*.md')]
    for path in docs:
        text=path.read_text(encoding='utf-8')
        text=re.sub(r'(?ms)^(`{3,}).*?^\1\s*$','',text)
        for target in doc_link_targets(text):
            check_link_target(path,target,root)

def check_preface(data):
    assert 'preface' not in data or (isinstance(data['preface'],dict) and all(isinstance(data['preface'].get(l),str) and data['preface'][l].strip() for l in ('ru','en'))),'Preface needs both languages'

def main():
    semantic_count=check_semantics(check=True)
    data=json.loads((ROOT/'provenance/grammar.json').read_text(encoding='utf-8'))
    for lang in ('ru','en'):
        path=ROOT/'docs'/'spec'/f'LMX_grammar.{lang}.md'
        assert path.read_text(encoding='utf-8')==render(data,lang),f'Out of sync: {path}'
    ids=[s['id'] for s in data['sections']]
    assert len(ids)==len(set(ids))
    check_preface(data)
    recorded=Path(data['source']['path'])
    source=recorded if recorded.is_absolute() else ROOT/recorded
    lines=None
    if source.is_file() and source.resolve().is_relative_to(ROOT):
        assert hashlib.sha256(source.read_bytes()).hexdigest()==data['source']['sha256'],'Source changed since extraction'
        lines=source.read_text(encoding='utf-8-sig').splitlines()
    count=0
    for number,s in enumerate(data['sections'],1):
        assert s['number']==number
        for lang in ('ru','en'):
            assert s[lang]['title'].strip() and s[lang]['text'].strip()
        for e in s['examples']:
            assert e['text'].strip(),f'Empty excerpt: {e}'
            assert '````' not in e['text'],'Fence collision'
            if 'start' in e:
                count+=1
                if lines is not None:
                    assert e['text']=='\n'.join(lines[e['start']-1:e['end']]),f'Altered source excerpt {e["start"]}'
    # Preserve the heading and the three introductory paragraphs in both languages.
    expected={
        'ru': [
            '# Lingvamyxa (LMX): семантика',
            'LMX описывает данные и программы одной структурной записью. Структура объединяет поля, а ссылки соединяют структуры в граф. Методы читают этот граф как данные или исполняют записанные в нём действия.',
            'Эта книга объясняет значения, типы, вызовы и взаимодействие частей программы. [Грамматика](LMX_grammar.ru.md) определяет формы записи, а [семантика на примерах](LMX_semantics_guide.ru.md) помогает проследить их действие шаг за шагом. Общие методы работы с [типами, последовательностями и шаблонами](CORE_SEQUENCES_REGEX.ru.md) продолжают эти правила.',
            'Русская версия следует английской; при расхождении нормативным является английский текст.'
        ],
        'en': [
            '# Lingvamyxa (LMX): semantics',
            'LMX describes data and programs with one structural notation. A Structure groups fields, and references connect Structures into a graph. Methods read this graph as data or execute the actions recorded in it.',
            'This book explains values, types, calls and interactions between parts of a program. The [grammar](LMX_grammar.en.md) defines the notation, while [semantics through examples](LMX_semantics_guide.en.md) follows its effects step by step. Common methods for [types, sequences and patterns](CORE_SEQUENCES_REGEX.en.md) extend these rules.',
            'The English text is normative; the Russian version follows it.'
        ]
    }
    semantic_paragraphs={
        lang: (ROOT/f'docs/spec/LMX_semantics.{lang}.md').read_text(encoding='utf-8').split('\n\n')
        for lang in ('ru','en')
    }
    for lang in ('ru','en'):
        assert semantic_paragraphs[lang][:4]==expected[lang],f'Author opening changed: {lang}'
    assert len(semantic_paragraphs['ru'])==len(semantic_paragraphs['en']),'Semantic paragraph counts differ between RU/EN'
    inventory=json.loads((ROOT/'provenance/parser-tests.json').read_text(encoding='utf-8'))
    files=inventory['files']
    for f in files:
        if f.get('removed_by'):
            # A verbatim import retired by a recorded revision: the file is gone, its counterpart is in the record.
            assert not (ROOT/f['path']).exists(),f'Retired import still present {f["path"]}'
            assert (ROOT/f['removed_by']).is_file(),f'Missing revision record {f["removed_by"]}'
            continue
        raw=(ROOT/f['path']).read_bytes()
        assert len(raw)==f['bytes'] and hashlib.sha256(raw).hexdigest()==f['sha256'],f'Altered imported file {f["path"]}'
        if f.get('revised_by'):
            # Revised by a recorded revision: its bytes are the revision's, no longer the origin's.
            assert (ROOT/f['revised_by']).is_file(),f'Missing revision record {f["revised_by"]}'
            continue
        for origin in f['origins']:
            p=Path(origin['root'])/origin['path']
            if p.is_file():
                assert p.read_bytes()==raw,f'Source no longer matches imported snapshot: {p}'
    for source in inventory['sources']:
        base=Path(source['root'])
        if not base.is_dir():continue
        represented={o['path'] for f in files for o in f['origins'] if o['stage']==source['stage']}
        for p in (base/'tests').rglob('*.lmx'):
            assert p.relative_to(base).as_posix() in represented,f'Missing parser input {p}'
    check_links()
    tracked=check_eol()
    print(f'OK: {semantic_count} paired semantic chapters, 14 satisfies cases, both source snapshots; {len(ids)} paired grammar sections, {count} verbatim source excerpts, {len(files)} imported files, links, exact semantic opening; line endings LF in the index for all {tracked} tracked files (verbatim imports exempt)')

GIT_PARTS=8      # the list of tracked files is cut into this many parts; git reads the parts at the same time
SCAN_THREADS=8   # threads that read the tracked files for control bytes, each file once, one file in memory per thread
ARG_CHARS=20000  # characters of paths on one git command line (Windows allows 32767 characters in all)
CTRL_SET=bytes([*range(0,9),11,12,*range(14,32)])  # the bytes a line can flag: below 32, but not TAB, LF (no line holds one) or CR
CTRL_DELETE=bytes(b for b in range(256) if b not in CTRL_SET)  # what bytes.translate removes, leaving only such bytes

def git_eol_part(names,root):
    '''git ls-files --eol -z of the paths of one part. git 2.39.5 ls-files takes no pathspec file (checked on macOS),
    so the paths go on the command line in pieces of at most ARG_CHARS characters; the paths are literal.'''
    out=[];piece=[];size=0
    for name in names:
        if piece and size+len(name)+1>ARG_CHARS:
            out.append(subprocess.run(['git','-C',str(root),'--literal-pathspecs','ls-files','--eol','-z','--',*piece],capture_output=True,check=True).stdout)
            piece=[];size=0
        piece.append(name);size+=len(name)+1
    if piece:
        out.append(subprocess.run(['git','-C',str(root),'--literal-pathspecs','ls-files','--eol','-z','--',*piece],capture_output=True,check=True).stdout)
    return b''.join(out)

def eol_listing(root):
    '''The output of git ls-files --eol -z for all tracked files: the same bytes one git call gives.'''
    listing=subprocess.run(['git','-C',str(root),'ls-files','-z'],capture_output=True,check=True).stdout
    names=[os.fsdecode(n) for n in listing.split(bytes([0])) if n]
    cuts=[len(names)*i//GIT_PARTS for i in range(GIT_PARTS+1)]
    parts=[names[cuts[i]:cuts[i+1]] for i in range(GIT_PARTS)]
    with ThreadPoolExecutor(max_workers=GIT_PARTS) as pool:
        return b''.join(pool.map(lambda part:git_eol_part(part,root),parts))

def scan_controls(name,allowed):
    '''The control-byte findings of one tracked text file, as check_ctrl reports them. The file is read here,
    once, and only its findings are kept; a file with no such byte is passed by one C-speed deletion (translate).'''
    path=ROOT/name
    if not path.exists():return []  # removed in the working tree and not committed yet: no bytes to check
    data=path.read_bytes()
    if not data.translate(None,CTRL_DELETE):return []  # no byte of CTRL_SET: no line can hold a finding
    found=[]
    for n,line in enumerate(data.split(b'\n'),1):
        hit=[b for b in line if b<32 and b not in (9,13) and b not in allowed]
        if hit:found.append('%s:%d byte %d'%(name,n,hit[0]))
    return found


def check_eol():
    '''Every tracked text file is LF in the index (author, 2026-09-27: the whole project is LF, Windows adapts).
    Only the explicit -text attribute of .gitattributes exempts a path -- verbatim imports and the binaries named
    there by extension.  Git's own guess (i/-text) is not an exemption: a lone CR, a NUL or too many control bytes
    make git read a text file as binary, and steps/review-log.md passed both checks that way with one eaten `\r`
    (REVIEW 0b60c45).  i/none -- no line break at all -- has no ending to check.'''
    out=eol_listing(ROOT)
    NUL=bytes([0]);TAB=bytes([9]);bad=[];seen=0
    for rec in out.split(NUL):
        if not rec:continue
        seen+=1
        head,path=rec.split(TAB,1)
        fields=head.split()
        index=fields[0].decode();attrs=b' '.join(fields[2:]).decode()
        if '-text' in attrs or index=='i/none':continue
        if index=='i/-text':bad.append(index+' '+path.decode()+' (git reads it as binary: a lone CR, a NUL or control bytes? a real binary needs -text in .gitattributes)');continue
        if index!='i/lf':bad.append(index+' '+path.decode())
        work=fields[1].decode()
        if work in ('w/crlf','w/mixed'):bad.append(work+' '+path.decode()+' (a tool or editor wrote CRLF into the working tree)')
        if work=='w/-text':bad.append(work+' '+path.decode()+' (git reads the working copy as binary: a lone CR, a NUL or control bytes?)')
    assert not bad,'CRLF or mixed line endings (LF everywhere; index and working tree): '+', '.join(bad[:12])+(' ... %d files'%len(bad) if len(bad)>12 else '')
    check_ctrl(out)
    return seen


def check_ctrl(listing):
    '''No control byte but TAB and LF in a tracked text file (CR is check_eol's).  A writer that put
    L1 text through a non-raw Python string turned `\\b`, `\\f`, `\\a`, `\\v` into bytes 8, 12, 7, 11
    (REVIEW b307a0f; 10 such bytes found 2026-09-27).  -text imports and git's binaries are exempt, as
    in check_eol (only the explicit attribute, never git's guess); dev/mixa_sandbox is not touched until the
    kernel is finished (author, q34), its one byte is a debt in next_core_tasks.md §9.
    The vendored sources of the author's compact C99 bundle keep three control bytes as their authors issued
    them, by path and byte only (Sol, 2026-11-25): a form feed (0x0C, the pagination of Cephes) in the .c and .h
    files under third_party/lmx_c99_compact/vendor/cephes/, an escape (0x1B, ANSI decoration) in two scripts of
    libsodium and a bell (0x07, a literal FS in awk) in two configure scripts.  Only that byte is skipped on that
    path: any other control byte of the same line is a finding, and the line endings of these files stay under
    check_eol.'''
    CTRL_C99='third_party/lmx_c99_compact/'
    CTRL_BYTES={CTRL_C99+'vendor/libsodium/build-aux/ltmain.sh':{0x1B},CTRL_C99+'vendor/libsodium/test/default/Makefile.in':{0x1B},CTRL_C99+'vendor/libsodium/configure':{0x07},CTRL_C99+'vendor/postgresql/configure':{0x07}}
    # the kernel's test of a text literal that holds the byte 1 holds that byte itself: it is what the test is about
    for tree in ('lmx-dev/kernel-3','src'):CTRL_BYTES[tree+'/tests/mark_byte.lm2']={0x01}
    NUL=bytes([0]);TAB=bytes([9]);todo=[]
    for rec in listing.split(NUL):
        if not rec:continue
        head,path=rec.split(TAB,1)
        attrs=b' '.join(head.split()[2:]).decode()
        name=path.decode()
        if '-text' in attrs or name.startswith('dev/mixa_sandbox/'):continue
        allowed=CTRL_BYTES.get(name,set())
        if name.startswith(CTRL_C99+'vendor/cephes/') and name.endswith(('.c','.h')):allowed=allowed|{0x0C}
        todo.append((name,allowed))
    # each file is read once, by a pool of threads; the findings keep the order of the listing
    with ThreadPoolExecutor(max_workers=SCAN_THREADS) as pool:
        found=list(pool.map(lambda item:scan_controls(*item),todo))
    bad=[line for part in found for line in part]
    assert not bad,'control bytes in tracked text (a non-raw string ate a backslash escape?): '+', '.join(bad[:12])+(' ... %d'%len(bad) if len(bad)>12 else '')


if __name__=='__main__':main()
