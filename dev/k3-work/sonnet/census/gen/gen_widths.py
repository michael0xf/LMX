import sys, pathlib
# (name, [formal lines], return TYPE, [body lines], casts of the two actuals)
INT = ["int: a b"]
M = []
def m(name, body, formals=INT, result="int", casts=("", "")):
    M.append((name, formals, result, body.strip("\n").split("\n"), casts))
m("stored", """
c :schar a
d :uchar a
e :short a
f :ushort a
g :char b
return: c + d * 1000 + e * 7 + f * 3 + g""")
m("promoted", """
c :schar a
d :uchar b
s :short a
w :ushort b
return: (c + d) * (d + 1) - s + (w - s) + (c < d) * 2 + (s < w) * 4""")
m("unary", """
d :uchar a
c :schar b
return: (d << 4) + (d >> 1) + (~d) * 3 + (-d) + (~c) * 5 + (-c) * 7 + (!d) + (c >> 2)""")
m("stepped", """
c :schar a
d :uchar a
s :ushort a
c += b
d++
++d
s -= b
e :uchar 255
e++
h :schar 127
h++
k :short 0
k--
r :int c + d * 1000 + s + e * 100000 + h * 3 + k
d += 250
d--
--d
r += d++ * 10
r += ++c
r += s--
return: r + d + c + s""")
m("compared", """
u :uint a
v :uint b
return: (u < v) + (u <= v) * 2 + (u > v) * 4 + (u >= v) * 8 + (u = v) * 16 + (u != v) * 32 + (a < v) * 64 + (u < b) * 128 + (a < b) * 256""")
m("wrapped", """
u :uint a
v :uint b
w :uint u * v + u - v
t :uint ~u
n :uint -u
r :int (cast: (int) (w >> 7)) + (cast: (int) (t >> 9)) + (cast: (int) (n >> 11))
u >>= 3
u += v
u ^= w
return: r + (cast: (int) (u >> 1))""")
m("widened", """
u :uint a
w :ulonglong u
x :longlong a
y :ulonglong a
z :longlong u
r :int (cast: (int) ((w * 3ULL + y) >> 30))
r += (x < w) * 5 + (y > w) * 11 + (z > x) * 17
r += (cast: (int) ((z + b) >> 3))
q :ulonglong b
q <<= 20
return: r + (cast: (int) (q >> 40))""")
m("sized", """
n :size_t a
k :size_t b
p :ptrdiff_t a
g :ulong b
return: (n > k) + (cast: (int) (n >> 20)) * 2 + (p < 0) * 8 + (cast: (int) ((g * 5UL) >> 4)) + (n - k < n) * 16""")
m("long_long", """
x :longlong a
x := x * b
x := x * 1000LL
y :longlong x >> 12
return: (cast: (int) y) + (x < 0) * 7 + (x > a) * 13""")
m("casted", """
return: (cast: (schar) a) + (cast: (uchar) b) * 512 + (cast: (int) ((cast: (uint) a) >> 9)) + (cast: (short) (a + b)) * 3 + (cast: (int) ((cast: (ushort) b) * 2))""")
m("chosen", """
c :schar a
d :uchar b
u :uint a
return: (c < 0 ? c - d : (a > b ? d : c)) + (cast: (int) ((a > 0 ? u : d) >> 5))""")
m("initial", """
c :schar 200
e :uchar 300
s :short 70000
t :ushort 70000
u :uint 4294967295U
q :ulonglong 18446744073709551615ULL
r :int c + e * 1000 + s + t * 7
if: u > a
    r += 1000000
if: q > b
    r += 2000000
return: r + (cast: (int) (u >> 28)) + (cast: (int) (q >> 60)) * 100 + a""")
m("counted", """
k :int 0
s :int 0
i :uchar 250
j :schar 120
while: k < b && k < 300
    i++
    j += 1
    k += 1
    s += i + j
return: s + a""")
m("formals", """
return: a * b + a""", formals=["schar: a", "uchar: b"], result="short", casts=("(cast: (schar) ", "(cast: (uchar) "))
m("narrow_result", """
return: a + b""", result="uchar")
m("wide_formals", """
return: (cast: (int) ((a + b) >> 2)) + (a < b) * 3""", formals=["uint: a b"], casts=("(cast: (uint) ", "(cast: (uint) "))

