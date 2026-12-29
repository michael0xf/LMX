#!/usr/bin/env python3
# made-ancestor (mac-haiku, 29 December 2026; mac-opus's request): a Structure Big with N fields f0 ... f(N-1), each :int with its own
# value, and two Structures inside it: Worker, whose method reads the ancestor's name f7, and Quiet, whose method does not read it.
# The probe makes a thread of each (sys.thread) and reports, for the ancestor of the thread's graph (Thread\item_to_ref_lmx\graph(worker)
# then parent): length; cells that are not 0; cells that are 0; cells whose TYPE is absent; cells with a name (Names\arena_slot\lookup in
# the thread's arena); the name and the value of f7; the bytes of the thread's arena (the sum of chunk\used along the chain from arena\first).
# Two variants per N: the translator road (the compiled method) and the letter road (the same graph, run by the interpreter).
# For N = 1 there is no f7: the read is then of f0 (k = min(7, N - 1)).
# Nothing is run here: the runs come after mac's table. The probe needs the kernel's modules, which are visible only from the tests folder
# of the tree being prepared. Names checked by reading (mac-finder): absent_pointer types.lm2:1445, chunk\used layout.lm2:257,
# arena\first layout.lm2:271, Thread\item_to_ref_lmx thread.lm2:100. The value of f7 is read through its cell: a field :int is the
# number itself (its record has no Structure header), so the cell's content is read as an int pointer, never through \storage.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
SIZES = [1, 75, 750]

PROBE = '''Probe:
    import: @layout
    return: int
    Report:
        worker :@KernelLmx
        return: int
        tell:
            graph :@KernelLmx Thread\\item_to_ref_lmx\\graph(worker)
            if: graph = 0
                return: 1
            ancestor :@KernelLmx graph\\parent
            if: ancestor = 0
                return: 2
            thread_arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(worker)
            slots :@@ (cast: (@@) ancestor\\storage)
            count :size_t length(ancestor)
            nonzero :int 0
            zero :int 0
            absent :int 0
            named :int 0
            at :size_t 0U
            while: at < count
                cell :@@ slots + at
                at := at + 1U
                if: cell@ = 0
                    zero := zero + 1
                else:
                    nonzero := nonzero + 1
                    if: Records\\value\\type_of((cast: (@byte) cell@)) = Types\\arena_to_ref_lmx\\absent_pointer(thread_arena)
                        absent := absent + 1
                    if: Names\\arena_slot\\lookup(thread_arena cell) != 0
                        named := named + 1
            seven :@@ slots + {K}
            name_seven :@KernelLmx Names\\arena_slot\\lookup(thread_arena seven)
            value_seven :int (cast: (@int) seven@)@
            bytes :size_t usage\\bytes(thread_arena)
            c.printf("length %d, non-zero %d, zero %d, absent %d, named %d\\n" (cast: (int) count) nonzero zero absent named)
            c.printf("f{K} name ")
            if: name_seven != 0
                c.printf("%.*s" (cast: (int) length(name_seven)) (cast: (@char) name_seven\\storage))
            else:
                c.printf("-")
            c.printf(" value %d, arena bytes %zu\\n" value_seven bytes)
            c.fflush(c.stdout)
            return: 0
        usage:
            arena :@KernelArena
            return: size_t
            bytes:
                total :size_t 0U
                chunk :@KernelChunk arena\\first
                while: chunk != 0
                    total += chunk\\used
                    chunk := chunk\\next
                return: total
    run:
        reader :@KernelLmx sys.thread(@(Big\\Worker))
        quiet :@KernelLmx sys.thread(@(Big\\Quiet))
        if: reader = 0 || quiet = 0
            return: 3
        c.printf("reader\\n")
        c.fflush(c.stdout)
        Report\\tell(reader)
        c.printf("quiet\\n")
        c.fflush(c.stdout)
        Report\\tell(quiet)
        return: 0
end: Probe
'''


def big(n):
    k = min(7, n - 1)
    lines = ['Big:']
    lines += ['    f%d :int %d' % (i, 1000 + i) for i in range(n)]
    lines += [
        '    Worker:',
        '        mark :int 0',
        '        read:',
        '            return: int',
            '            of:',
        '                return: f%d' % k,
        '    Quiet:',
        '        mark :int 0',
        '        idle:',
        '            return: int',
        '            of:',
        '                return: 0',
    ]
    return '\n'.join(lines) + '\n'


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    head = 'include: "<stdio.h>"\n\n'
    for n in SIZES:
        k = min(7, n - 1)
        probe = PROBE.replace('{K}', str(k))
        body = head + big(n) + '\n' + probe
        body = body.replace('end: Probe\n', '')
        (OUT / ('made_ancestor_n%d.lm2' % n)).write_text(body + 'end: Probe\n', encoding='utf-8')
        (OUT / ('made_ancestor_n%d_letter.lm2' % n)).write_text(body + '\n' + block(), encoding='utf-8')
    print('written', 2 * len(SIZES), 'programs for N =', SIZES)


if __name__ == '__main__':
    main()
