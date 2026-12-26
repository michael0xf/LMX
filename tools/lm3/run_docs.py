"""Run check_docs.lm3, supplying the two book builders and filesystem listings."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from build_docs import render
from build_semantics import build


def prepare(work):
    chapters = build(check=True)
    grammar = json.loads((ROOT / 'provenance/grammar.json').read_text(encoding='utf-8'))
    for lang in ('ru', 'en'):
        (work / f'grammar.{lang}.md').write_bytes(render(grammar, lang).encode())

    # Keep glob order. The scripts read the actual files in the checkout.
    names = [*ROOT.glob('README*.md'), *ROOT.glob('docs/spec/*.md'),
             *ROOT.glob('steps/*.md'), *ROOT.glob('claude_chat/*.md'),
             ROOT / 'AGENTS.md', *ROOT.glob('tests/parser/README*.md')]
    (work / 'links.lst').write_bytes(b''.join(os.fsencode(p.relative_to(ROOT)) + b'\0'
                                             for p in names))
    inventory = json.loads((ROOT / 'provenance/parser-tests.json').read_text(encoding='utf-8'))
    origins = []
    for source in inventory.get('sources', []):
        base = Path(source['root'])
        if base.is_dir():
            origins.extend(dict(stage=source['stage'], path=p.relative_to(base).as_posix(),
                                full=str(p)) for p in (base / 'tests').rglob('*.lmx'))
    (work / 'origins.json').write_bytes(json.dumps(origins, ensure_ascii=False).encode())
    with (work / 'eol.bin').open('wb') as listing:
        subprocess.run(['git', 'ls-files', '--eol', '-z'], check=True, stdout=listing)
    return chapters


def main():
    product = Path(os.environ['PRODUCT']).resolve()
    os.chdir(ROOT)
    # The runner reads words. A space in the checkout's path is harmless:
    # the entry resolves "." and the only path sent on stdin is under /tmp.
    with tempfile.TemporaryDirectory(prefix='lm3-docs-', dir='/tmp') as directory:
        work = Path(directory)
        chapters = prepare(work)
        program = work / 'check_docs.lm3'
        parts = [HERE / 'docs' / f'{name}.lm3'
                 for name in ('text', 'grammar', 'semantics', 'imports', 'links')]
        parts.append(HERE / 'check_docs_eol.lm3')
        program.write_bytes(b'\n'.join(p.read_bytes() for p in [*parts, HERE / program.name]))
        run = subprocess.run([product], input=f'{program}\n{work}\n{chapters}\n'.encode(),
                             stdout=subprocess.PIPE)
    # An interpreter refusal is distinct from an assertion by the script.
    message, _, value = run.stdout.removesuffix(b'\n').rpartition(b'\n')
    if run.returncode or value not in (b'0', b'1'):
        sys.stderr.buffer.write(run.stdout or f'LM3 runner exit {run.returncode}\n'.encode())
        return 2
    if value == b'0':
        sys.stdout.buffer.write(message + b'\n')
        return 0
    if not message.startswith((b'FileNotFoundError:', b'IsADirectoryError:', b'KeyError:')):
        message = b'AssertionError' + (b': ' + message if message else b'')
    sys.stderr.buffer.write(message + b'\n')
    return 1


if __name__ == '__main__':
    sys.tracebacklimit = 0
    sys.exit(main())
