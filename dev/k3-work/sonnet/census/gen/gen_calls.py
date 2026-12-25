import sys, pathlib
# (name, [formal lines], return TYPE, [body lines], casts of the two actuals)
INT = ["int: a b"]
M = []
def m(name, body, formals=INT, result="int", casts=("", "")):
    M.append((name, formals, result, body.strip("\n").split("\n"), casts))
m("least", r"""
return: a < b ? a : b""")
m("middle", r"""
return: Probe\g_least\least(a, b) * 3 + Probe\g_least\least(b, a + 1)""")
m("chain", r"""
return: Probe\g_middle\middle(a, b) - Probe\g_middle\middle(b, a)""")
m("summed", r"""
return: a <= 0 ? b : Probe\g_summed\summed(a - 1, b + a)""")
m("climbed", r"""
if: a <= 0
    return: b
return: a + Probe\g_climbed\climbed(a - 1, b)""")
m("even", r"""
return: a <= 0 ? 1 : Probe\g_odd\odd(a - 1, b)""")
m("odd", r"""
return: a <= 0 ? 0 : Probe\g_even\even(a - 1, b)""")
m("small", r"""
return: a * b + a""", formals=["schar: a", "uchar: b"], result="short", casts=("(cast: (schar) ", "(cast: (uchar) "))
m("handed", r"""
x :int Probe\g_small\small(a, b)
c :schar a
y :int Probe\g_small\small(c, b + 1)
return: x * 3 + y""")
m("unsigned_one", r"""
return: (cast: (int) ((a + b) >> 1))""", formals=["uint: a b"], casts=("(cast: (uint) ", "(cast: (uint) "))
m("given_unsigned", r"""
u :uint a
return: Probe\g_unsigned_one\unsigned_one(u, b) + Probe\g_unsigned_one\unsigned_one(b, a)""")
m("summing", r"""
return: a - b * 2 + c * 3 - d * 5""", formals=["int: a b c d"], casts=("", ""))
m("nested", r"""
return: Probe\g_summing\summing(Probe\g_summing\summing(a, 1, 2, 3), b, Probe\g_summing\summing(b, a, b, a), Probe\g_least\least(a, 7))""")
m("looped", r"""
r :int 0
i :int 0
while: Probe\g_least\least(i, 9) < 9
    r += Probe\g_middle\middle(i, b)
    i++
Probe\g_chain\chain(a, b)
r += a > 0 ? Probe\g_least\least(a, b) : Probe\g_middle\middle(b, a)
return: r""")

VALUES = [-300, -129, -7, -1, 0, 1, 2, 5, 13, 127, 128, 255, 300]

def probe(indent):
    out = []
    for name, formals, result, body, casts in M:
        out.append(indent + "g_%s:" % name)
        for f in formals:
            out.append(indent + "    " + f)
        out.append(indent + "    return: " + result)
        out.append(indent + "    %s:" % name)
        out += [indent + "        " + l for l in body]
        out.append(indent + "---")
    return out

head = '''include: "<stddef.h>"

# SLJIT, the calls inside a unit (design, section 2): a method and the methods its calls reach are compiled into one block of code, and each gives one number by the
# C of the program, by the interpreter and by that code, over a table of arguments. A call out of the graph's methods is not of this slice.
'''
text = head + "Probe:\n" + "\n".join(probe("    ")) + "\n\n"
lines = ["SljitCalls:", "    import: @layout"]
shapes = {}
for name, formals, result, body, casts in M:
    key = (tuple(formals), result)
    if key not in shapes:
        label = "S%d" % len(shapes)
        shapes[key] = label
        lines.append("    Shape%s:" % label)
        lines += ["        " + f for f in formals] + ["        return: " + result, "    %s :: @Shape%s" % (label, label)]
lines += '''    node_word:
        structure :@KernelLmx
        word :@char
        return: @KernelLmx
        named:
            return: SljitEmit\\node_word\\named(structure word)
    ---
    # the value the interpreter gives for method of group with two actuals of TYPE int; 1 where it returned it
    walked:
        group :@KernelLmx
        method :@KernelLmx
        a :int
        b :int
        count :int
        answer :@longlong
        return: int
        asked:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            result :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            arguments :@KernelLmx Graph\\arena_parent_count\\create(arena 0 (cast: (size_t) count))
            if: result = 0 || arguments = 0
                return: 0
            slots :@@ (cast: (@@) arguments\\storage)
            number :@KernelLmx Literal\\arena_spelled\\system(arena "int")
            negative_a :int 0
            magnitude_a :longlong (cast: (longlong) a)
            if: a < 0
                negative_a := 1
                magnitude_a := 0 - magnitude_a
            negative_b :int 0
            magnitude_b :longlong (cast: (longlong) b)
            if: b < 0
                negative_b := 1
                magnitude_b := 0 - magnitude_b
            slots[0] := Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena number negative_a (cast: (ulonglong) magnitude_a))
            slots[1] := Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena number negative_b (cast: (ulonglong) magnitude_b))
            if: count = 4
                slots[2] := Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena number negative_b (cast: (ulonglong) magnitude_b))
                slots[3] := Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena number negative_a (cast: (ulonglong) magnitude_a))
            said :@char 0
            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group method arguments result @said)
            if: flow != Interpreter\\flows\\returned
                # a refusal is no value: it is said in its own words and the pair is not answered
                if: said != 0
                    c.printf("the interpreter: %s\\n" said)
                return: 0
            answer@ := (cast: (longlong) result\\magnitude)
            if: result\\negative != 0
                answer@ := 0 - answer@
            return: 1
    ---
    # the argument at place i of the table of edges
    edge:
        i :int
        return: int
        at:'''.split("\n")
