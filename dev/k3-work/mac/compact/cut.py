# What a compact product would lose (COMPACT-PRODUCT-20261227.md): in the C of a product every definition that is not reached from `main` and the program's own rows is
# given a body that names itself and ends the program with 99; the kernel's two tables (lm_native_rows, lm_native_thunks) are not followed and the interpreter is not
# entered. NativeRows\arena_completed, which only fills the rows for the interpreter, answers 0. The file is rewritten in place; one line of counts is printed.
# Form A (fable_pc, COMPACT-PRODUCT-CODE-20261227): `--keep-interpreter`, the interpreter is followed like any other code and arena_completed stays. Without the flag, the
# hand cut of mac's page: the interpreter is not entered. A kept definition is one a kept one MENTIONS, by a call or by its address.
#   python3 -I cut.py product/lmx.c [--keep-interpreter]
import collections, re, sys
path = sys.argv[1]
text = open(path, encoding='utf-8', errors='surrogateescape').read()
marks = [(m.start(), m.group(1)) for m in re.finditer(r'/\*@ definition ([A-Za-z0-9_]+)', text)]
word = re.compile(r'\b(l_[A-Za-z0-9_]+|lm_[A-Za-z0-9_]+)\b')
main_at = re.search(r'^int main\s*\(', text, re.M).start()
main_end = text.index('\n}\n', main_at) + 3
main = text[main_at:main_end]
tables = {}
for m in re.finditer(r'^static (?:const )?[A-Za-z_][\w ]*\**\s*\**(lm_\w+)\s*\[[^\]]*\]\s*=\s*\{', text, re.M):
    tables[m.group(1)] = (m.start(), text.index('};', m.start()) + 2)
holes = sorted(list(tables.values()) + [(main_at, main_end)])
def plain(a, b):
    out = []
    for x, y in holes:
        if y <= a or x >= b:
            continue
        out.append(text[a:max(a, x)])
        a = min(b, y)
    out.append(text[a:b])
    return ' '.join(out)
nodes = {}
for i, (p, name) in enumerate(marks):
    nodes[name] = plain(p, marks[i + 1][0] if i + 1 < len(marks) else len(text))
for name, (a, b) in tables.items():
    nodes[name] = '' if name in ('lm_native_rows', 'lm_native_thunks') else text[a:b]
form_a = '--keep-interpreter' in sys.argv[2:]
interpreter = () if form_a else ('l_Interpreter_', 'l_InterpreterPost_')
reached = set()
# the tables stand inside `main`: its own words are those outside them
begun = main_at
said_by_main = []
for a, b in sorted(tables.values()):
    if main_at <= a < main_end:
        said_by_main.append(text[begun:a])
        begun = b
said_by_main.append(text[begun:main_end])
queue = collections.deque(n for n in word.findall(' '.join(said_by_main)) if n in nodes)
while queue:
    name = queue.popleft()
    if name in reached or (interpreter and name.startswith(interpreter)):
        continue
    reached.add(name)
    queue.extend(n for n in word.findall(nodes[name]) if n in nodes and n not in reached)
pieces, last, cut = [], 0, 0
for i, (p, name) in enumerate(marks):
    end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
    completed = not form_a and name.startswith('l_NativeRows_arena_completed_')
    if name in reached and not completed:
        continue
    a = text.index('\n{\n', p, end)
    b = text.index('\n}\n', a, end)
    if completed:
        body = '    return 0;'
    else:
        called = [c for c in re.findall(r'\b([A-Za-z_]\w*)\s*\(', text[a:b]) if c not in ('if', 'while', 'return', 'sizeof', 'for', 'switch')]
        said = 'CUT ' + name + (' calls ' + called[0] if name.startswith('l_LmNative_') and called else '')
        body = '    extern long write(int, const void *, unsigned long);\n    extern void _exit(int);\n    write(2, "%s\\n", %d);\n    _exit(99);' % (said, len(said) + 1)
        cut += 1
    pieces.append(text[last:a] + '\n{\n' + body)
    last = b
pieces.append(text[last:])
open(path, 'w', encoding='utf-8', errors='surrogateescape').write(''.join(pieces))
print('definitions %d, kept %d, cut %d' % (len(marks), len(marks) - cut, cut))
