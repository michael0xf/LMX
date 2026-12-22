# dev/k3-work/haiku/gen_tests_without_case.py (haiku, 22 December 2026): the table of the test files of lmx-dev/kernel-3/tests
# that have no row in tools/lmx_dev/acceptance_cases.tsv (opus's reading task). Every row is made from facts read here:
# the number of run: lines, the test files that name the file (a module or a list a case uses), the tool and script files
# that name it (an entry of a tool or a script), the head comment, and the result of the one translation and run that the
# shell run_once.sh made (its results file, copied beside this script). Nothing is deleted: the dead candidates are only
# listed with what their head says they tested; the decision is opus's.
#   python -I -B gen_tests_without_case.py <results.psv copied from WSL> <out.md>
import io
import os
import re
import sys

TESTS = 'C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/tests'
TOOLS = ['C:/Nyasha_Planet/LMX/tools', 'C:/Nyasha_Planet/LMX/lmx-dev/bootstrap']
TSV = 'C:/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_cases.tsv'
SCRIPT_EXT = ('.sh', '.py', '.tsv', '.md', '.json', '.txt')


def read(p):
    return io.open(p, encoding='utf-8', errors='replace').read()


def listed_names():
    names = set()
    for line in read(TSV).split('\n'):
        if line.startswith('#') or not line.strip():
            continue
        cols = line.split('\t')
        if len(cols) > 1:
            names.add(os.path.basename(cols[1].strip()))
    return names


def head_comment(text):
    for line in text.split('\n'):
        s = line.strip()
        if s.startswith('#') and len(s) > 2:
            return s.lstrip('#').strip()[:150]
    return '-'


def file_pattern(name):
    # a use is the file's own name with its extension (a path in a test, a tool or a script); a bare word in a comment is not a use
    return re.compile(r'\b%s\.lm2\b' % re.escape(name))


def named_by_tests(name, self_file):
    hits = []
    pat = file_pattern(name)
    for f in sorted(os.listdir(TESTS)):
        if not f.endswith('.lm2') or f == self_file:
            continue
        if pat.search(read(os.path.join(TESTS, f))):
            hits.append(f)
    return hits


def named_by_tools(name):
    hits = []
    pat = file_pattern(name)
    for root in TOOLS:
        for dp, dn, fn in os.walk(root):
            if 'previous-lmx-implementation' in dp.replace('\\', '/'):
                continue  # the archived former implementation is not an entry of the present tools
            for f in fn:
                if not f.endswith(SCRIPT_EXT):
                    continue
                p = os.path.join(dp, f)
                try:
                    if pat.search(read(p)):
                        hits.append(os.path.relpath(p, 'C:/Nyasha_Planet/LMX').replace('\\', '/'))
                except OSError:
                    pass
    return hits[:4]


def results(path):
    out = {}
    if not os.path.exists(path):
        return out
    for line in read(path).split('\n'):
        parts = line.split('|')
        if len(parts) >= 4:
            out[parts[0]] = (parts[1], parts[2], '|'.join(parts[3:]))
    return out


def main():
    res_path, out_path = sys.argv[1], sys.argv[2]
    res = results(res_path)
    listed = listed_names()
    files = sorted(f for f in os.listdir(TESTS) if f.endswith('.lm2') and os.path.basename(f) not in listed)
    rows = []
    for f in files:
        text = read(os.path.join(TESTS, f))
        n = f[:-4]
        runs = len(re.findall(r'^ *run:', text, re.M))
        a = named_by_tests(f[:-4], f)
        b = named_by_tools(n)
        r = res.get(n)
        result = ('%s; entry %s; %s' % (r[0], r[1], r[2])) if r else ('no run line' if runs == 0 else 'not run')
        rows.append((f, runs, a, b, result, head_comment(text)))
    lines = ['# The test files without a row of the acceptance table (haiku, 22 December 2026)', '',
             'Made by `dev/k3-work/haiku/gen_tests_without_case.py` from the kernel tests (%d files without a row of tools/lmx_dev/acceptance_cases.tsv); the translation and run of each file with a run: line by `run_f5.sh` (one at a time, the tree of main f5a8f3aca, the shared tool at COMMIT 6002690d3 copied beside it). Column (a): the test files that name the file (a module or a list a case uses). Column (b): the tool and script files that name it (an entry). Column (c): the one translation and run; exit 0 is the run passing, and the reason is given otherwise. Column (d) is left to opus: the head comment is what the file says it tested; nothing is deleted.' % len(rows), '',
             '| file | run: lines | (a) named by tests | (b) named by tools | (c) translate and run once | head comment (what it says it tests) |',
             '|---|---|---|---|---|---|']
    for f, runs, a, b, result, head in rows:
        lines.append('| %s | %d | %s | %s | %s | %s |' % (f, runs, ', '.join(a) or '-', ', '.join(b) or '-', result.replace('|', '/'), head.replace('|', '/')))
    lines += ['', '## Not named by any test or tool (candidates for (d); column (c) says whether each one runs, and nothing is deleted)', '']
    for f, runs, a, b, result, head in rows:
        if not a and not b:
            lines.append('- %s (run: %d): %s' % (f, runs, head))
    io.open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('rows', len(rows), '| results read', len(res), '| written', out_path)


if __name__ == '__main__':
    main()