VALUES = [-100000, -65537, -32768, -300, -129, -128, -1, 0, 1, 127, 128, 255, 256, 32767, 32768, 65535, 100000]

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

# SLJIT, the integer widths (dev/k3-work/sonnet/SLJIT-CENSUS-20261225.md): each method gives one number by the C of the program, by the interpreter and by the code
# SLJIT made of its L1 text, over a table of arguments at the edges of each width. Every integer TYPE is declared, converted to, stepped, compared and shifted here;
# the values are the low bits of the TYPE a value is put into, as the two other roads keep them.
'''
text = head + "Probe:\n" + "\n".join(probe("    ")) + "\n\n"
lines = ["SljitWidths:", "    import: @layout"]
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
        answer :@longlong
        return: int
        asked:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            result :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            arguments :@KernelLmx Graph\\arena_parent_count\\create(arena 0 2U)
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
source = "Probe:\\n" + "\\n".join(probe("    ")) + "\\n"
source += "".join("Probe\\\\g_%s\\\\%s(1, 2)\\n" % (name, name) for name, _, _, _, _ in M)
lines += ['    ---', '    return: int', '    run:',
          '        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())',
          '        source :@char "%s"' % source,
          '        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))',
          '        graph :@KernelLmx sys.fromLmx(arena text)', '        if: graph = 0', '            return: 2',
          '        made :@KernelLmx sys.translate(graph)', '        if: made = 0', '            return: 3',
          '        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)',
          '        if: length(answer\\errors) != 0U || answer\\l1 = 0', '            return: 4',
          '        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)', '        if: lowered = 0', '            return: 5',
          '        probe :@KernelLmx SljitWidths\\node_word\\named(lowered "Probe")',
          '        live :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())',
          '        own_probe :@KernelLmx SljitWidths\\node_word\\named(live "Probe")',
          '        if: probe = 0 || own_probe = 0', '            return: 6',
          '        fault :int 0', '        edges :int %d' % len(VALUES), '        wrong :int 0']
for k, (name, formals, result, body, casts) in enumerate(M):
    s = shapes[(tuple(formals), result)]
    close = [")" if c else "" for c in casts]
    call = "%sx%s %sy%s" % (casts[0], close[0], casts[1], close[1])
    lines += ['        group_%s :@KernelLmx SljitWidths\\node_word\\named(probe "g_%s")' % (name, name),
              '        live_%s :@KernelLmx SljitWidths\\node_word\\named(own_probe "g_%s")' % (name, name),
              '        if: group_%s = 0 || live_%s = 0' % (name, name), '            return: %d' % (100 + k),
              '        method_%s :@KernelLmx SljitWidths\\node_word\\named(live_%s "%s")' % (name, name, name),
              '        fault := 0',
              '        code_%s :@ SljitEmit\\method\\compile(group_%s, SljitWidths\\node_word\\named(group_%s "%s"), @fault)' % (name, name, name, name),
              '        if: code_%s = 0 || fault != 0 || method_%s = 0' % (name, name),
              '            c.printf("%s: not written, %%d\\n" fault)' % name,
              '            wrong += 1',
              '        else:',
              '            f_%s :@%s code_%s' % (name, s, name),
              '            i_%s :int 0' % name,
              '            seen_%s :int 0' % name,
              '            while: i_%s < edges && seen_%s = 0' % (name, name),
              '                x :int SljitWidths\\edge\\at(i_%s)' % name,
              '                j :int 0',
              '                while: j < edges && seen_%s = 0' % name,
              '                    y :int SljitWidths\\edge\\at(j)',
              '                    expected :int Probe\\g_%s\\%s(%s)' % (name, name, call),
              '                    got :int f_%s(%s)' % (name, call),
              '                    other :longlong 0LL',
              '                    if: SljitWidths\\walked\\asked(live_%s method_%s x y @other) = 0' % (name, name),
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
lines += ['        if: wrong != 0', '            c.printf("sljit widths: %d methods wrong\\n" wrong)', '            return: 1',
          '        c.printf("sljit widths: %d methods, C = interpreter = SLJIT over every pair of edges\\n")' % len(M), '        return: 0', 'end: SljitWidths', '']
text += "\n".join(lines)
pathlib.Path(sys.argv[1]).write_text(text, encoding="utf-8", newline="\n")
print(len(M), "methods")
