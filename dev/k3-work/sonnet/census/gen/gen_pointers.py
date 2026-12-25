import sys, pathlib
# (name, [formal lines], return TYPE, [body lines], actual expressions over the buffer b and the step k)
M = []
def m(name, formals, result, body, actuals):
    M.append((name, formals, result, body.strip("\n").split("\n"), actuals))
m("bytes", ["@byte: p", "int: i"], "int", r"""
return: p[i] + p[i + 1] * 256""", ["(cast: (@byte) b)", "k"])
m("signed", ["@schar: p", "int: i"], "int", r"""
return: p[i] * 3 + p[i + 2]""", ["(cast: (@schar) b)", "k"])
m("halves", ["@short: p", "int: i"], "int", r"""
return: p[i] - p[i + 1]""", ["(cast: (@short) b)", "k"])
m("unsigned_halves", ["@ushort: p", "int: i"], "int", r"""
return: p[i] + p[i + 1]""", ["(cast: (@ushort) b)", "k"])
m("words", ["@uint: p", "int: i"], "int", r"""
return: (cast: (int) (p[i] >> 4))""", ["(cast: (@uint) b)", "k"])
m("recast", ["@int: p", "int: i"], "int", r"""
q :@byte (cast: (@byte) p)
r :@ q
s :@int (cast: (@int) r)
return: q[i] + q[i + 1] * 256 + s[i]""", ["(cast: (@int) b)", "k"])
m("opaque", ["@KernelLmx: x", "@KernelLmx: y"], "int", r"""
return: x = y ? 1 : 2""", ["(cast: (@KernelLmx) b)", "(cast: (@KernelLmx) (b + k))"])
m("unnamed", ["@@: table", "int: i"], "int", r"""
q :@ table[i]
return: q = 0 ? 5 : 7""", ["(cast: (@@) b)", "k"])
m("null", ["@byte: p", "int: i"], "int", r"""
q :@byte 0
if: i > 3
    q := p
return: q = 0 ? 11 : q[i]""", ["(cast: (@byte) b)", "k"])
WRITES = []
def w(name, formals, body, actuals):
    m(name, formals, "int", body, actuals); WRITES.append(name)
w("stores", ["@uchar: p", "int: v"], r"""
p[1] := v
p[2] := v * 3
p[3] += 250
p[4]++
return: p[1] + p[2] * 256 + p[3] * 65536""", ["(cast: (@uchar) b)", "k * 119"])
w("short_stores", ["@short: p", "int: v"], r"""
p[0] := v
p[1] := v - 40000
p[2] += v
return: p[0] + p[1] + p[2]""", ["(cast: (@short) b)", "k * 9001"])

def probe(indent):
    out = []
    for name, formals, result, body, actuals in M:
        out += [indent + "g_%s:" % name] + [indent + "    " + f for f in formals] + [indent + "    return: " + result, indent + "    %s:" % name]
        out += [indent + "        " + line for line in body] + [indent + "---"]
    return out

text = '''include: "<stddef.h>"
include: "<string.h>"

# SLJIT, pointer TYPEs (design slice 3, step 1): each method gives one number, and leaves one store, by the C of the program and by the code SLJIT made of its L1 text.
# A pointee the module does not describe is void: the pointer is a word, and nothing is read through it. The interpreter has no C pointer to be handed here.
''' + "Probe:\n" + "\n".join(probe("    ")) + "\n\n"
lines = ["SljitPointers:", "    import: @layout"]
for k, (name, formals, result, body, actuals) in enumerate(M):
    lines += ["    Shape%d:" % k] + ["        " + f for f in formals] + ["        return: " + result, "    S%d :: @Shape%d" % (k, k)]
lines += r'''    node_word:
        structure :@KernelLmx
        word :@char
        return: @KernelLmx
        named:
            return: SljitEmit\node_word\named(structure word)
    ---
    # a buffer of 64 bytes, the same for both roads: no byte of it is 0 and both signs of a byte stand in it
    filled:
        to :@byte
        return: int
        with:
            i :int 0
            while: i < 64
                to[i] := (cast: (byte) (i * 37 + 201))
                i += 1
            return: 0
    ---
    return: int
    run:'''.split("\n")
