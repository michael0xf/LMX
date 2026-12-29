"""Audit one IndependentProbe in the generated C from 231 or the December 29 repair.
Run from the checkout root with python3 merge_bytes.py /path/to/lmx [--plain] [--extra 1000].
The temporary observer does not allocate records in the measured arena.
"""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent

# Report allocations in every arena, then select only the chunks counted by
# IndependentProbe. Match record addresses via the TYPE prefix (Linux LP64).
TAKE = r'''
    if (audit_merge)
        fprintf(stderr, "alloc %p %p %zu %zu %zu %zu\n",
                (void *)chunk, (void *)(start+padding), lm_count[0],
                from-chunk->used, padding, lm_behind[0]);
'''
DUMP = r'''
    for (KernelChunk *p=arena->first; p; p=p->next)
        fprintf(stderr, "chunk %p\n", (void *)p);
    KernelLmx *child = NULL;
    int depth = 0;
    for (KernelLmx *p=item; p; child=p, p=p->parent, depth++) {
        if (depth>32) abort();
        fprintf(stderr, "node %d %p %p %zu\n", depth, (void *)p, p->storage, p->length);
        for (size_t j=0; j<p->length; j++) {
            void *v=((void **)p->storage)[j];
            if (v && v!=child) {
                const char *role = !depth ? "n" :
                    (TYPE_OF(v)==ABSENT(arena) ? "absent" : "other");
                fprintf(stderr, "cell %d %p %s\n", depth, v, role);
            }
        }
    }
'''


def insert(c, pattern, before='', after=''):
    lines = re.findall(pattern, c, re.M)
    if len(lines) != 1:
        raise ValueError(f"Check generated C, expected one match of {pattern}, found {len(lines)}")
    return c.replace(lines[0], before + lines[0] + after, 1)


def observe(c):
    dump = DUMP
    for marker, symbol in [('TYPE_OF', 'Records_value_type_of'), ('ABSENT', 'Types_arena_to_ref_lmx_absent_pointer')]:
        dump = dump.replace(marker, re.search(r'l_' + symbol + r'_[0-9a-f]+', c).group())
    c = insert(c, r'^    \(chunk->used\) = .*from \+ padding.*lm_behind.*;', before=TAKE)
    c = insert(c, r'^    KernelLmx \* item = l_Arrays_merged_source_to_ref_lmx_made_.*;',
               before='    audit_merge=1;\n', after='\n    audit_merge=0;')
    c = insert(c, r'^    size_t after = l_IndependentProbe_usage_bytes_.*;', after=dump)
    c = insert(c, r'^    cells\[0\] = \(\(\(\(void \*\)source\)\)\);',
               after=r'''
    if (audit_merge) fprintf(stderr, "sources %p %p\n", (void *)one, one->storage);''')
    return 'static int audit_merge;\n' + c


def report(proc):
    chunks, events, roles = set(), [], {}
    for line in proc.stderr.splitlines():
        x = line.split()
        if not x:
            continue
        if x[0] == 'chunk':
            chunks.add(x[1])
        elif x[0] == 'alloc':
            events.append(x)
        elif x[0] == 'sources':
            roles[int(x[1], 16)-8] = roles[int(x[2], 16)] = 'sources'
        elif x[0] == 'node':
            roles[int(x[2], 16)-8] = roles[int(x[3], 16)] = 'node ' + x[1]
        elif x[0] == 'cell':
            roles[int(x[2], 16)-8] = x[3] + ' at depth ' + x[1]
        else:
            print(line)
    totals, count, padding = {}, 0, 0
    for _, chunk, base, size, gap, pad, tail in events:
        if chunk in chunks:
            label = roles.get(int(base, 16), 'unclassified')
            sizes = totals.setdefault(label, [])
            sizes.append(int(size))
            count += 1
            padding += int(gap) + int(pad) + int(tail)
    print(proc.stdout.strip())
    for label, sizes in totals.items():
        print(f'{label:22} {len(sizes):5} requests {sum(sizes):7} bytes')
    total = padding + sum(map(sum, totals.values()))
    print(f'padding and gaps {padding}, total {total} in {count} requests, probe exit {proc.returncode}')
    match = re.search(r'^merge bytes (\d+)', proc.stdout, re.M)
    if not match or total != int(match[1]) or 'unclassified' in totals:
        raise ValueError('Check the arena delta and allocation roles before interpreting the result')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tool', type=Path)
    parser.add_argument('--extra', type=int, default=0)
    parser.add_argument('--plain', action='store_true', help='omit independent in the temporary model')
    args = parser.parse_args()
    tool = args.tool.resolve()
    text = (HERE/'independent_merge.lm2').read_text()
    if args.plain:
        text = text.replace('    independent:\n        Model:\n            n :int 7',
                            '    Model:\n        n :int 7')
        text = text.replace('        if: parent(root) != 0\n            return: 3\n', '')
    with tempfile.TemporaryDirectory() as temp:
        d = Path(temp)
        src, out = d/'src'/'test', d/'out'
        src.mkdir(parents=True)
        out.mkdir()
        (src/'probe.lm2').write_text(text)
        for i in range(args.extra):
            (src/f'unused{i}.lm2').write_text(f'Unused{i}:\n    num :int {9000+i}\n')
        (d/'recipe.lm2').write_text('recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n')
        (d/'program.lm2').write_text('IndependentProbe.run()\n')
        subprocess.run([tool, d/'recipe.lm2', d/'src', d/'program.lm2', out], check=True)
        code = out/'lmx.c'
        code.write_text(observe(code.read_text()))
        subprocess.run(['sh', '-ec', '''
            . tools/lmx_dev/target_row.sh
            lmx_target "$1.build" ""
            gcc $CFLAGS -o "$2/lmx" "$2/lmx.c" $LIBS
        ''', 'compile', tool, out], check=True)
        result = subprocess.run([out/'lmx'], capture_output=True, text=True)
        report(result)
        return result.returncode


if __name__ == '__main__':
    raise SystemExit(main())