for i, v in enumerate(VALUES[:-1]):
    lines += ["            if: i = %d" % i, "                return: %s" % (v if v >= 0 else "0 - %d" % -v)]
lines.append("            return: %d" % VALUES[-1])
source = "Probe:\\n" + "\\n".join(line.replace(chr(92), chr(92) * 2) for line in probe("    ")) + "\\n"
source += "".join("Probe\\\\g_%s\\\\%s(%s)\\n" % (name, name, "1, 2, 3, 4" if "int: a b c d" in formals else "1, 2") for name, formals, _, _, _ in M)
lines += ['    ---', '    return: int', '    run:',
          '        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())',
          '        source :@char "%s"' % source,
          '        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))',
          '        graph :@KernelLmx sys.fromLmx(arena text)', '        if: graph = 0', '            return: 2',
          '        made :@KernelLmx sys.translate(graph)', '        if: made = 0', '            return: 3',
          '        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)',
          '        if: length(answer\\errors) != 0U || answer\\l1 = 0', '            return: 4',
          '        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)', '        if: lowered = 0', '            return: 5',
          '        probe :@KernelLmx SljitCalls\\node_word\\named(lowered "Probe")',
          '        live :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())',
          '        own_probe :@KernelLmx SljitCalls\\node_word\\named(live "Probe")',
          '        if: probe = 0 || own_probe = 0', '            return: 6',
          '        fault :int 0', '        edges :int %d' % len(VALUES), '        wrong :int 0']
for k, (name, formals, result, body, casts) in enumerate(M):
    s = shapes[(tuple(formals), result)]
    close = [")" if c else "" for c in casts]
    call = "%sx%s %sy%s" % (casts[0], close[0], casts[1], close[1])
    four = "int: a b c d" in formals
    if four:
        call = "x y y x"
    lines += ['        group_%s :@KernelLmx SljitCalls\\node_word\\named(probe "g_%s")' % (name, name),
              '        live_%s :@KernelLmx SljitCalls\\node_word\\named(own_probe "g_%s")' % (name, name),
              '        if: group_%s = 0 || live_%s = 0' % (name, name), '            return: %d' % (100 + k),
              '        method_%s :@KernelLmx SljitCalls\\node_word\\named(live_%s "%s")' % (name, name, name),
              '        fault := 0',
              '        code_%s :@ SljitUnit\\compile\\made(lowered, "Probe\\\\g_%s\\\\%s", @fault)' % (name, name, name),
              '        if: code_%s = 0 || fault != 0 || method_%s = 0' % (name, name),
              '            c.printf("%s: not written, %%d\\n" fault)' % name,
              '            wrong += 1',
              '        else:',
              '            f_%s :@%s code_%s' % (name, s, name),
              '            i_%s :int 0' % name,
              '            seen_%s :int 0' % name,
              '            while: i_%s < edges && seen_%s = 0' % (name, name),
              '                x :int SljitCalls\\edge\\at(i_%s)' % name,
              '                j :int 0',
              '                while: j < edges && seen_%s = 0' % name,
              '                    y :int SljitCalls\\edge\\at(j)',
              '                    expected :int Probe\\g_%s\\%s(%s)' % (name, name, call),
              '                    got :int f_%s(%s)' % (name, call),
              '                    other :longlong 0LL',
              '                    if: SljitCalls\\walked\\asked(live_%s method_%s x y %d @other) = 0' % (name, name, 4 if four else 2),
              '                        c.printf("%s(%%d %%d): not answered by the interpreter\\n" x y)' % name,
              '                        seen_%s := 1' % name,
              '                    else:',
              '                        if: got != expected || other != (cast: (longlong) expected)',
              '                            c.printf("%s(%%d %%d): C %%d, SLJIT %%d, interpreter %%lld\\n" x y expected got other)' % name,
              '                            seen_%s := 1' % name,
              '                    j += 1',
              '                i_%s += 1' % name,
              '            wrong += seen_%s' % name,
              '            c.sljit_free_code(code_%s, 0)' % name]
lines += ['        if: wrong != 0', '            c.printf("sljit calls: %d methods wrong\\n" wrong)', '            return: 1',
          '        c.printf("sljit calls: %d methods, C = interpreter = SLJIT over every pair of edges\\n")' % len(M), '        return: 0', 'end: SljitCalls', '']
text += "\n".join(lines)
pathlib.Path(sys.argv[1]).write_text(text, encoding="utf-8", newline="\n")
print(len(M), "methods")
