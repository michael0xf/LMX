# mac-numbers: the kernel names no field or local `real`, the word being a TYPE (a program that writes it pays for its signs, and the kernel is such a program while translating itself).
# Renames the word in code, never in a string or a comment: python3 rename_real_word.py FILE:local_name ...
import re, sys
def rename(line, local):
    if line.lstrip().startswith('#'):
        return line
    parts = re.split(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')', line)
    for k in range(0, len(parts), 2):
        code = parts[k]
        code = re.sub(r'\b(roots|grown)\\real\b', r'\1\\double_description', code)
        code = re.sub(r'\b(answer|got|left|result|right|value)\\real\b', r'\1\\floated', code)
        code = re.sub(r'(?<![\\A-Za-z0-9_])real(?![A-Za-z0-9_\\])', local, code)
        parts[k] = code
    return ''.join(parts)
for arg in sys.argv[1:]:
    path, local = arg.rsplit(':', 1)
    text = open(path, encoding='utf-8').read()
    out = '\n'.join(rename(l, local) for l in text.split('\n'))
    print(path.rsplit('/', 1)[-1], sum(1 for a, b in zip(text.split('\n'), out.split('\n')) if a != b))
    open(path, 'w', encoding='utf-8').write(out)
