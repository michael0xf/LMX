"""Compare check_docs.py and the LM3 command in disposable Git work trees."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PY = [sys.executable, '-B']


def write(tree, name, data):
    path = tree / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode() if isinstance(data, str) else data)


def git(tree, *args, data=None):
    return subprocess.check_output(['git', '-C', tree, *args], input=data).strip()


def render(tree, tool):
    subprocess.run([*PY, f'tools/{tool}.py'], cwd=tree, check=True, stdout=subprocess.DEVNULL)


def fixture(tree):
    """Small bilingual book, actual builders, a live origin and a retired import."""
    tree.mkdir()
    git(tree, 'init', '-q')
    git(tree, 'config', 'core.autocrlf', 'false')
    for name in ('check_docs', 'build_docs', 'build_semantics'):
        path = f'tools/{name}.py'
        write(tree, path, (ROOT / path).read_bytes())
    shutil.copytree(HERE, tree / 'tools/lm3', ignore=shutil.ignore_patterns('__pycache__'))
    for lang in ('ru', 'en'):
        path = f'docs/spec/LMX_semantics.{lang}.md'
        opening = (ROOT / path).read_text(encoding='utf-8').split('<!-- semantics-toc -->')[0]
        write(tree, path, opening)
        for page in ('LMX_semantics_guide', 'CORE_SEQUENCES_REGEX'):
            write(tree, f'docs/spec/{page}.{lang}.md', '# Test\n')
    cases = '\n\n'.join(f'### {i}. Test' for i in range(1, 15))
    write(tree, 'provenance/semantics-book.md',
          f'@@ admission-recipes | Тест | Test | test\n[RU]\n{cases}\n[EN]\n{cases}\n')
    for name in ('older', 'l1'):
        write(tree, f'provenance/semantics-sources/{name}.txt', 'Line one\nLine two\n')
    render(tree, 'build_semantics')
    source = b'first\nsecond\n'
    write(tree, 'source.txt', source)
    grammar = dict(source=dict(path='source.txt', sha256=hashlib.sha256(source).hexdigest()),
                   preface=dict(ru='Начало', en='Opening'),
                   sections=[dict(id='topic', number=1, ru=dict(title='А', text='Текст'),
                                  en=dict(title='A', text='Text'),
                                  examples=[dict(start=2, end=2, text='second')])])
    write(tree, 'provenance/grammar.json', json.dumps(grammar))
    render(tree, 'build_docs')
    origin = dict(stage='sample', root='origin')
    imported = b'answer: 42\n'
    write(tree, 'origin/tests/a.lmx', imported)
    write(tree, 'import.lmx', imported)
    write(tree, 'revision.md', '# Revised\n')
    inventory = dict(sources=[origin], files=[
        dict(path='import.lmx', bytes=len(imported), sha256=hashlib.sha256(imported).hexdigest(),
             origins=[dict(origin, path='tests/a.lmx')]),
        dict(path='retired.lmx', removed_by='revision.md', origins=[])])
    write(tree, 'provenance/parser-tests.json', json.dumps(inventory))
    write(tree, 'html/read.html', '<html></html>\n')
    write(tree, 'AGENTS.md', '[section](docs/spec/LMX_grammar.ru.md#topic)\n')
    write(tree, 'README.md', '`[inline](absent)`\n\n```text\n[code](absent)\n```\n'
          '[line](html/read.html?doc=source.txt#L2)\n')
    write(tree, '.gitattributes', '* text=auto eol=lf\nverbatim -text\n')
    write(tree, 'verbatim', b'\0\r\n')
    write(tree, 'dev/mixa_sandbox/skip', b'test\x1b\n')
    write(tree, 'third_party/lmx_c99_compact/vendor/cephes/a.c', b'page\f\n')
    write(tree, 'test file.txt', 'some text\n')
    write(tree, 'no ending.txt', 'one line')
    git(tree, 'add', '-f', '.')


def damage(tree, case):
    if case == 'clean':
        return
    if case in ('preface', 'excerpt', 'empty', 'duplicate', 'missing-key'):
        path = 'provenance/grammar.json'
        data = json.loads((tree / path).read_bytes())
        if case == 'preface':
            data['preface']['ru'] = ' '
        elif case == 'duplicate':
            data['sections'].append(copy.deepcopy(data['sections'][0]))
            data['sections'][1]['number'] = 2
        elif case == 'missing-key':
            del data['source']['sha256']
        else:
            data['sections'][0]['examples'][0]['text'] = ' ' if case == 'empty' else 'other'
        write(tree, path, json.dumps(data))
        render(tree, 'build_docs')
    elif case == 'opening':
        path = 'docs/spec/LMX_semantics.en.md'
        write(tree, path, (tree / path).read_bytes().replace(b'LMX describes', b'LMX records'))
    elif case == 'paragraphs':
        path = 'docs/spec/LMX_semantics.ru.md'
        marker = b'<!-- semantics-toc -->'
        write(tree, path, (tree / path).read_bytes().replace(marker, b'extra\n\n' + marker))
    elif case == 'missing':
        (tree / 'import.lmx').unlink()
    elif case == 'precedence':
        write(tree, 'README.md', b'text ' * 80 + b'a control \x07 in the first file\n')
        write(tree, 'test file.txt', b'later\r\n')
    elif case == 'index':
        blob = git(tree, 'hash-object', '-w', '--stdin', data=b'test\r\n')
        git(tree, 'update-index', '--cacheinfo', '100644', blob, 'test file.txt')
    else:
        name, content = {
            'grammar': ('docs/spec/LMX_grammar.en.md', 'stale'),
            'hash': ('source.txt', 'edited'),
            'import': ('import.lmx', 'answer: 43\n'),
            'mismatch': ('origin/tests/a.lmx', 'answer: 43\n'),
            'origin': ('origin/tests/new.lmx', 'new\n'),
            'retired': ('retired.lmx', 'back\n'),
            'anchor': ('README.md', '[broken](AGENTS.md#absent)\n'),
            'escape': ('README.md', '[source](html/read.html?doc=..%2Foutside)\n'),
            'ambiguous': ('README.md', '[source](html/read.html?doc=a&doc=b)\n'),
            'viewer': ('README.md', '[line](html/read.html?doc=source.txt#line-3)\n'),
            'crlf': ('test file.txt', b'first\nsecond\r\n'),
            'binary': ('test file.txt', b'a\x00b\n'),
            # Git classifies short samples with many non-printing bytes as
            # binary. Keep enough prose for the control scan itself to run.
            'control': ('third_party/lmx_c99_compact/vendor/cephes/a.c',
                        b'page ' * 200 + b'\f\na\f\x07\x08\n'),
            'many': ('test file.txt', (b'text ' * 80 + b'\x1b and \x07\n') * 13),
            'no-ending': ('no ending.txt', b'x\0y\nz\x07'),
        }[case]
        write(tree, name, content)


def compare(tree, case, output):
    # Omit interpreter stack frames at the source. No edits to captured bytes.
    reference = [*PY, '-c', 'import runpy,sys; sys.tracebacklimit=0; '
                 'sys.path.insert(0,"tools"); runpy.run_path("tools/check_docs.py",run_name="__main__")']
    results, times = [], []
    for kind, command in [('py', reference), ('lm3', [*PY, 'tools/lm3/run_docs.py'])]:
        start = time.monotonic()
        run = subprocess.run(command, cwd=tree, capture_output=True)
        times.append(f'{time.monotonic() - start:.3f}')
        results.append((run.returncode, run.stdout, run.stderr))
        for ext, data in [('out', run.stdout), ('err', run.stderr),
                          ('code', f'{run.returncode}\n'), ('sec', times[-1] + '\n')]:
            write(output, f'{case}-{kind}.{ext}', data)
    ok = results[0] == results[1] and results[0][0] == int(case != 'clean')
    if case in ('control', 'many', 'no-ending'):
        ok &= results[0][2].startswith(b'AssertionError: control bytes in tracked text')
    print('ok' if ok else 'FAIL', case, 'Python/LM3 seconds', *times, flush=True)
    if not ok:
        print(*results, sep='\n', flush=True)
    return ok


def main():
    output = Path(sys.argv[1]).resolve()
    os.environ['PRODUCT'] = str(Path(os.environ['PRODUCT']).resolve(strict=True))
    for name in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
        os.environ.pop(name, None)
    with tempfile.TemporaryDirectory(prefix='judge-docs-') as tmp:
        base, tree = Path(tmp) / 'base', Path(tmp) / 'test tree'
        fixture(base)
        ok = True
        for case in ('clean', 'grammar', 'hash', 'excerpt', 'preface', 'empty', 'duplicate',
                     'missing-key', 'opening', 'paragraphs', 'import', 'missing', 'mismatch',
                     'origin', 'retired', 'anchor', 'viewer', 'escape', 'ambiguous', 'crlf',
                     'index', 'binary', 'control', 'many', 'no-ending', 'precedence'):
            shutil.copytree(base, tree)
            damage(tree, case)
            ok &= compare(tree, case, output)
            shutil.rmtree(tree)
        return int(not ok)


if __name__ == '__main__':
    sys.exit(main())
