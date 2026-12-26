# Makes a tool print why a product starts whole (read by why.py): at every place that asks the kernel's graph a line
# "WHY-SITE kind writing", and after the judging (Walk state_asks_to_int judged) the verdict, the asked methods and the calls among
# them. why_apply.py [KERNEL_FOLDER], on a copy of the kernel only; build the tool from it and build a product with it.
import re, sys

K = sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel"


def rw(f, fn):
    s = open(K + "/" + f, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    s = fn(s, nl)
    open(K + "/" + f, "w", encoding="utf-8", newline="").write(s)


def tag(t):
    return 'c.fprintf(c.stderr "WHY-SITE %s %%zu\\n" state\\writing)' % t


def ind(line):
    return line[:len(line) - len(line.lstrip())]


def walk(s, nl):
    lines = s.split(nl)
    hits = [(i, "reads-graph") for i, l in enumerate(lines) if re.search(r"^\s+state\\reads_graph\[state\\writing\] := 1$", l)]
    assert len(hits) == 2, len(hits)
    calls = [i for i, l in enumerate(lines) if "state_default_to_int\\asking(state" in l or "Walk\\state_to_int\\asking(state)" in l]
    assert len(calls) == 5, len(calls)
    hits += list(zip(calls, ["required-default", "required-default", "writes-pointer-member", "held-splice", "by-number"]))
    for i, t in sorted(hits, reverse=True):
        line = lines[i]
        if line.strip().startswith("if: ") and "&& Walk\\state_to_int\\asking" in line:
            cond = line.strip()[4:].split(" && Walk\\state_to_int\\asking")[0]
            lines[i:i] = [ind(line) + "if: " + cond, ind(line) + "    " + tag(t)]
        else:
            lines[i:i] = [ind(line) + tag(t)]
    return nl.join(lines)


def unit(s, nl):
    old = "                arena\\own_candidate := own" + nl
    assert s.count(old) == 1
    new = ['                c.fprintf(c.stderr "WHY-VERDICT own %d r0 %d kernel_end %zu root_asks %d\\n" own (cast: (int) (state\\r0 != 0)) arena\\kernel_end state\\root_asks)',
           '                n := 1U',
           '                while: n < count',
           '                    if: asked[n] != 0',
           '                        shown :@char Walk\\state_node_to_ref_char\\c_name(state (cast: (@KernelLmx) state\\reach[n - 1U]))',
           '                        if: shown != 0',
           '                            c.fprintf(c.stderr "WHY-M %zu %d %d %d %s\\n" n (cast: (int) (kernel[n])) (cast: (int) (n < state\\asks_room && state\\asks[n] != 0)) (cast: (int) (n < state\\root_room && state\\root_called[n] != 0)) shown)',
           '                            Memory\\address\\free(shown)',
           '                    n := n + 1U',
           '                why_e :size_t 0U',
           '                while: why_e < state\\call_count',
           '                    size_t: a := state\\call_from[why_e], b := state\\call_to[why_e]',
           '                    if: a < count && b < count && asked[b] != 0 && asked[a] != 0',
           '                        c.fprintf(c.stderr "WHY-E %zu %zu\\n" a b)',
           '                    why_e := why_e + 1U']
    return s.replace(old, nl.join(new) + nl + old)


rw("walk.lm2", walk)
rw("unit.lm2", unit)
print("ok")
