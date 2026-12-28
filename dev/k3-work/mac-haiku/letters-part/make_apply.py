#!/usr/bin/env python3
# make_apply.py (mac-haiku, 28 December 2026): writes letters-part/apply.py from the five overlays in bare-letters/kernel-3/kernel and
# the clean base be5e0b91d, and checks that the result equals the overlays byte for byte on a fresh copy of the base.
import difflib
import hashlib
import pathlib
import subprocess

FILES = ['names', 'l1_emit_decl', 'interpreter', 'layout', 'unit']
OVER = pathlib.Path('dev/k3-work/mac-haiku/bare-letters/kernel-3/kernel')
PART = pathlib.Path('dev/k3-work/mac-haiku/letters-part/apply.py')
hunks, bases = [], {}
for name in FILES:
    base = subprocess.run(['git', 'show', f'be5e0b91d:lmx-dev/kernel-3/kernel/{name}.lm2'], capture_output=True, check=True).stdout.decode('utf-8')
    bases[name] = base
    over = (OVER / f'{name}.lm2').read_text(encoding='utf-8')
    bl = base.splitlines(keepends=True)
    ol = over.splitlines(keepends=True)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, bl, ol, autojunk=False).get_opcodes():
        if tag == 'equal':
            continue
        assert tag == 'insert' and i1 >= 1, (name, tag)
        found = None
        for total in range(2, 400):
            for k in range(1, total):
                kk = total - k
                if i1 - k < 0 or i1 + kk > len(bl):
                    continue
                s = ''.join(bl[i1 - k:i1 + kk])
                if base.count(s) == 1:
                    found = (''.join(bl[i1 - k:i1]), ''.join(bl[i1:i1 + kk]))
                    break
            if found:
                break
        assert found, (name, i1)
        hunks.append((name, found[0], found[1], ''.join(ol[j1:j2])))
texts = dict(bases)
for name, before, after, ins in hunks:
    t = texts[name]
    if before + ins + after in t:
        continue
    assert t.count(before + after) == 1, (name, 'anchor')
    texts[name] = t.replace(before + after, before + ins + after, 1)
for name in FILES:
    assert texts[name] == (OVER / f'{name}.lm2').read_text(encoding='utf-8'), name
out = ['#!/usr/bin/env python3',
       '# apply.py (mac-haiku, 28 December 2026): the letter check of 231 on the clean 230 kernel, as exact-text insertions into five files of lmx-dev/kernel-3/kernel.',
       '# Usage: python3 apply.py KERNEL_DIR   (KERNEL_DIR is the folder kernel of lmx-dev/kernel-3 at be5e0b91d; names.lm2, l1_emit_decl.lm2, interpreter.lm2, layout.lm2, unit.lm2).',
       '# Each insertion goes between two runs of lines that occur once in the file; a run that is missing or repeated stops the run. A second run changes nothing.',
       'import hashlib, pathlib, sys', '', 'HUNKS = [']
for name, before, after, ins in hunks:
    out.append('    (' + repr(name) + ', ' + repr(before) + ', ' + repr(after) + ', ' + repr(ins) + '),')
out.append(']')
out.append('''
def main():
    if len(sys.argv) != 2:
        sys.exit('usage: apply.py KERNEL_DIR')
    root = pathlib.Path(sys.argv[1])
    texts = {}
    for name, before, after, inserted in HUNKS:
        path = root / (name + '.lm2')
        if name not in texts:
            texts[name] = path.read_text(encoding='utf-8')
        text = texts[name]
        if before + inserted + after in text:
            continue
        anchor = before + after
        if text.count(anchor) != 1:
            sys.exit(f'{path}: the anchor occurs {text.count(anchor)} times, expected 1: {before[:70]!r}')
        texts[name] = text.replace(anchor, before + inserted + after, 1)
    for name, text in texts.items():
        path = root / (name + '.lm2')
        path.write_text(text, encoding='utf-8', newline='')
        print(path, hashlib.sha256(text.encode('utf-8')).hexdigest()[:16])
    print('done:', len(HUNKS), 'insertions in', len(texts), 'files')

if __name__ == '__main__':
    main()
''')
PART.write_text('\n'.join(out), encoding='utf-8')
print('apply.py written from the overlays:', len(hunks), 'insertions')
