import sys, pathlib
# (name, [formal lines], return TYPE, [body lines], casts of the two actuals)
INT = ["int: a b"]
M = []
def m(name, body, formals=INT, result="int", casts=("", "")):
    M.append((name, formals, result, body.strip("\n").split("\n"), casts))
m("locals", r"""
x :int 0
src :int 0
src := a
Memory\destination_source_count\copy(@x @src 4U)
return: x + b""")
m("formals", r"""
Memory\destination_source_count\copy(@a @b 4U)
return: a * 10 + b""")
m("through", r"""
x :int 0
q :@int @x
q[0] := a
return: x * 3 + b""")
m("elements", r"""
p :@int (cast: (@int) Memory\count_size\allocate(4U 4U))
p[0] := a
p[1] := b
q :@int @(p[1])
q[0] := q[0] + 10
r :int 0
r := p[0] * 3 + p[1]
Memory\address\free(p)
return: r""")
m("computed", r"""
p :@int (cast: (@int) Memory\count_size\allocate(4U 4U))
p[0] := a
p[1] := b
i :int 0
i := 1
q :@int 0
q := @(p[i])
r :int 0
r := q[0] + p[0] * 100
Memory\address\free(p)
return: r""")
m("small", r"""
c :byte 0
d :byte 0
c := (cast: (byte) a)
Memory\destination_source_count\copy(@d @c 1U)
return: d + b""")
m("looped", r"""
i :int 0
sum :int 0
q :@int @i
while: i < 5
    sum := sum + q[0] + a
    q[0] := q[0] + 1
return: sum + b""")

VALUES = [-7, -1, 0, 1, 2, 3, 300]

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

# SLJIT, the address of a place: of a local, of a formal, of an element; read, written and handed to a compiled method through it. Each method gives one number
# by the C of the program, by the interpreter and by the code SLJIT made.
'''
text = head + "Probe:\n" + "\n".join(probe("    ")) + "\n\n"
lines = ["SljitAddresses:", "    import: @layout"]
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
source = source.replace(chr(34), chr(92) + chr(34))
lines += ['    ---', '    return: int', '    run:',
          '        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())',
          '        source :@char "%s"' % source,
          '        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))',
          '        graph :@KernelLmx sys.fromLmx(arena text)', '        if: graph = 0', '            return: 2',
          '        made :@KernelLmx sys.translate(graph)', '        if: made = 0', '            return: 3',
          '        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)',
          '        if: length(answer\\errors) != 0U || answer\\l1 = 0', '            return: 4',
          '        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)', '        if: lowered = 0', '            return: 5',
          '        probe :@KernelLmx SljitAddresses\\node_word\\named(lowered "Probe")',
          '        live :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())',
          '        own_probe :@KernelLmx SljitAddresses\\node_word\\named(live "Probe")',
          '        if: probe = 0 || own_probe = 0', '            return: 6',
          '        fault :int 0', '        edges :int %d' % len(VALUES), '        wrong :int 0']
for k, (name, formals, result, body, casts) in enumerate(M):
    s = shapes[(tuple(formals), result)]
    close = [")" if c else "" for c in casts]
    call = "%sx%s %sy%s" % (casts[0], close[0], casts[1], close[1])
    four = "int: a b c d" in formals
    if four:
        call = "x y y x"
    lines += ['        group_%s :@KernelLmx SljitAddresses\\node_word\\named(probe "g_%s")' % (name, name),
              '        live_%s :@KernelLmx SljitAddresses\\node_word\\named(own_probe "g_%s")' % (name, name),
              '        if: group_%s = 0 || live_%s = 0' % (name, name), '            return: %d' % (100 + k),
              '        method_%s :@KernelLmx SljitAddresses\\node_word\\named(live_%s "%s")' % (name, name, name),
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
              '                x :int SljitAddresses\\edge\\at(i_%s)' % name,
              '                j :int 0',
              '                while: j < edges && seen_%s = 0' % name,
              '                    y :int SljitAddresses\\edge\\at(j)',
              '                    expected :int Probe\\g_%s\\%s(%s)' % (name, name, call),
              '                    got :int f_%s(%s)' % (name, call),
              '                    other :longlong 0LL',
              '                    if: SljitAddresses\\walked\\asked(live_%s method_%s x y %d @other) = 0' % (name, name, 4 if four else 2),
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
lines += ['        if: wrong != 0', '            c.printf("sljit addresses: %d methods wrong\\n" wrong)', '            return: 1',
          '        c.printf("sljit addresses: %d methods, C = interpreter = SLJIT over every pair of edges\\n")' % len(M), '        return: 0', 'end: SljitAddresses', '']
text += "\n".join(lines)
pathlib.Path(sys.argv[1]).write_text(text, encoding="utf-8", newline="\n")
print(len(M), "methods")
