#!/usr/bin/env python3
# The bridge's four names over Arrays: arrayInfo, arrayRead, arrayAdmit, arrayWrite (opus and mac-opus, 28 December; drafts: docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx
# :139-161 and SEQUENCES_IMPLEMENTATION.md, section 4). The module with the signatures is mac-sonnet's (dev/k3-work/mac-sonnet/fxkernel).
# A name of the module is a field that holds the address of a method of a group of its own, as the face of the library holds its operations: a call of two names takes the
# inputs and the result of the field's method. A group with its statements written straight in it takes no actuals (measured on 230, 28 December).
#   python3 -B apply.py TREE   (kernel/fxkernel.lm2; after mac-sonnet/fxkernel)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/fxkernel.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")

ARENA = """arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
"""
# the Array or the Structure behind the input `WHAT`, and the TYPE of its descriptor
HELD = """if: WHAT = 0
    throw: FxKernelFailure()
""" + ARENA + """held :@KernelLmx (cast: (@KernelLmx) WHAT)
of_held :@KernelLmx Records\\value\\type_of((cast: (@byte) held))
if: of_held = 0
    throw: FxKernelFailure()
shape :@KernelTypeFields (cast: (@KernelTypeFields) of_held\\storage)
"""
DENSE = "if: shape\\family = Types\\arena_to_ref_lmx\\characters(arena) && (shape\\target)@ != 0\n"


def indented(text, width):
    return "".join(" " * width + line + "\n" for line in text.rstrip("\n").split("\n"))


def name(word, inputs, failures, statements):
    global t
    start = t.index("        " + word + ":\n            ")
    end = t.find("        ---\n", start)
    if end < 0:
        end = t.index("    FxKernel:\n", start)
    group = t[start:end]
    old = "                throws: FxKernelFailure\n                throw: FxKernelFailure()\n"
    assert group.count(old) == 1, (word, group)
    t = t[:start] + group.replace(old, indented("throws: " + failures, 16) + indented(statements, 16)) + t[end:]


head = "    FxKernelBody:\n"
assert t.count(head) == 1
t = t.replace(head, """    # what arrayInfo answers: a value with these fields, one of its own for each call
    FxArrayInfo:
        arrayType :@ 0
        elementType :@ 0
        elementBits :int 0
        dense :int 0
        maxLength :int 0
""" + head)

name("arrayInfo", "source :@\nreturn: @", "FxKernelFailure", HELD.replace("WHAT", "source") + """element :@KernelLmx Types\\arena_to_ref_lmx\\pointer(arena)
packed :int 0
""" + DENSE + """    element := (cast: (@KernelLmx) (shape\\target)@)
    if: ConversionTable\\arithmetic_class\\of(arena element) >= 0
        packed := 1
made :[1]FxArrayInfo
made[0]\\elementType := (cast: (@) element)
made[0]\\arrayType := (cast: (@) Builder\\arena_element_count_to_ref_lmx\\array(arena element 1U 0))
width :size_t Types\\item\\bytes(element)
made[0]\\elementBits := (cast: (int) (width * 8U))
made[0]\\dense := packed
made[0]\\maxLength := 2147483647
if: width > 1U
    made[0]\\maxLength := (cast: (int) (2147483647U / width))
return: (cast: (@) @made[0])""")

name("arrayRead", "source :@\nindex :int\nreturn: @", "FxKernelFailure ReceiverIndex", HELD.replace("WHAT", "source") + """if: index < 0 || (cast: (size_t) index) >= length(held)
    throw: ReceiverIndex()
""" + DENSE + """    element :@KernelLmx (cast: (@KernelLmx) (shape\\target)@)
    if: ConversionTable\\arithmetic_class\\of(arena element) >= 0
        # a dense element goes on as a record of its own TYPE: the raw address in the storage has no TYPE before it
        boxed :@byte Records\\arena_description_source\\write(arena element (cast: (@) ((cast: (@byte) held\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element))))
        if: boxed = 0
            throw: FxKernelFailure()
        return: (cast: (@) boxed)
# an Array of addresses and a Structure give the stored reference itself
return: ((cast: (@@) held\\storage))[index]""")

name("arrayAdmit", "@: target value\nreturn: @", "FxKernelFailure SequenceElement", HELD.replace("WHAT", "target") + DENSE + """    element :@KernelLmx (cast: (@KernelLmx) (shape\\target)@)
    if: ConversionTable\\arithmetic_class\\of(arena element) >= 0
        if: value = 0
            throw: SequenceElement()
        from :@KernelLmx Records\\value\\type_of((cast: (@byte) value))
        if: from = element
            return: value
        if: from = 0 || ConversionTable\\admits\\allowed(arena from element) = 0
            throw: SequenceElement()
        zero :[64]char
        Memory\\destination_value_count\\fill(@zero[0] 0 64U)
        prepared :@byte Records\\arena_description_source\\write(arena element (cast: (@) @zero[0]))
        if: prepared = 0 || Names\\arena_from_value_into_place\\converted(arena from value element (cast: (@) prepared)) != 0
            throw: FxKernelFailure()
        return: (cast: (@) prepared)
# an Array of addresses takes the reference itself, whatever stood there
return: value""")

name("arrayWrite", "target :@\nindex :int\nvalue :@", "FxKernelFailure ReceiverIndex", HELD.replace("WHAT", "target") + """if: index < 0 || (cast: (size_t) index) >= length(held)
    throw: ReceiverIndex()
element :@KernelLmx 0
packed :int 0
""" + DENSE + """    element := (cast: (@KernelLmx) (shape\\target)@)
    if: ConversionTable\\arithmetic_class\\of(arena element) >= 0
        packed := 1
if: packed != 0
    # one already admitted value, written by the layout of the target: no converter runs here
    if: value = 0 || Records\\value\\type_of((cast: (@byte) value)) != element
        throw: FxKernelFailure()
    Memory\\destination_source_count\\copy((cast: (@byte) held\\storage) + (cast: (size_t) index) * Types\\item\\bytes(element), (cast: (@byte) value), Types\\item\\bytes(element))
else:
    ((cast: (@@) held\\storage))[index] := value""")

p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the bridge's arrayInfo, arrayRead, arrayAdmit, arrayWrite")
