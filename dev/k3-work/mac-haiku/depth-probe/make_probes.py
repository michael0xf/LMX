#!/usr/bin/env python3
# mac-haiku, 27 Dec 2026: depth-call probes for examples (dev/k3-work/examples/depth-call).
# Each pair: probe_N.lm2 writes the call as .(2)PATH(ARGS); twin_N.lm2 writes it as PATH(ARGS, depth := 2).
# The two files differ only in the call line; this script checks that and writes both.
# The forms are copied from docs/spec/examples/operator_depth/003 and 005 (depth prefix, depth := named argument),
# lmx-dev/kernel-3/tests/context_two_in_group.lm2 (context: inputs) and docs/spec/tools/throws in f3_03b (throws, catch).
# Nothing is run here: the twin is the oracle, and no value is asserted in the files.
import difflib, os

HERE = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.join(HERE, 'programs')

def probe_call(path, args):
    return '.(2)' + path + '(' + args + ')'

def twin_call(path, args):
    return path + '(' + args + ', depth := 2)'

PAIRS = []

PAIRS.append((1, 'root field k is read by f; the caller has its own k of the same name', 'Probe\\Callee\\f', '1', '''\
# probe 1: f reads k, the root field of Probe set above (k := 9); the caller Caller\\go has its own k of the same name (3)
Probe:
    k :int 9
    Callee:
        return: int
        f:
            x :int
            depth :int 0
            return: x + k
    Caller:
        return: int
        go:
            k :int 3
            return: @@CALL@@
        return: int
        run:
            return: Caller\\go()
    return: int
    run:
        k := 9
        return: Caller\\run()
end: Probe
'''))

PAIRS.append((2, 'f has a context: input k; the caller has a context place k with default 3', 'Probe\\Callee\\f', '1', '''\
# probe 2: f takes k as a context: input; the caller Caller\\go declares context: k with default 3; the root field k is 9 and is not read
Probe:
    k :int 9
    Callee:
        return: int
        f:
            x :int
            depth :int 0
            context: k :int
            return: x + k
    Caller:
        return: int
        go:
            context: k :int 3
            return: @@CALL@@
        return: int
        run:
            return: Caller\\go()
    return: int
    run:
        return: Caller\\run()
end: Probe
'''))

PAIRS.append((3, 'owner record: the owner calls a stranger, which calls the owner method back under depth', 'Probe\\Owner\\f', 'x', '''\
# probe 3: Owner calls Stranger\\call; Stranger calls Owner\\f back; f reads the place n of its owner (9), the active owner's place
Probe:
    Owner:
        n :int 9
        return: int
        f:
            x :int
            depth :int 0
            return: x + n
        return: int
        go:
            return: Probe\\Stranger\\call(1)
    Stranger:
        return: int
        call:
            x :int
            return: @@CALL@@
    return: int
    run:
        return: Probe\\Owner\\go()
end: Probe
'''))

PAIRS.append((4, 'f declares throws: NotChosen; the caller catches it after the depth call (caught)', 'Probe\\Callee\\f', '1', '''\
# probe 4 (caught): f declares throws: NotChosen and throws it when x > 0; Caller\\go catches NotChosen after the depth call
Probe:
    Callee:
        return: int
        f:
            x :int
            depth :int 0
            throws: NotChosen
            if: x > 0
                throw: NotChosen()
            return: x
    Caller:
        return: int
        go:
            value :int
            value := @@CALL@@
            catch:
                NotChosen:
                    return: 7
            return: value
        return: int
        run:
            return: Caller\\go()
    return: int
    run:
        return: Caller\\run()
end: Probe
'''))

PAIRS.append((5, 'f declares throws: NotChosen; the caller does not catch it, but declares it in its throws (not caught)', 'Probe\\Callee\\f', '1', '''\
# probe 5 (not caught): f declares throws: NotChosen and throws it when x > 0; Caller\\go does not catch it and declares it
Probe:
    Callee:
        return: int
        f:
            x :int
            depth :int 0
            throws: NotChosen
            if: x > 0
                throw: NotChosen()
            return: x
    Caller:
        return: int
        go:
            throws: copy(@(Probe\\Callee\\f\\throws))
            return: @@CALL@@
        return: int
        run:
            throws: copy(@(Caller\\go\\throws))
            return: Caller\\go()
    return: int
    run:
        throws: copy(@(Caller\\run\\throws))
        return: Caller\\run()
end: Probe
'''))

PAIRS.append((6, 'the depth call inside a while loop', 'Probe\\Callee\\h', 'i', '''\
# probe 6: the depth call is run once per pass of a while loop; the total is summed over the passes
Probe:
    Callee:
        return: int
        h:
            x :int
            depth :int 0
            return: x + 1
    Loop:
        return: int
        go:
            i :int 0
            total :int 0
            step :int 0
            while: i < 2
                step := @@CALL@@
                total := total + step
                i := i + 1
            return: total
        return: int
        run:
            return: Loop\\go()
    return: int
    run:
        return: Loop\\run()
end: Probe
'''))

PAIRS.append((7, 'the depth call as an actual of another call', 'Probe\\Callee\\h', '1', '''\
# probe 7: the depth call is the first actual of Pair\\add; the second actual is 5
Probe:
    Callee:
        return: int
        h:
            x :int
            depth :int 0
            return: x + 1
    Pair:
        return: int
        add:
            a :int
            b :int
            return: a + b
    Outer:
        return: int
        go:
            return: Probe\\Pair\\add(@@CALL@@, 5)
        return: int
        run:
            return: Outer\\go()
    return: int
    run:
        return: Outer\\run()
end: Probe
'''))

# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from one_return import one_return

for n, what, path, args, template in PAIRS:
    probe_text = template.replace('@@CALL@@', probe_call(path, args))
    twin_text = template.replace('@@CALL@@', twin_call(path, args))
    changed = [l for l in difflib.unified_diff(probe_text.splitlines(), twin_text.splitlines(), lineterm='', n=0)
               if l[:1] in '+-' and l[:3] not in ('+++', '---')]
    assert len(changed) == 2, (n, changed)   # one removed line and one added line: the call line
    with open(os.path.join(PROG, f'probe_{n}.lm2'), 'w', encoding='utf-8') as f:
        f.write(one_return(probe_text))
    with open(os.path.join(PROG, f'twin_{n}.lm2'), 'w', encoding='utf-8') as f:
        f.write(one_return(twin_text))
    print(f'pair {n}: {what}')
    print('   probe:', probe_call(path, args))
    print('   twin: ', twin_call(path, args))