source = "Probe:\\n" + "\\n".join(line.replace("\\", "\\\\") for line in probe("    ")) + "\\n"
zero = {"(cast: (@byte) b)": "0", "(cast: (@schar) b)": "0", "(cast: (@short) b)": "0", "(cast: (@ushort) b)": "0", "(cast: (@uint) b)": "0", "(cast: (@int) b)": "0",
        "(cast: (@KernelLmx) b)": "0", "(cast: (@KernelLmx) (b + k))": "0", "(cast: (@@) b)": "0", "(cast: (@uchar) b)": "0", "k": "0", "k * 119": "0", "k * 9001": "0"}
source += "".join("Probe\\\\g_%s\\\\%s(%s)\\n" % (name, name, ", ".join(zero[a] for a in actuals)) for name, _, _, _, actuals in M)
lines += ['        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())',
          '        source :@char "%s"' % source,
          '        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))',
          '        graph :@KernelLmx sys.fromLmx(arena text)', '        if: graph = 0', '            return: 2',
          '        made :@KernelLmx sys.translate(graph)', '        if: made = 0', '            return: 3',
          '        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)',
          '        if: length(answer\\errors) != 0U || answer\\l1 = 0', '            return: 4',
          '        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)', '        if: lowered = 0', '            return: 5',
          '        probe :@KernelLmx SljitPointers\\node_word\\named(lowered "Probe")', '        if: probe = 0', '            return: 6',
          '        one :@byte (cast: (@byte) Memory\\count_size\\allocate(64U 1U))',
          '        other :@byte (cast: (@byte) Memory\\count_size\\allocate(64U 1U))',
          '        if: one = 0 || other = 0', '            return: 7',
          '        fault :int 0', '        wrong :int 0']
for k, (name, formals, result, body, actuals) in enumerate(M):
    def on(buffer):
        return " ".join(a.replace("(b + k)", "(%s + k)" % buffer).replace(") b)", ") %s)" % buffer) for a in actuals)
    lines += ['        group_%s :@KernelLmx SljitPointers\\node_word\\named(probe "g_%s")' % (name, name),
              '        if: group_%s = 0' % name, '            return: %d' % (100 + k),
              '        fault := 0',
              '        code_%s :@ SljitEmit\\method\\compile(group_%s, SljitPointers\\node_word\\named(group_%s "%s"), @fault)' % (name, name, name, name),
              '        if: code_%s = 0 || fault != 0' % name,
              '            c.printf("%s: not written, %%d\\n" fault)' % name,
              '            wrong += 1',
              '        else:',
              '            f_%s :@S%d code_%s' % (name, k, name),
              '            k_%s :int 0' % name,
              '            seen_%s :int 0' % name,
              '            while: k_%s < 8 && seen_%s = 0' % (name, name),
              '                k :int k_%s' % name,
              '                SljitPointers\\filled\\with(one)',
              '                SljitPointers\\filled\\with(other)',
              '                expected :int Probe\\g_%s\\%s(%s)' % (name, name, on("one").replace(" (cast", ", (cast").replace(" k", ", k") if False else ", ".join(on("one").split("\x00")) if False else ", ".join(a.replace("(b + k)", "(one + k)").replace(") b)", ") one)") for a in actuals)),
              '                got :int f_%s(%s)' % (name, ", ".join(a.replace("(b + k)", "(other + k)").replace(") b)", ") other)") for a in actuals)),
              ] 
    if name == "opaque":
        # one buffer for both roads: the answer is of the two addresses
        lines[-1] = lines[-1].replace("other", "one")
    lines += ['                if: got != expected || c.memcmp(one other 64U) != 0',
              '                    c.printf("%s(%%d): C %%d, SLJIT %%d\\n" k expected got)' % name,
              '                    seen_%s := 1' % name,
              '                k_%s += 1' % name,
              '            wrong += seen_%s' % name,
              '            c.sljit_free_code(code_%s, 0)' % name]
lines += ['        Memory\\address\\free(one)', '        Memory\\address\\free(other)',
          '        if: wrong != 0', '            c.printf("sljit pointers: %d methods wrong\\n" wrong)', '            return: 1',
          '        c.printf("sljit pointers: %d methods, C = SLJIT, values and stores\\n")' % len(M), '        return: 0', 'end: SljitPointers', '']
pathlib.Path(sys.argv[1]).write_text(text + "\n".join(lines), encoding="utf-8", newline="\n")
print(len(M), "methods")
