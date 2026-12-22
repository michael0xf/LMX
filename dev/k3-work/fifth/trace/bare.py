"""A glued TYPE is ONE value wherever it stands (READER-FORMS-20261222 section 7): a field whose value is the composite Structure, named by that very Structure."""
import io
K = 'dev/k3-work/fifth/kernel-3/kernel/'
T = 'dev/k3-work/fifth/kernel-3/tests/'


def patch(path, pairs):
    s = io.open(path, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d of %r' % (path, s.count(a), a[:100]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


R = K + 'reader.lm2'
s = io.open(R, encoding='utf-8', newline='').read()
a = s.index("        # a TYPE where a value stands: its parts are fields of the list, one by one\n")
b = s.index("        # A word with a ( or a [ glued after it", a)
s = s[:a] + """        # a TYPE where a value stands is ONE value: the Structure of its parts, the field's value, named by that very Structure as a word is named by itself (READER-FORMS-20261222
        # section 7; LMX_grammar :913 «The prefixes and the base form a single head», 4.2 the group «is retained with that prefix»)
        bare:
            made :@KernelLmx Reader\\state_at_past_colon_to_ref_lmx\\parts(state at past 0)
            if: made = 0
                return: 1
            if: Names\\arena_address_record\\bind(state\\arena made made) != 0
                return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
            if: Reader\\state_list_value_to_int\\append(state state\\open (cast: (@byte) made)) != 0
                return: 1
            state\\at := past
            return: 0
""" + s[b:]
s = s.replace("return: Reader\\state_at_past_to_int\\spread(state at chain_end)", "return: Reader\\state_at_past_to_int\\bare(state at chain_end)")
s = s.replace("and elsewhere, where it is a TYPE, its parts as fields", "and elsewhere, where it is a TYPE, one value, the Structure of its parts")
s = s.replace("and elsewhere, where it is a TYPE, its parts as\n            # fields", "and elsewhere, where it is a TYPE, one\n            # value, the Structure of its parts")
io.open(R, 'w', encoding='utf-8', newline='').write(s)

P = K + 'printer.lm2'
patch(P, [
    ("""        declaration :int 14
""", """        declaration :int 14
        # a glued TYPE standing as a value: the Structure of its parts, named by that very Structure (a bare word is named by itself the same way)
        composite :int 15
"""),
    ("""            if: name = 0
                return: Printer\\field\\group
            # a Structure named by the variable""", """            if: name = 0
                return: Printer\\field\\group
            if: (cast: (@byte) name) = value
                return: Printer\\field\\composite
            # a Structure named by the variable"""),
    ("""            if: kind = Printer\\field\\atom
                Printer\\state_name_column\\written(state name column)
                return
""", """            if: kind = Printer\\field\\atom || kind = Printer\\field\\composite
                Printer\\state_name_column\\written(state name column)
                return
"""),
])

W = K + 'writer.lm2'
patch(W, [
    ("""                if: step = GraphWalk\\step\\begin
                    Writer\\state\\begin(state)
""", """                # a glued TYPE as a value is written by its name, side by side as the Reader reads it: the walk does not go into it
                if: step = GraphWalk\\step\\begin && state\\walk\\kind = Printer\\field\\composite
                    GraphWalk\\walk\\skip(state\\walk)
                    Writer\\state\\leaf(state)
                    continue
                if: step = GraphWalk\\step\\begin
                    Writer\\state\\begin(state)
"""),
    ("""            if: kind = Printer\\field\\literal
                if: Writer\\arena_name_to_int\\numeral""", """            if: kind = Printer\\field\\composite
                Writer\\state_name\\written(state state\\walk\\name)
                return
            if: kind = Printer\\field\\literal
                if: Writer\\arena_name_to_int\\numeral"""),
    ("""                if: kind = Printer\\field\\atom || kind = Printer\\field\\literal || kind = Printer\\field\\skip
""", """                if: kind = Printer\\field\\atom || kind = Printer\\field\\literal || kind = Printer\\field\\skip || kind = Printer\\field\\composite
"""),
])

D = T + 'graph_dump.lm2'
patch(D, [
    ("""                if: family = Types\\arena_to_ref_lmx\\structure(arena)
                    body :@KernelLmx (cast: (@KernelLmx) value)
                    indent\\add(indent_at@)
""", """                if: family = Types\\arena_to_ref_lmx\\structure(arena) && name != 0 && (cast: (@byte) name) = value
                    # a glued TYPE as a value: one field, its parts under it
                    bare :@KernelLmx (cast: (@KernelLmx) value)
                    indent\\add(indent_at@)
                    word\\add("atom parts=")
                    decimal\\add((cast: (ulonglong) counted\\fields(bare)))
                    word\\add("\\n"),
                    indent_at@ := indent_at@ + 1U
                    return: bare
                if: family = Types\\arena_to_ref_lmx\\structure(arena)
                    body :@KernelLmx (cast: (@KernelLmx) value)
                    indent\\add(indent_at@)
"""),
])
