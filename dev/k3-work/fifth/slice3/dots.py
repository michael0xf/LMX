# dots.py (fifth, 24 December): slice 3 of the names (KERNEL-NAMES-AND-PROGRAM-NAMES-20261223.md): in a program's text the first step of a path into the kernel
# is written with a dot (`Platform\text_code\line` -> `Platform.text_code\line`). usage: python -I dots.py <kernel-3>/kernel <file.lm2> ...
# The kernel's names are the Structures that stand under a root block of the kernel's sources; a name the program itself declares stays bare (the program's own
# wins). Comment lines and strings are left as they are. Prints the count of the changes per file.
import io, os, re, sys

def kernel_names(folder):
    names = set()
    for f in os.listdir(folder):
        if not f.endswith('.lm2'):
            continue
        block = False
        for line in io.open(os.path.join(folder, f), encoding='utf-8'):
            if line[:1] not in (' ', '#', '\n', '\r') and re.match(r'(immutable|prototype|layout|tls|sys):\s*$', line):
                block = True
                continue
            if line[:1] not in (' ', '#', '\n', '\r'):
                block = False
            found = re.match(r'    ([A-Z][A-Za-z0-9_]*):\s*$', line) if block else None
            if found:
                names.add(found.group(1))
    return names

def outside_strings(line, change):
    parts = re.split(r'("(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')', line)
    count = 0
    for i in range(0, len(parts), 2):
        parts[i], n = change(parts[i])
        count += n
    return ''.join(parts), count

def main():
    kernel = kernel_names(sys.argv[1])
    for path in sys.argv[2:]:
        text = io.open(path, encoding='utf-8', newline='').read()
        own = set(re.findall(r'(?m)^[ \t]*([A-Z][A-Za-z0-9_]*):(?:\s|$)', text))
        names = sorted(kernel - own, key=len, reverse=True)
        if not names:
            continue
        step = re.compile(r'(?<![A-Za-z0-9_.\\])(' + '|'.join(names) + r')\\(?=[A-Za-z_`])')
        lines = text.split('\n')
        total = 0
        for i, line in enumerate(lines):
            if line.lstrip().startswith('#'):
                continue
            lines[i], n = outside_strings(line, lambda s: step.subn(r'\1.', s))
            total += n
        if total:
            io.open(path, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
            print('%s\t%d' % (os.path.basename(path), total))

main()
