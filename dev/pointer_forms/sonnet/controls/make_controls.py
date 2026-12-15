"""Write the controls of the documented declaration forms: programs/*.lm3 and EXPECTED.tsv.

    python -I -B dev/pointer_forms/sonnet/controls/make_controls.py

Sonnet, 1 December 2026 (FABLE-OPUS-POINTER-FORMS-20261201-01, phase A, point A4). Every expectation is written from
docs/spec before any run; a program that does not build is a finding and is not changed to make it pass. The harness is
the entry profile of the accepted rows entry_body: the file is a description of data, `run FILE 1 Case\\run` launches
the code `run`, and the observation is a line of the printed graph after the run.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
BS = chr(92)
ROWS = []
MODEL = ["Model:", "    int: x 1"]


def case(name, form, check, data, code, expected, line, rule, purpose):
    """One program: the data Structures before `run`, the code of `run`, the expected answer and printed line."""
    text = ["# %s: %s" % (name, purpose), "# Form: %s" % form, "# Norm: %s" % rule, "Case:", "    int: seen 0"]
    text += ["    " + d for d in data]
    text += ["    run:"] + ["        " + c for c in code]
    (HERE / "programs" / (name + ".lm3")).write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    ROWS.append((name, form, check, expected, line, rule))


def raw(name, form, check, lines, expected, line, rule, purpose):
    """One program written as it stands: the lines of the file, a Case with `run` among them."""
    text = ["# %s: %s" % (name, purpose), "# Form: %s" % form, "# Norm: %s" % rule] + lines
    (HERE / "programs" / (name + ".lm3")).write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    ROWS.append((name, form, check, expected, line, rule))


def accept(ident, form, data, before, rule):
    """The declaration alone is accepted and the next statement runs."""
    case(ident + "_accept", form, "accept", data, before + [form, "data\\seen := 42"], "exit 0", "int: seen 42", rule,
         "the declaration is accepted")


def absent(ident, form, name, data, before, rule):
    """A place declared without a value holds typed absence: it equals nil."""
    case(ident + "_absent", form, "absent", data, before + [form, "if: %s = nil" % name, "    data\\seen := 42"],
         "exit 0", "int: seen 42", rule + "; semantics :724 (nil by the absence state)", "no value, so it is nil")


def place(ident, form, name, data, rule):
    accept(ident, form, data, [], rule)
    absent(ident, form, name, data, [], rule)


def instance(ident, form, name, data, before, rule, length):
    """An Array declared without a value has its instance at once (step 2 of 29.12): `length(name)` is the product of the given lengths, 0 when one is not given."""
    case(ident + "_instance", form, "instance", data, before + [form, "data" + BS + "seen := length(%s) + %d" % (name, 42 - length)], "exit 0",
         "int: seen 42", rule + "; ARRAY_STORAGE #array-declaration (the declaration creates the instance, no uninit:Array)",
         "the declaration creates its instance: length %d" % length)


def place_instance(ident, form, name, data, rule, length):
    accept(ident, form, data, [], rule)
    instance(ident, form, name, data, [], rule, length)


def same_type(ident, form, name, other, data, before, rule):
    """Two spellings of one complete requirement have one TypeRef."""
    case(ident + "_same_type", form, "same type", data,
         before + [form, other + ": other", "if: typeof(%s) = typeof(other)" % name, "    data\\seen := 42"], "exit 0",
         "int: seen 42", rule, "its type is the type of %s" % other)


S1 = "TYPE_DECLARATION_FORMS section 1"
S2 = "TYPE_DECLARATION_FORMS section 2"
S6 = "TYPE_DECLARATION_FORMS section 6"
L18 = "L2 section 18 (L2_spec_ru.md:1030-1049); semantics :791"

# Section 1, the eight author-approved forms.
place("T01", "@Model: p", "p", MODEL, S1)
case("T01_assign", "@Model: p", "assign", MODEL,
     ["@Model: p", "p := Model", "p\\x := 5", "data\\seen := Model\\x + 37"], "exit 0", "int: seen 42",
     S1 + "; semantics :740 (a later address write)", "a later write of the existing Model gives its reference")
place("T02", "@int: left", "left", [], S1)
case("T02_assign", "@int: left", "assign", [],
     ["int: v 40", "@int: left", "left := @v", "data\\seen := \\left + 2"], "exit 0", "int: seen 42",
     S1 + "; section 2 (address initializer)", "an address written later is read through the reference")
place_instance("T03", "[]Model: arr", "arr", MODEL, S1, 0)
place_instance("T04", "[]int: values", "values", [], S1, 0)
accept("T05", "[]Model: arr [Model Model]", MODEL, [], S1)
case("T05_identity", "[]Model: arr [Model Model]", "identity", MODEL,
     ["[]Model: arr [Model Model]", "arr[0]\\x := 20", "data\\seen := Model\\x + arr[1]\\x + length(arr)"], "exit 0",
     "int: seen 42", S1 + " (both elements keep the reference identity of Model, no copy)",
     "two references to the one Model")
accept("T06", "[]Model: [Model Model]", MODEL, [], S1)
accept("T07", "[]int: values [1 2 3]", [], [], S1)
case("T07_values", "[]int: values [1 2 3]", "read", [],
     ["[]int: values [1 2 3]", "data\\seen := values[0] * 100 + values[2] * 10 + length(values)"], "exit 0",
     "int: seen 133", S1, "three elements in order")
accept("T08", "[]int: [1 2 3]", [], [], S1)
case("S1_empty", "[]int: cells []", "empty", [],
     ["[]int: cells []", "if: cells = nil", "    data\\seen := 1", "else:", "    data\\seen := 42 + length(cells)"],
     "exit 0", "int: seen 42", S1 + " (an explicit empty initializer creates an empty Array, not absence)",
     "the explicit [] is an empty array")
case("S1_null", "@int: q 0", "null", [],
     ["@int: q 0", "if: q = nil", "    data\\seen := 1", "else:", "    if: q = 0", "        data\\seen := 42"],
     "exit 0", "int: seen 42", S1 + " (an explicit 0 initializer of a pointer is null)", "0 is null, not absence")

# Section 2, composed types.
place("C01", "@@int: pp", "pp", [], S2)
place("C02", "@@@int: ppp", "ppp", [], S2)
place_instance("C03", "[]@int: pointers", "pointers", [], S2, 0)
place("C04", "@[]int: arrayPtr", "arrayPtr", [], S2)
case("C04_address", "@[]int: arrayPtr", "initializer", [],
     ["[]int: a [1 2 3]", "@[]int: arrayPtr @a", "if: arrayPtr = nil", "    data\\seen := 1", "else:",
      "    data\\seen := 42"], "exit 0", "int: seen 42", S2 + " (an address initializer after the name)",
     "an address initializer gives a value")
place_instance("C05", "[][]int: plane", "plane", [], S2, 0)
place_instance("C06", "[][][]int: arr", "arr", [], S2, 0)
place_instance("C07", "[][3]int: plane", "plane", [], S2, 0)
place_instance("C08", "[2][5]int: plane", "plane", [], S2, 10)
place_instance("C09", "[2]Model: models", "models", MODEL, S2, 2)
place_instance("C10", "[]@[]int: links", "links", [], S2, 0)
place_instance("C11", "[]@@int: chains", "chains", [], S2, 0)
place("C12", "@[]@int: pointerArrayPtr", "pointerArrayPtr", [], S2)
place_instance("C13", "[]@: refs", "refs", [], S2, 0)
place("C14", "@[]Model: modelsPtr", "modelsPtr", MODEL, S2)
case("C_order", "@[]int: b", "order", [],
     ["[]@int: a", "@[]int: b", "if: typeof(a) = typeof(b)", "    data\\seen := 1", "else:", "    data\\seen := 42"],
     "exit 0", "int: seen 42", S2 + " (the leftmost prefix is outermost)",
     "an array of references and a reference to an array are different types")
CHAIN = ["int: value 7", "@int: p1 @value", "@@int: p2 @p1", "@@@int: p3 @p2"]
case("C15_accept", "@@@int: p3 @p2", "accept", [], CHAIN + ["data\\seen := 42"], "exit 0", "int: seen 42",
     S2 + " (address initializers)", "the chain is declared")
case("C15_read", "@@@int: p3 @p2", "read", [], CHAIN + ["data\\seen := \\\\\\p3 + 35"], "exit 0", "int: seen 42",
     S2 + "; " + L18 + " (loads at any depth)", "three dereferences read the value")
case("C15_write", "@@@int: p3 @p2", "write", [], CHAIN + ["\\\\\\p3 := 40", "data\\seen := value + 2"], "exit 0",
     "int: seen 42", S2 + "; " + L18 + " (stores at any depth)", "three dereferences write the value")

# Section 6, dynamic prefix counts and the size vector.
accept("D01", "[](1)int: [1 2 3 4]", [], [], S6)
accept("D02", "@(2)int: ptr_to_ptr", [], [], S6)
same_type("D02", "@(2)int: ptr_to_ptr", "ptr_to_ptr", "@@int", [], [], S6)
accept("D03", "[](1 + 2)int: volume", [], [], S6)
same_type("D03", "[](1 + 2)int: volume", "volume", "[][][]int", [], [], S6)
accept("D04", "@(1 + 2)int: ptr3", [], [], S6)
same_type("D04", "@(1 + 2)int: ptr3", "ptr3", "@@@int", [], [], S6)
SIZES = ["[]int: sizes [2 2 3 3]"]
accept("D05", "[](sizes)int: customTypeArray", [], SIZES, S6)
same_type("D05", "[](sizes)int: customTypeArray", "customTypeArray", "[2][2][3][3]int", [], SIZES, S6)
accept("D06", "[](2)@(3)int: pointers", [], [], S6)
same_type("D06", "[](2)@(3)int: pointers", "pointers", "[][]@@@int", [], [], S6)
accept("D07", "@(3)[](2)int: arrayPtr", [], [], S6)
same_type("D07", "@(3)[](2)int: arrayPtr", "arrayPtr", "@@@[][]int", [], [], S6)
place_instance("D08", "[5]@: voidarray", "voidarray", [], S6, 5)
accept("D09", "[](2)@(3): arr", [], [], S6)
same_type("D09", "[](2)@(3): arr", "arr", "[][]@@@", [], [], S6)

# L2 section 18 (and the forms of section 2.2 that need no C type).
MYMODEL = MODEL + ["myModel:", "    int: x 40"]
place("L08", "@: p", "p", [], L18 + " (the first `@: p` declares an absent reference)")
case("L08_later", "@: p", "assign", MYMODEL, ["@: p", "p := myModel", "data\\seen := p\\x + 2"], "exit 0",
     "int: seen 42", L18 + " (a later address write imposes no model)", "a later write gives a target")
case("L01_null", "@: p 0", "null", [],
     ["@: p 0", "if: p = nil", "    data\\seen := 1", "else:", "    if: p = 0", "        data\\seen := 42"], "exit 0",
     "int: seen 42", L18 + " (`@: p 0` is an initialized null reference)", "null, not absence")
case("L02_target", "@: p myModel", "target", MYMODEL,
     ["@: p myModel", "p\\x := 30", "data\\seen := myModel\\x + 12"], "exit 0", "int: seen 42", L18,
     "the reference writes the existing Structure")
case("L03_null", "@Model: p 0", "null", MODEL,
     ["@Model: p 0", "if: p = nil", "    data\\seen := 1", "else:", "    if: p = 0", "        data\\seen := 42"],
     "exit 0", "int: seen 42", L18, "a null of the requirement")
case("L04_target", "@Model: ptr myModel", "target", MYMODEL,
     ["@Model: ptr myModel", "ptr\\x := 30", "data\\seen := myModel\\x + 12"], "exit 0", "int: seen 42", L18,
     "a satisfying Structure is the target")
case("L04_refusal", "@Model: ptr Other", "refusal", MODEL + ["Other:", "    double: y 1.0"],
     ["@Model: ptr Other", "data\\seen := 1"], "refusal", "", L18 + " (the head requires the target to satisfy Model)",
     "a Structure that does not satisfy Model is not admitted")
case("L09_method", "@: ptr method", "call", ["First:", "    data\\seen := 1", "Second:", "    data\\seen := 42"],
     ["@: ptr First", "ptr := Second", "ptr()"], "exit 0", "int: seen 42",
     "L2 section 18 (L2_spec_ru.md:1049-1050)", "`@: ptr method` writes the reference, an assignment writes another, and ptr() calls it")
case("L10_address", "@int: p @i", "address", [],
     ["int: i 5", "@int: p @i", "\\p := 42", "data\\seen := i"], "exit 0", "int: seen 42",
     L18 + "; L2_spec_ru.md:1057-1059 (`@x` addresses the local place)", "a write through the address of a local")
place("L05", "@size_t: count", "count", [], "L2 section 2.2 (L2_spec_ru.md:118-123)")
place("L06", "@@: storage", "storage", [], "L2 section 2.2 (L2_spec_ru.md:118-123)")
case("L07_null", "@@int: q 0", "null", [],
     ["@@int: q 0", "if: q = nil", "    data\\seen := 1", "else:", "    if: q = 0", "        data\\seen := 42"],
     "exit 0", "int: seen 42", S1 + " (an explicit 0 initializer of a pointer is null)", "a null of depth two")

# Plan 29.9 (next_core_tasks_v3.md:1516-1517): a qualified base Lib\T in both chains and a zero axis size.
P29 = "plan 29.9 (next_core_tasks_v3.md:1516-1518); " + S2
LIB = ["Lib:", "    T:", "        int: x 1", "    ---"]
place_instance("Q01", "[]@Lib\\T: refs", "refs", LIB, P29, 0)
same_type("Q01", "[]@Lib\\T: refs", "refs", "[]@Lib\\T", LIB, [], P29)
place("Q02", "@[]Lib\\T: arrayPtr", "arrayPtr", LIB, P29)
same_type("Q02", "@[]Lib\\T: arrayPtr", "arrayPtr", "@[]Lib\\T", LIB, [], P29)
case("Q_order", "@[]Lib\\T: b", "order", LIB,
     ["[]@Lib\\T: a", "@[]Lib\\T: b", "if: typeof(a) = typeof(b)", "    data\\seen := 1", "else:",
      "    data\\seen := 42"], "exit 0", "int: seen 42", P29 + " (the leftmost prefix is outermost)",
     "the two chains over the qualified base are different types")
ZERO = "plan 29.9; TYPE_DECLARATION_FORMS :487-501; ARRAY_STORAGE #shape-inference (ARRAY_STORAGE.en.md:632-634)"
place_instance("Z01", "[0]int: z", "z", [], ZERO + " (an initializer is still required for a ready empty value)", 0)
same_type("Z01", "[0]int: z", "z", "[0]int", [], [], ZERO)
case("Z01_open", "[0]int: z", "order", [],
     ["[]int: u", "[0]int: z", "if: typeof(z) = typeof(u)", "    data\\seen := 1", "else:", "    data\\seen := 42"],
     "exit 0", "int: seen 42", ZERO + " (an exact zero differs from an unspecified size)",
     "a zero axis is not an open axis")
for ident, form in (("Z02", "[2][0]int: m []"), ("Z03", "[0][]int: m []"), ("Z04", "[][0]int: m []")):
    case(ident + "_empty", form, "empty", [],
         [form, "if: m = nil", "    data\\seen := 1", "else:", "    data\\seen := 42 + length(m)"], "exit 0",
         "int: seen 42", ZERO + " (a ready empty value of length 0)", "a ready empty array")

# The author's equalities of prefix counts (Fable, 1 December 2026): one TypeRef for the two spellings.
EQ = "TYPE_DECLARATION_FORMS #extent-vector-prefix; LMX_blog/2026-12-01-type-prefix-forms.md"
same_type("E1", "@(2)int: a", "a", "@@int", [], [], EQ)
same_type("E2", "[](2)int: a", "a", "[][]int", [], [], EQ)
same_type("E3", "[]([2 3])Model: a", "a", "[2][3]Model", MODEL, [], EQ)
same_type("E4", "[]([2 3])int: a", "a", "[2][3]int", [], [], EQ)
case("E5_order", "[]([2 3])int: a", "order", [],
     ["[]([2 3])int: a", "[3][2]int: b", "if: typeof(a) = typeof(b)", "    data\\seen := 1", "else:",
      "    data\\seen := 42"], "exit 0", "int: seen 42", EQ + " (the sizes are the axes in written order)",
     "other axis sizes are another type")

# Generality at assignment (the author, 1 December 2026: a more general type admits a less general one, types do not
# change, the reverse is not admitted; ARRAY_STORAGE #array-admission). Opus's control group.
GEN = "TYPE_DECLARATION_FORMS #extent-vector-prefix; ARRAY_STORAGE #array-admission (by type, 16eabaca8)"
MATRIX = "[2][3]int: m [[1 2 3] [4 5 6]]"
THREE = "[3]Model: m [Model Model Model]"


def admits(ident, data, code, form, purpose):
    case(ident + "_admits", form, "admits", data, code, "exit 0", "int: seen 42", GEN, purpose)


def refused(ident, data, code, form, purpose):
    case(ident + "_refused", form, "refusal", data, code + ["data\\seen := 1"], "refusal", "", GEN, purpose)


STEP3 = "ARRAY_STORAGE #array-assignment; LMX_semantics #pointer-assignment; REVISION_2026-12-02 section 1; plan 29.12 step 3 (an assignment resizes nothing)"


def length_refused(ident, data, code, form, purpose):
    case(ident + "_length_refused", form, "refusal", data, code + ["data" + BS + "seen := 1"], "refusal", "", STEP3, purpose)


def same_length(ident, data, code, form, purpose):
    case(ident + "_same_length", form, "admits", data, code, "exit 0", "int: seen 42", STEP3, purpose)


length_refused("G1", [], [MATRIX, "[][]int: a", "a := m"], "[][]int: a",
               "two unspecified axes admit [2][3] by type, but a is empty and the assignment resizes nothing: refused by length")
same_length("G1", [], [MATRIX, "[][]int: a [[0 0 0] [0 0 0]]", "a := m", "data" + BS + "seen := length(a) + a[5] + 30"], "[][]int: a [[0 0 0] [0 0 0]]",
            "the same destination with the shape [2][3]: the elements are copied, the length stays 6, a[5] is the 6 of m")
case("G1_keeps", "[][]int: a", "same type", [],
     [MATRIX, "[][]int: a [[0 0 0] [0 0 0]]", "a := m", "[][]int: other", "if: typeof(a) = typeof(other)", "    data" + BS + "seen := 42"],
     "exit 0", "int: seen 42", GEN + " (the place keeps its type); " + STEP3, "an assignment does not change the place's type or length")
refused("G2", [], ["[][]int: u [[1 2 3] [4 5 6]]", "[2][3]int: b [[0 0 0] [0 0 0]]", "b := u"], "b := u",
        "two unspecified axes do not give [2][3]")
length_refused("G3", MODEL, [THREE, "[]Model: a", "a := m"], "[]Model: a",
               "[]Model admits [3]Model by type, but a is empty: refused by length")
# A literal of model elements (`[Model Model Model]`) answers run 4 on every candidate (T05_accept is open): the pair is written with declarations that carry no value, so a destination of the
# same fixed length stands for the dynamic one; the directed admission of `[]Model` over `[3]Model` is the part of G3 that waits for that literal.
same_length("G3", MODEL, ["[3]Model: m", "[3]Model: a", "a := m", "data" + BS + "seen := length(a) + 39"], "[3]Model: a",
            "a destination of three Model elements takes the three of m: the copy of described elements runs, the length stays 3")
refused("G4", MODEL, ["[]Model: u [Model Model]", THREE.replace(" m ", " b "), "b := u"], "b := u",
        "two elements are not [3]Model")
refused("G5", MODEL, ["[]Model: u [Model Model Model]", THREE.replace(" m ", " b "), "b := u"], "b := u",
        "the type decides, never the current length 3 (the author, 1 December)")
INTS = ["[]int: u [1 2 3]", "[3]int: b [0 0 0]"]
admits("G10", [], INTS + ["u := b", "data\\seen := length(u) + 39"], "u := b", "[]int admits [3]int")
refused("G11", [], INTS + ["b := u"], "b := u", "[3]int refuses []int of current length 3")
length_refused("G6", [], [MATRIX, "[]int: a", "a := m"], "[]int: a",
               "one open axis admits a flat matrix by type, but a is empty: refused by length")
same_length("G6", [], [MATRIX, "[]int: a [0 0 0 0 0 0]", "a := m", "data" + BS + "seen := length(a) + a[5] + 30"], "[]int: a [0 0 0 0 0 0]",
            "the directed admission (`[]int` takes a flat `[2][3]int`, not the reverse) and six elements for a destination of length 6: copied flat, the length stays 6, a[5] is the 6 of m")
refused("G7", [], ["[3][2]int: m [[1 2] [3 4] [5 6]]", "[2][3]int: b [[0 0 0] [0 0 0]]", "b := m"], "b := m",
        "the axis order is part of the requirement")
admits("G8", [], ["[3]int: s [1 2 3]", "@[]int: p 0", "p := @s", "data\\seen := 42"], "p := @s",
       "a reference to [] admits the address of [3]")
refused("G9", [], ["[]int: t [1 2]", "@[3]int: q 0", "q := @t"], "q := @t",
        "a reference to [3] refuses an Array of two")

# A program-name base head is carried as the record of its pieces until publish, which replaces it by the leaf
# {TypeRef value} or the absence record (Opus, 1 December; Fable 23.2): no program sees the carrier.
PUB = "DESIGN-TYPE-CONSUMER 4.3; Fable 23.2; Opus 1 December (publish replaces the carrier)"
case("P1_published", "@Model: p Model", "publish", MODEL + ["S:", "    @Model: p Model"],
     ["data\\seen := length(S\\[0]) + 41"], "exit 0", "int: seen 42", PUB,
     "the leaf stands where it was declared and its referent is Model, of one field")
case("P2_published_absent", "@Model: p", "publish", MODEL + ["S:", "    @Model: p"],
     ["if: S\\[0] = nil", "    data\\seen := 42"], "exit 0", "int: seen 42", PUB,
     "without a value the record is the absence of the composed TypeRef")

# The void Array (docs cc5782ef5, 1 December): an Array prefix without an element base requires no element type and
# is not `[]@`; admission by type; typed literals take the receiver's element type.
VOID = "TYPE_DECLARATION_FORMS #omitted-array-element-type, #initializer-literals; ARRAY_STORAGE (cc5782ef5)"
accept("V1", "[]: anyArray", [], [], VOID)
same_type("V2", "[](3): anyVolume", "anyVolume", "[][][]", [], [], VOID)
# `[]([2 3])` and `[2][3]` are FIXED void Arrays of volume 6: under the one rule of A9 (TYPE_DECLARATION_FORMS.md:193) they have no element layout, so declaring them as places is a
# build refusal (Opus's ruling, 2 December). Their TYPE equality is tested behind a pointer (V3p): a pointer place without a value builds no instance, so it passes already (a3a);
# the pointer-to-Array declaration WITH a value (`@[]int: p @a`) is step 4.
case("V3_same_type", "[]([2 3]): shaped", "refusal", [], ["[]([2 3]): shaped", "[2][3]: other", "if: typeof(shaped) = typeof(other)", "    data" + BS + "seen := 42"],
     "refusal", "", VOID + "; TYPE_DECLARATION_FORMS.md:193 (a fixed void Array of a nonzero volume has no element layout; as A9)",
     "both declarations are FIXED void Arrays of volume 6: a build refusal (answer 2, 'an Array of void has no element layout'); r1a accepted them only because no instance was built")
same_type("V3p", "@[]([2 3]): shaped", "shaped", "@[2][3]", [], [], VOID + "; TYPE_DECLARATION_FORMS #omitted-array-element-type (`[]([2 3])` is `[2][3]`; its TYPE is real behind a pointer; a pointer place without a value builds no instance)")
case("V4_length_refused", "a := m", "refusal", [], [MATRIX, "[]: a", "a := m", "data" + BS + "seen := 1"], "refusal", "", VOID + "; " + STEP3,
     "a void Array of one open axis admits any Array by type, but it is empty and has no layout to hold six ints: refused by length")
case("V4_empty_source", "a := e", "admits", [], ["[]: a", "[]int: e", "a := e", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", VOID + "; " + STEP3,
     "a void Array admits an empty Array of ints: the lengths agree (0), nothing is copied, the length stays 0")
case("V5_refused", "r := u", "refusal", [], ["[]int: u [1 2]", "[]@: r", "r := u", "data\\seen := 1"], "refusal", "",
     VOID, "`[]@` requires a reference Array; a dense int Array is refused")
case("V6_differs", "[]: a", "order", [],
     ["[]: a", "[]@: b", "if: typeof(a) = typeof(b)", "    data\\seen := 1", "else:", "    data\\seen := 42"],
     "exit 0", "int: seen 42", VOID, "the void Array is not the reference Array")
case("V7_refused", "b := a", "refusal", [],
     ["[]int: u [1 2]", "[]: a", "a := u", "[]int: b", "b := a", "data\\seen := 1"], "refusal", "", VOID,
     "the type `[]` establishes no int element")
case("V8_double", "[2][2]double: a [2 0; 0 4]", "accept", [],
     ["[2][2]double: a [2 0; 0 4]", "data\\seen := length(a) + 38"], "exit 0", "int: seen 42", VOID,
     "the literals take the double element of the place, no int Array first")
# ARRAY-ELEMENT-ROW (design/pointer-forms/ARRAY-ELEMENT-ROW.md): an Array of a described element that is neither int nor char. The
# expectations are written from the norm before the build: ARRAY_STORAGE section 2.4 (an Array stores elements of its declared element
# type directly), section 3 (`arr[k]` is one flat element index), TYPE_DECLARATION_FORMS #initializer-literals (a literal is written
# straight into the place of the required type).
ELEMENT = "ARRAY_STORAGE 2.4 and 3; TYPE_DECLARATION_FORMS #initializer-literals; ARRAY-ELEMENT-ROW"
case("V8b_length", "[3]double: a [1.5 2.5 3.5]", "accept", [],
     ["[3]double: a [1.5 2.5 3.5]", "data\\seen := length(a) + 39"], "exit 0", "int: seen 42", ELEMENT,
     "a dense Array of doubles has the length of its literal")
case("V8c_read", "a[1] = 2.5", "read", [],
     ["[3]double: a [1.5 2.5 3.5]", "if: a[1] = 2.5", "    data\\seen := 42"], "exit 0", "int: seen 42", ELEMENT,
     "the element at the flat index 1 holds the double written there")
case("V8d_write", "a[1] := 4.5", "write", [],
     ["[3]double: a [1.5 2.5 3.5]", "a[1] := 4.5", "if: a[1] = 4.5", "    data\\seen := 42"], "exit 0", "int: seen 42",
     ELEMENT, "a write at an index changes that element, the element keeps its double row")
case("V8e_neighbour", "a[1] := 4.5", "write", [],
     ["[3]double: a [1.5 2.5 3.5]", "a[1] := 4.5", "if: a[0] = 1.5", "    if: a[2] = 3.5", "        data\\seen := 42"],
     "exit 0", "int: seen 42", ELEMENT, "the write at index 1 leaves the elements at 0 and 2")
# Observed without an evaluator of doubles (the comparison of a double leaf is the step L2 of the plan: V8c..V8e wait for it): the declaration
# statement of an Array of the graph shows its elements after the run -- as a whole line only for a DATA field, a local one is printed inside the
# `run:` record --, and an int Array has its element write and read.
case("V8f_write_print", "a[1] := 4.5", "write", ["[3]double: a [1.5 2.5 3.5]"],
     ["data\\a[1] := 4.5", "data\\seen := 42"], "exit 0", "([3]double: a [1.5 4.5 3.5])", ELEMENT,
     "the element at flat index 1 holds the double written there, the others are as declared")
case("V8g_int_write", "a[1] := 7", "write", [],
     ["[3]int: a [1 2 3]", "a[1] := 7", "data\\seen := a[1] + 35"], "exit 0", "int: seen 42", ELEMENT,
     "a write at an index of an Array of int changes that element, read back by the index")
case("V8h_int_write_var", "a[1] := k", "write", [],
     ["[3]int: a [1 2 3]", "int: k 5", "a[1] := k", "data\\seen := a[1] + a[0] + a[2] + 33"], "exit 0", "int: seen 42", ELEMENT,
     "the value written is an expression, the other elements are unchanged")
case("V9_length_refused", "a := m", "refusal", [], [MATRIX, "[](2): a", "a := m", "data" + BS + "seen := 1"], "refusal", "", VOID + "; " + STEP3,
     "a void Array of two axes admits [2][3]int by type, but it is empty: refused by length")
case("V10_refused", "a := m", "refusal", [], [MATRIX, "[](3): a", "a := m", "data\\seen := 1"], "refusal", "", VOID,
     "three axes do not admit two")

# Plan 29.12, step 3 (design/revision-20261202/STEP3-ARRAY-ASSIGN.md): `destination := source` of two Arrays copies the admitted elements into the existing storage;
# descriptor, parent, TypeRef, length, storage and reserve of the destination stay; shape and element admission are checked before the first write, so a refusal writes
# nothing; the source stays a separate instance. The expectations are the norm's, written before the build.
case("S3_copy_local", "a := b", "copy", [], ["[3]int: a [1 2 3]", "[3]int: b [4 5 6]", "a := b", "data" + BS + "seen := a[0] + 38"], "exit 0", "int: seen 42", STEP3,
     "a frame place by name: the elements of b are in a")
# The later write into the source is an Array assignment too (`b := c`): the write of an int element is the gap of V8g/V8h, which this row must not wait for.
case("S3_source_independent", "a := b, b := c", "copy", [],
     ["[3]int: a [1 2 3]", "[3]int: b [4 5 6]", "[3]int: c [7 8 9]", "a := b", "b := c", "data" + BS + "seen := a[0] + 38"], "exit 0", "int: seen 42", STEP3,
     "the source stays its own instance: a later write into b (the elements of c) is not seen by a")
case("S3_self", "a := a", "copy", [], ["[3]int: a [1 2 3]", "a := a", "data" + BS + "seen := a[0] + a[1] + a[2] + 36"], "exit 0", "int: seen 42", STEP3,
     "the source is the destination: the snapshot is taken before the first write, nothing changes")
case("S3_double_row", "a := b of double", "copy", [], ["[2]double: a [1.5 2.5]", "[2]double: b [3.5 4.5]", "a := b", "data" + BS + "seen := 42"], "exit 0",
     "int: seen 42", STEP3, "an element of another row than int: the same description is a copy of the row, no branch per element type")
raw("S3_copy_data_path", "data" + BS + "arr := b", "copy",
    ["Case:", "    [3]int: arr [1 2 3]", "    int: seen 0", "    run:", "        [3]int: b [4 5 6]", "        data" + BS + "arr := b", "        data" + BS + "seen := arr[0] + 38"],
    "exit 0", "int: seen 42", STEP3, "a path `S" + BS + "a := b` into a DATA field: the same operation")
raw("S3_copy_structure_path", "S" + BS + "arr := b", "copy",
    ["Case:", "    int: seen 0", "    @: S ([3]int: arr [1 2 3])", "    run:", "        [3]int: b [4 5 6]", "        S" + BS + "arr := b", "        data" + BS + "seen := S" + BS + "arr[0] + 38"],
    "exit 0", "int: seen 42", STEP3, "a path into the field of a Structure: the same operation")
raw("S3_mismatch_no_write", "data" + BS + "d := s, d of 4, s of 3", "refusal",
    ["Case:", "    [4]int: d [1 2 3 4]", "    int: seen 0", "    run:", "        [3]int: s [7 8 9]", "        data" + BS + "d := s", "        data" + BS + "seen := 1"],
    "refusal", "([4]int: d [1 2 3 4])", STEP3, "a source of another length is refused before the first write: the destination prints as it was")
raw("S3_element_pair", "[3]i8: d := [3]int: s", "copy",
    ["Case:", "    [3]i8: d [1 2 3]", "    int: seen 0", "    run:", "        [3]int: s [5 100 7]", "        data" + BS + "d := s", "        data" + BS + "seen := 42"],
    "exit 0", "([3]i8: d [5 100 7])", STEP3 + "; SPEC-L1-4 (the table pair int -> i8)",
    "another element row is received by the pair of the table: the values arrive converted, the length and the row stay")
raw("S3_element_refused_no_write", "[3]i8: d := [3]int: s with 300", "refusal",
    ["Case:", "    [3]i8: d [1 2 3]", "    int: seen 0", "    run:", "        [3]int: s [5 300 7]", "        data" + BS + "d := s", "        data" + BS + "seen := 1"],
    "refusal", "([3]i8: d [1 2 3])", STEP3 + "; SPEC-L1-4 (the converter refuses 300)",
    "the second element is out of the row's range: every admission is made before the first write, so the first element is not written either")
raw("S3_retained_actual", "inspect(b) then inspect(c)", "copy",
    ["Case:", "    [3]int: held [1 2 3]", "    int: seen 0", "    inspect:", "        data" + BS + "seen := held[0] + 38", "    run:", "        [3]int: b [0 5 6]", "        [3]int: c [4 5 6]",
     "        inspect(b)", "        inspect(c)"],
    "exit 0", "int: seen 42", STEP3 + "; LMX_semantics #retained-data-frame",
    "an Array actual given twice to an existing DATA place is copied into it each time: after the second call held[0] is 4")

OK_EARLY = ["Case:", "    int: seen 0", "    run:", "        data" + BS + "seen := 42"]
# Plan 29.12, step 2 (design/revision-20261202/STEP2-ARRAY-INSTANCE.md): the declaration of an Array creates its instance; fixed when every length is given
# (storage at once, no capacity), dynamic otherwise (length 0, a reserve that is a multiple of the given lengths). The expectations are the norm's, written
# before the build; no row reads an element that was not written.
ARR = "ARRAY_STORAGE #array-declaration and #fixed-and-dynamic; REVISION_2026-12-02 section 2; plan 29.12 step 2"
case("A1_dynamic_empty", "[]int: a", "instance", [], ["[]int: a", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", ARR,
     "a dynamic Array without a value is an empty instance: length 0")
case("A1_capacity_zero", "[]int: a, sys" + BS + "capacity(a)", "instance", [], ["[]int: a", "data" + BS + "seen := sys" + BS + "capacity(a) + 42"], "exit 0", "int: seen 42", ARR,
     "no given length: reserve 0")
case("A1_required", "[]int: a, required: a", "explicit actual", [], ["[]int: a", "required: a", "data" + BS + "seen := 42"], "refusal", "", ARR + "; semantics #required-receiver",
     "an Array instance is not an explicit actual of this call")
case("A1_typeof", "[]int: a, typeof(a)", "instance", [], ["[]int: a", "[]int: b [1 2]", "if: typeof(a) = typeof(b)", "    data" + BS + "seen := 42"], "exit 0", "int: seen 42", ARR,
     "its type is the TypeRef []int")
case("A2_fixed_write_read", "[3]int: a, a[1] := 5", "instance", [], ["[3]int: a", "a[1] := 5", "data" + BS + "seen := a[1] + 37"], "exit 0", "int: seen 42", ARR,
     "a fixed Array: length 3 at once, a write at an index and the read give the written value (an unwritten element is never read)")
case("A2_fixed_length", "[3]int: a, length(a)", "instance", [], ["[3]int: a", "data" + BS + "seen := length(a) + 39"], "exit 0", "int: seen 42", ARR,
     "all lengths given: the length is the product")
case("A3_zero_fixed", "[0]int: a", "instance", [], ["[0]int: a", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", ARR,
     "a zero length is a given length: a fixed empty Array")
case("A4_dynamic_reserve", "[][3]int: a, sys" + BS + "capacity(a)", "instance", [], ["[][3]int: a", "int: reserve sys" + BS + "capacity(a)", "if: reserve % 3 = 0",
     "    data" + BS + "seen := 42"], "exit 0", "int: seen 42", ARR + "; the reserve is the implementation's, a multiple of the product of the given lengths",
     "a dynamic Array with one given axis: length 0, the reserve is a multiple of 3")
case("A5_computed_fixed", "[n]int: a with a computed n", "instance", [], ["int: n 4", "[n]int: a", "data" + BS + "seen := length(a) + 38"], "exit 0", "int: seen 42", ARR,
     "a computed length known at the reach of the declaration is a given length: fixed")
case("A6_axes_without_lengths", "[](2)int: a", "instance", [], ["[](2)int: a", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", ARR,
     "axes without lengths: dynamic, length 0")
case("A7_pointer_absent", "@[]int: p", "absent", [], ["@[]int: p", "if: p = nil", "    data" + BS + "seen := 42"], "exit 0", "int: seen 42", ARR + "; a pointer keeps its typed absence",
     "an Array pointer without a value is still absent: no instance of its target")
raw("A8_nil_refused", "[]int: a nil", "accept", ["[]int: a nil"] + OK_EARLY, "exit 0", "int: seen 42", ARR,
    "Case's run uses its own DATA; the unused root field stores its written value")
case("A8_nil_called", "[]int: a nil in CODE", "refusal", [], ["[]int: a nil", "data" + BS + "seen := 42"],
     "call refusal", "", ARR, "executing the Array declaration with nil refuses the call")
# The void Array: the element description is VOID as written, never the universal pointer (TYPE_DECLARATION_FORMS.md:193; ARRAY_STORAGE.en.md:69-73: "the generic
# void form does not invent an element layout, machine size or zero values. A void Array requirement is not `[]@`"). No layout to size it by: dynamic and empty.
VOIDARR = ARR + "; TYPE_DECLARATION_FORMS.md:193 and ARRAY_STORAGE.en.md:69-73 (the void Array has no element layout; it is not []@)"
case("A9_void_fixed_refused", "[3]: a", "refusal", [], ["[3]: a", "data" + BS + "seen := 42"], "refusal", "", VOIDARR,
     "a FIXED void Array of a nonzero length would invent a layout: a build refusal (answer 2, 'an Array of void has no element layout')")
case("A10_void_zero_fixed", "[0]: a", "instance", [], ["[0]: a", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", VOIDARR,
     "a zero length is a given length and needs no layout: a fixed empty instance")
case("A11_void_dynamic_empty", "[]: a", "instance", [], ["[]: a", "data" + BS + "seen := length(a) + 42"], "exit 0", "int: seen 42", VOIDARR,
     "a dynamic void Array is an empty instance: length 0, no storage, reserve 0 (no layout to size it by)")

# The graph retains every occurrence. Check same-level declarations in the DATA and CODE of Case's run.
SHADOW = "LMX_semantics #shadowing-levels; REVISION_2026-12-01 section 4; plan 29.11 step 1"
OK = ["Case:", "    int: seen 0", "    run:", "        data" + BS + "seen := 42"]
raw("R1_root_two", "int: x 1 / int: x 2 at the root", "accept",
    ["int: x 1", "int: x 2"] + OK, "exit 0", "int: seen 42", SHADOW, "both root fields can coexist while Case runs on its own DATA")
raw("R1_root_one", "int: x 1 at the root", "accept",
    ["int: x 1"] + OK, "exit 0", "int: seen 42", SHADOW, "one variable at the root is accepted")
raw("R2_data_two", "int: x 1 / int: x 2 in DATA", "refusal",
    ["Case:", "    int: seen 0", "    int: x 1", "    int: x 2", "    run:", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "two variables of one name in DATA are refused")
raw("R2_data_type_differs", "int: x 1 / char: x 65 in DATA", "refusal",
    ["Case:", "    int: seen 0", "    int: x 1", "    char: x 65", "    run:", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "the types do not matter: the second declaration of the name is refused")
raw("R2_data_no_value", "int: x 1 / int: x in DATA", "refusal",
    ["Case:", "    int: seen 0", "    int: x 1", "    int: x", "    run:", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "a second declaration without a value is refused as well")
raw("R3_code_two", "int: y 1 / int: y 2 in CODE", "refusal",
    ["Case:", "    int: seen 0", "    run:", "        int: y 1", "        int: y 2", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "two variables of one name in CODE are refused")
raw("R3_code_computed", "int: y 1 / int: y data" + BS + "seen in CODE", "refusal",
    ["Case:", "    int: seen 0", "    run:", "        int: y 1", "        int: y data" + BS + "seen", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "a computed declaration and a literal one of one name are refused")
raw("R4_block_two", "int: z 1 / int: z 2 in a block of if", "refusal",
    ["Case:", "    int: seen 0", "    run:", "        if: 1", "            int: z 1", "            int: z 2", "        data" + BS + "seen := 42"], "call refusal", "", SHADOW,
    "two variables of one name in the block of an if are refused")
raw("R5_shadow_data", "int: seen 7 in CODE over the field seen of DATA", "accept",
    ["Case:", "    int: seen 0", "    int: x 5", "    run:", "        int: x 6", "        data" + BS + "seen := x + 36"], "exit 0", "int: seen 42", SHADOW,
    "a declaration in CODE shadows the DATA field of its name (DATA and CODE are two levels)")
raw("R5_shadow_block", "int: y 1 outside, int: y 2 in a block", "accept",
    ["Case:", "    int: seen 0", "    run:", "        int: y 1", "        if: 1", "            int: y 2", "        data" + BS + "seen := y + 41"], "exit 0",
    "int: seen 42", SHADOW, "a declaration of a nested level shadows the outer one; after the block y is the outer")
raw("R6_loop_once", "int: w 1 in the body of a while", "accept",
    ["Case:", "    int: seen 0", "    int: n 0", "    run:", "        while: n < 2", "            int: w 1", "            n := n + 1", "        data" + BS + "seen := 42"],
    "exit 0", "int: seen 42", SHADOW, "one source declaration executed twice is no duplicate")
raw("R7_two_structures", "Same: twice at the root", "accept",
    ["Same:", "    int: v 1", "Same:", "    int: v 2"] + OK, "exit 0", "int: seen 42", SHADOW,
    "same-named definitions of Structures are no variables: no refusal at the build")

raw("R8_author_005_owner", "Owner: with int: x 1, int: x 2 (tests/lmx_link_revision/src/005_duplicate_variable_rejected.lm3)", "accept",
    ["Owner:", "    int: x 1", "    int: x 2"] + OK, "exit 0", "int: seen 42", SHADOW,
    "the call uses Case's DATA; both occurrences remain in Owner")
raw("R9_indexed_occurrence", "Owner" + BS + "[i]x with a size_t index", "read",
    ["Owner:", "    int: x 1", "    7", "    int: x 2", "    7", "Case:", "    int: seen 0", "    run:",
     "        size_t: i 1", "        data" + BS + "seen := Owner" + BS + "[i]x"],
    "exit 0", "int: seen 2", SHADOW, "the index selects the second field named x among the stored occurrences")

# ---- Plan 29.12 step 4: the pointer assignment chooses its branch by the TYPE of the RHS obtained once (design/revision-20261202/STEP4-POINTER-ASSIGN.md) ----
# Written before the build, by the rule: (a) a pointer RHS is admitted by TYPE and rebinds; (b) a numeric RHS is an address candidate (0 admitted, bare `@` takes any address, a typed pointer reads the
# TypeRef before the value, an unknown address, a negative, an inexact or a double number are refused 4; the number never goes into the pointee); (c) an Array RHS is copied into the Array the
# pointer targets, no rebinding, no target = 4; the operator `@x` gives the address of any value with its TYPE `@T`.
STEP4 = ("LMX_semantics #pointer-assignment; ARRAY_STORAGE.en.md:532-545; LMX_grammar.en.md:846 (`@x` obtains a numeric address); ARRAY_EXPRESSIONS.en.md:11; "
         "design/revision-20261202/STEP4-POINTER-ASSIGN.md; plan 29.12 step 4")
END4 = "data" + BS + "seen := 42"
REFUSED4 = "data" + BS + "seen := 1"

# the operator `@x` over every kind of value
case("S4_addr_array", "@[]int: p @a", "accept", [], ["[3]int: a [1 2 3]", "@[]int: p @a", END4], "exit 0", "int: seen 42", STEP4,
     "the operator gives the address of an Array with its TYPE @[3]int; the requirement @[]int admits it (a more general Array requirement admits a more specific Array)")
case("S4_addr_fixed", "@[3]int: p @s", "accept", [], ["[3]int: s [1 2 3]", "@[3]int: p @s", END4], "exit 0", "int: seen 42", STEP4,
     "the requirement of exactly the shape of the target")
case("S4_addr_element", "@int: p @values[1]", "accept", [], ["[3]int: values [1 2 3]", "@int: p @values[1]", "data" + BS + "seen := " + BS + "p + 40"], "exit 0",
     "int: seen 42", STEP4, "the address of an element of an Array (the description of the element); the read through the pointer is the element 2")
case("S4_addr_pointer", "@@int: q @p", "accept", [], ["int: i 5", "@int: p @i", "@@int: q @p", END4], "exit 0", "int: seen 42", STEP4,
     "the operator over a pointer: its TYPE is @ over the pointer's TYPE")
case("S4_addr_double_array", "@[]double: p @a", "accept", [], ["[3]double: a [1.5 2.5 3.5]", "@[]double: p @a", END4], "exit 0", "int: seen 42", STEP4,
     "one mechanism for every element type: the operator is no int-only function")
case("S4_addr_model_array", "@[]Model: p @a", "accept", MODEL, ["[3]Model: a", "@[]Model: p @a", END4], "exit 0", "int: seen 42", STEP4,
     "an Array of a model is addressed as any Array")

# (a) a pointer RHS: admitted by the TYPE of the pointer, then rebinding
case("S4_ptr_rebind", "q := p", "assign", [], ["int: i 5", "@int: p @i", "@int: q", "q := p", "data" + BS + "seen := " + BS + "q + 37"], "exit 0", "int: seen 42", STEP4,
     "@int takes @int: the first write into an absent pointer is part of the operation; the RHS is not dereferenced")
case("S4_bare_into_typed_refused", "@int: p <- @: u", "refusal", [], ["int: i 5", "@: u @i", "@int: p", "p := u", REFUSED4], "refusal", "", STEP4,
     "a bare @ does not fit @int: a more general TYPE does not fit a more specific requirement")
case("S4_typed_into_bare", "@: u <- @int: p", "assign", [], ["int: i 5", "@int: p @i", "@: u", "u := p", END4], "exit 0", "int: seen 42", STEP4,
     "a bare @ takes a pointer of any TYPE")

# (b) a numeric RHS: an address candidate
case("S4_num_refused", "p := 7", "refusal", [], ["int: j 5", "@int: p @j", "p := 7", REFUSED4], "refusal", "", STEP4,
     "7 is an address the arena does not know: refused 4; the number is never written into the pointee")
case("S4_num_variable_refused", "p := i", "refusal", [], ["int: i 5", "int: j 5", "@int: p @j", "p := i", REFUSED4], "refusal", "", STEP4,
     "an int variable is a numeric row: its number 5 is the address candidate, unknown: refused 4")
case("S4_num_negative_refused", "p := -1", "refusal", [], ["int: j 5", "@int: p @j", "p := -1", REFUSED4], "refusal", "", STEP4,
     "a negative number is no address: refused 4 (Р137: an inexact conversion is refused)")
case("S4_num_double_refused", "p := 1.5", "refusal", [], ["int: j 5", "@int: p @j", "p := 1.5", REFUSED4], "refusal", "", STEP4,
     "1.5 is not exactly an address: refused 4")
case("S4_num_bare_accepts", "@: p; p := 7", "assign", [], ["@: p", "p := 7", END4], "exit 0", "int: seen 42", STEP4,
     "a bare @ accepts every numeric address and is not dereferenced")
case("S4_zero_typed", "@int: p; p := 0", "assign", [], ["int: j 5", "@int: p @j", "p := 0", END4], "exit 0", "int: seen 42", STEP4, "0 is the null address of @int")
case("S4_zero_array_ptr", "@[]int: p; p := 0", "assign", [], ["[3]int: a [1 2 3]", "@[]int: p @a", "p := 0", END4], "exit 0", "int: seen 42", STEP4,
     "0 resets a pointer to an Array: the same address contract, no assignment rule of its own")
case("S4_zero_bare", "@: p; p := 0", "assign", [], ["int: j 5", "@: p @j", "p := 0", END4], "exit 0", "int: seen 42", STEP4, "0 is the null address of a bare @")

# (c) an Array RHS: copied into the Array the pointer targets
case("S4_array_rhs_copy", "p := b", "copy", [], ["[3]int: s [1 2 3]", "[3]int: b [7 8 9]", "@[]int: p @s", "p := b", "data" + BS + "seen := s[0] + 35"], "exit 0",
     "int: seen 42", STEP4, "the elements of b go into s, the Array p targets")
case("S4_array_rhs_stays", "p := b; p := c", "copy", [],
     ["[3]int: s [1 2 3]", "[3]int: b [7 8 9]", "[3]int: c [5 5 5]", "@[]int: p @s", "p := b", "p := c", "data" + BS + "seen := s[0] + 37"], "exit 0", "int: seen 42", STEP4,
     "p is not rebound by the first copy: the second copy reaches s again (5), not b")
case("S4_array_rhs_no_target", "@[]int: p; p := b", "refusal", [], ["[3]int: b [7 8 9]", "@[]int: p", "p := b", REFUSED4], "refusal", "", STEP4,
     "a pointer without a value supplies no write-through place: refused 4, no rebinding")
case("S4_array_rhs_null", "@[]int: p 0; p := b", "refusal", [], ["[3]int: b [7 8 9]", "@[]int: p 0", "p := b", REFUSED4], "refusal", "", STEP4,
     "a null target supplies no write-through place: refused 4")
case("S4_array_rhs_not_array_target", "@: q @i; q := b", "refusal", [], ["int: i 5", "[3]int: b [7 8 9]", "@: q @i", "q := b", REFUSED4], "refusal", "", STEP4,
     "the pointer targets an int, not an Array: refused 4")
case("S4_array_rhs_shape_refused", "q := t", "refusal", ["[3]int: s [1 2 3]"], ["[2]int: t [7 8]", "@[3]int: q @s", "q := t", REFUSED4], "refusal",
     "([3]int: s [1 2 3])", STEP4, "two elements are not [3]int: refused 4 by the shape; s keeps its elements (no partial write)")

# the path route: the first write into an absent pointer is part of the one operation
# The target is written as a path of the graph, `@(data\i)`: `@i` in the code names the working copy of the activation's DATA, and an address of that copy stored into a field of the graph lies in no
# slot of the printed graph (a4a: seen 42, the answer right, but "the print: the pointer's target lies in no slot of the printed graph").
case("S4_path_first_write", "data\\p := @(data\\i)", "assign", ["int: i 5", "@int: p"], ["data" + BS + "p := @(data" + BS + "i)", END4], "exit 0", "int: seen 42", STEP4,
     "a pointer leaf in a path is a pointer place: the first address is written in place (the frame route had this arm, the path route did not)")
case("S4_path_array_address", "data\\p := @a", "assign", ["[3]int: a [1 2 3]", "@[]int: p"], ["data" + BS + "p := @a", END4], "exit 0", "int: seen 42", STEP4,
     "the path route and the operator over an Array")
# `@[]int: p @s` declared with its value in DATA is a declaration record until it is opened: the path write of the one operation opens it by the same materialization the frame route uses (Opus, 2 December).
case("S4_path_array_rhs", "data" + BS + "p := b", "copy", ["[3]int: s [1 2 3]", "@[]int: p @s"],
     ["[3]int: b [7 8 9]", "data" + BS + "p := b", "data" + BS + "seen := s[0] + 35"],
     "exit 0", "int: seen 42", STEP4, "an Array RHS through a path into a pointer that targets an Array copies into the target; the declaration record of the pointer is opened first")
case("S4_path_array_rhs_by_path", "data" + BS + "p := b", "copy", ["[3]int: s [1 2 3]", "@[]int: p"],
     ["data" + BS + "p := @(data" + BS + "s)", "[3]int: b [7 8 9]", "data" + BS + "p := b", "data" + BS + "seen := s[0] + 35"],
     "exit 0", "int: seen 42", STEP4, "the same with a pointer declared without a value and written by the path first")
# The original form of the first write: `@i` in the code is the working copy of the activation's DATA; taking its address does not extend its life (LMX_semantics.ru.md, "Взятие адреса не продлевает время жизни"),
# so the assignment is allowed, and the interpreter and L3 report a tracked print error for a target outside every slot (LMX_blog/q/pointer-to-ended-frame-place-print-ruled-20261202.md; native does not check).
case("S4_path_first_write_frame_target", "data" + BS + "p := @i", "assign", ["int: i 5", "@int: p"], ["data" + BS + "p := @i", END4], "exit 1", "int: seen 42", STEP4,
     "the answer is right (seen 42); the graph does not print: the pointer's target lies in no slot of the printed graph -- the outcome by the ruling, not a defect")


# Opus's ruling after the a4a candidate (2 December): the first write into an absent pointer is IN PLACE on every route, the graph's records included -- addresses are stable (ARRAY_STORAGE.en.md:537):
# a pointer taken to the absent one before the write must see the value after it. The read forms of a double dereference are tried at the build: the form `\(\pp)` is the guess of these two rows.
case("S4_first_write_in_place", "@int: p; @@int: pp @p; p := @i", "assign", [],
     ["int: i 5", "@int: p", "@@int: pp @p", "p := @i", "data" + BS + "seen := " + BS + "(" + BS + "pp) + 37"], "exit 0", "int: seen 42", STEP4,
     "the address of the absent pointer p was taken before its first write: the write is in place, so the read through pp sees the value (no replacement of the record)")
case("S4_path_first_write_in_place", "@int: p; @@int: pp @p; data" + BS + "p := @i", "assign", ["int: i 5", "@int: p", "@@int: pp @p"],
     ["data" + BS + "p := @(data" + BS + "i)", "data" + BS + "seen := " + BS + "(" + BS + "(data" + BS + "pp)) + 37"], "exit 0", "int: seen 42", STEP4,
     "the same for a field of the graph: the record of an absent DATA pointer has the room of its value from the declaration, the first write through a path is in place")

# Opus's rule (fa245c607, 2 December): a number becomes an address through the PAIR of the conversion table from its row into size_t, exactly; no pair, a negative, an inexact or an out-of-range value is refused 4.
# The table is the author's data and the step adds no pair. On a4a the rows with a pair into size_t are int, size_t, u8, u16, u32, u64; char, schar, short, long, llong, uchar, ushort, unsigned, ulong,
# ullong, i8, i16, i32, i64, float and double have none (probes `size_t: n 0; n := v`, answer 11).
case("S4_num_u8_bare_accepts", "@: p; u8: v 5; p := v", "assign", [], ["@: p", "u8: v 5", "p := v", END4], "exit 0", "int: seen 42", STEP4,
     "a u8 has a pair into size_t: 5 converts exactly to the address 5, and a bare @ accepts any address")
case("S4_num_u16_typed_refused", "@int: p @j; u16: n 7; p := n", "refusal", [], ["int: j 5", "@int: p @j", "u16: n 7", "p := n", REFUSED4], "refusal", "", STEP4,
     "a u16 has a pair into size_t: 7 converts exactly, and the address 7 is unknown to the arena: refused 4 by the address check")
case("S4_num_u8_zero", "@int: p @j; u8: z 0; p := z", "assign", [], ["int: j 5", "@int: p @j", "u8: z 0", "p := z", END4], "exit 0", "int: seen 42", STEP4,
     "0 of a row with a pair is the null address of a typed pointer")
case("S4_num_i8_no_pair_refused", "@: p; i8: v 5; p := v", "refusal", [], ["@: p", "i8: v 5", "p := v", REFUSED4], "refusal", "", STEP4,
     "an i8 has no pair into size_t in the table: refused 4 by the rule, even for a bare @ and a small value (the table is the author's data, the step adds no pair)")
case("S4_num_i8_negative_refused", "@: p; i8: v -1; p := v", "refusal", [], ["@: p", "i8: v -1", "p := v", REFUSED4], "refusal", "", STEP4,
     "a negative number is no address: refused 4 even for a bare @ (an i8 has no pair into size_t either)")
case("S4_num_double_no_pair_refused", "@: p; double: d 16.0; p := d", "refusal", [], ["@: p", "double: d 16.0", "p := d", REFUSED4], "refusal", "", STEP4,
     "a double has no pair into size_t in the table: 16.0 is refused 4 by the rule, though it is exactly an integer")
case("S4_num_double_fraction_refused", "@: p; double: e 1.5; p := e", "refusal", [], ["@: p", "double: e 1.5", "p := e", REFUSED4], "refusal", "", STEP4,
     "1.5 is no exact address (and a double has no pair): refused 4, even for a bare @")

# ---- Plan 29.12 step 4c: the read through a pointer is the read of the target of ANY TYPE (Opus, 2 December): `\p` is the target value with the TYPE of the target; a null or a valueless pointer has no
# referent and is refused. `lmx_check_data_read` was the gate of the INT reader only (a pointer to an int whose referent is an int): the general rule is the read of the target, and what a consumer needs of
# the value -- an int, a u8 -- is asked of it by the table, as for any other value. Written before the code.
C4 = "LMX_semantics #pointer-assignment (the read through a pointer); LMX_grammar.en.md:846; design/revision-20261202/STEP4-POINTER-ASSIGN.md; plan 29.12 step 4c (Opus, 2 December)"
case("S4C_read_int_stays", "k := " + BS + "p", "read", [], ["int: i 5", "@int: p @i", "int: k 0", "k := " + BS + "p", "data" + BS + "seen := k + 37"], "exit 0", "int: seen 42", C4,
     "the read of an int target is as it was: 5")
case("S4C_read_u8_target", "u8: k; k := " + BS + "pc", "read", [], ["u8: c 5", "@u8: pc @c", "u8: k 0", "k := " + BS + "pc", END4], "exit 0", "int: seen 42", C4,
     "the read through a pointer to a u8 is the u8 of the target (TYPE u8): it fits a u8 place")
case("S4C_read_u8_into_int_refused", "int: k; k := " + BS + "pc", "refusal", [], ["u8: c 5", "@u8: pc @c", "int: k 0", "k := " + BS + "pc", REFUSED4], "refusal", "", C4,
     "the TYPE of the read is u8: an int place takes it by the table, which has no pair u8 -> int: refused (answer 11), no longer by the gate (answer 2)")
case("S4C_read_double_target", "e := " + BS + "pd", "read", [], ["double: d 2.5", "@double: pd @d", "double: e 0.0", "e := " + BS + "pd", END4], "exit 0", "int: seen 42", C4,
     "the read through a pointer to a double is the double of the target")
case("S4C_read_pointer_target", "@int: q; q := " + BS + "pp", "read", [], ["int: i 5", "@int: p @i", "@@int: pp @p", "@int: q", "q := " + BS + "pp", "data" + BS + "seen := " + BS + "q + 37"],
     "exit 0", "int: seen 42", C4, "`" + BS + "pp` of an `@@int` is an `@int`: the TYPE of the target")
case("S4C_read_double_deref", "" + BS + "(" + BS + "pp)", "read", [], ["int: i 5", "@int: p @i", "@@int: pp @p", "data" + BS + "seen := " + BS + "(" + BS + "pp) + 37"], "exit 0", "int: seen 42", C4,
     "`" + BS + "(" + BS + "pp)` is an int: the read of the read")
case("S4C_read_null_refused", "k := " + BS + "p, p null", "refusal", [], ["int: i 5", "@int: p 0", "int: k 0", "k := " + BS + "p", REFUSED4], "refusal", "", C4,
     "a null pointer has no referent: refused (an absent or null target supplies no place)")
case("S4C_read_valueless_refused", "k := " + BS + "p, p without a value", "refusal", [], ["@int: p", "int: k 0", "k := " + BS + "p", REFUSED4], "refusal", "", C4,
     "a pointer without a value has no referent: refused")

# The same read in an INT context (the number route, and its twin in the emitted code): the read is the target read, the int place receives it by the table (Opus, 2 December: routes built from one graph must not differ).
case("S4C_read_char_in_int_expression", "data" + BS + "seen := " + BS + "pc + 37", "read", [], ["char: c 5", "@char: pc @c", "data" + BS + "seen := " + BS + "pc + 37"], "exit 0", "int: seen 42", C4,
     "the number route reads the target of a pointer to a char and receives it as an int by the pair char -> int: 5 + 37")
case("S4C_read_u8_in_int_expression_refused", "data" + BS + "seen := " + BS + "pc + 37", "refusal", [], ["u8: c 5", "@u8: pc @c", "data" + BS + "seen := " + BS + "pc + 37", REFUSED4], "refusal", "", C4,
     "the table has no pair u8 -> int: the number route refuses like the value route (answer 11), where the gate refused with 2")

# a4b: the two routes of the read through a pointer to a short (a row with a pair into int): the number route and the value route; and the declaration of a pointer to a char, which answers 3 on a4a and a4b
# for every form (`@char: pc`, with no value either), where `@uchar`, `@schar`, `@short`, `@long`, `@u8` and `@double` declare.
case("S4C_read_short_in_int_expression", "data" + BS + "seen := " + BS + "pc + 37", "read", [], ["short: c 5", "@short: pc @c", "data" + BS + "seen := " + BS + "pc + 37"], "exit 0", "int: seen 42", C4,
     "the number route reads the target of a pointer to a short and receives it as an int by the pair short -> int: 5 + 37")
case("S4C_read_short_into_int_local", "int: k; k := " + BS + "pc", "read", [], ["short: c 5", "@short: pc @c", "int: k 0", "k := " + BS + "pc", "data" + BS + "seen := k + 37"], "exit 0", "int: seen 42", C4,
     "the value route: the same read received by an int place by the table")
case("S4C_char_pointer_declared", "@char: pc", "accept", [], ["@char: pc"], "exit 0", "int: seen 0", C4,
     "a pointer to a char is declared like a pointer to any other row of the table (a4a and a4b answer 3 for `@char: pc` with no value at all)")

# ---- Plan 29.12 step 4d (Opus, 2 December): a declaration record of the graph is opened by the one materialization whenever any route reaches it -- a write (4b), a path read, a name found by the lexical
# search. On a4b a path read of an unopened DATA pointer answers 5 (`lmx_graph_step`: a declaration place that is no deferred kind), with no write at all.
case("S4D_path_read_declared_pointer", "data" + BS + "seen := " + BS + "(data" + BS + "p) + 37", "read", ["int: i 5", "@int: p @i"], ["data" + BS + "seen := " + BS + "(data" + BS + "p) + 37"], "exit 0", "int: seen 42", STEP4,
     "a DATA pointer declared with its value is opened by the first path read (a4b: answer 5): the read through it is the int of the target")
case("S4D_path_read_pointer_to_pointer", "data" + BS + "seen := " + BS + "(" + BS + "(data" + BS + "pp)) + 37", "read", ["int: i 5", "@int: p @i", "@@int: pp @(data" + BS + "p)"], ["data" + BS + "seen := " + BS + "(" + BS + "(data" + BS + "pp)) + 37"], "exit 0", "int: seen 42", STEP4,
     "the record of pp is opened by the path read, and its value `@(data" + BS + "p)` opens p (written order: a record reaches only earlier records)")
case("S4_path_first_write_in_place_by_path", "@(data\\p) taken before the first path write", "assign", ["int: i 5", "@int: p"],
     ["@@int: early @(data" + BS + "p)", "data" + BS + "p := @(data" + BS + "i)", "data" + BS + "seen := " + BS + "(" + BS + "early) + 37"], "exit 0", "int: seen 42", STEP4,
     "the address of the graph's p is taken by its path before its first write: the write is in place (the path step opens the record with the room of its value), so the read through the early pointer sees the value")

# ---- Plan 29.12 step 4d, the holder's scope (Opus, 2 December): every name in a graph record's written value resolves in the scope of the Structure that HOLDS the record, never through the running activation's
# rows (the working copies of its CODE). Written before the switch in lmx_graph_select_binding; on a4b both answer by the rows (run 5; seen 46).
case("S4D_holder_nested_group", "@@int: pp @(p), p opened by the path read of pp", "assign", ["int: i 5", "@int: p", "@@int: pp @(p)"],
     ["data" + BS + "p := @(data" + BS + "i)", "data" + BS + "seen := " + BS + "(" + BS + "(data" + BS + "pp)) + 37"], "exit 0", "int: seen 42", STEP4,
     "the name p inside the group `(p)` of a graph record's value is the holder's p (the graph's), not the working copy of the activation: the path write and the read through data" + BS + "pp meet in one place")
case("S4D_holder_nested_path", "@@int: pp @(Case" + BS + "p), p opened by the path", "assign", ["int: i 5", "@int: p", "@@int: pp @(Case" + BS + "p)"],
     ["Case" + BS + "p := @(Case" + BS + "i)", "Case" + BS + "seen := " + BS + "(" + BS + "(Case" + BS + "pp)) + 37"], "exit 0", "int: seen 42", STEP4,
     "a `" + BS + "` path in the group of a graph record's reference value is absolute (the Structure's own name): its p is the graph's, the write and the read through pp meet in one place")
# #path-reads-no-execution (LMX_semantics.en.md:2033; the author, 17 Nov): a path read does not execute the selected declaration record; `int: j (i + 1)` read by `Case\j` is the record, no number. a4b answers 46 (the
# path EXECUTED the computed declaration through lmx_graph_declared_value, with the working copy i = 9): the defect to pin. Expected a refusal.
case("S4D_path_read_computed_refused", "Case" + BS + "j of int: j (i + 1)", "refusal", ["int: i 5", "int: j (i + 1)"],
     ["i := 9", "Case" + BS + "seen := Case" + BS + "j + 36", REFUSED4], "refusal", "", STEP4,
     "a path reads the selected declaration record and executes nothing: Case" + BS + "j is the full Structure of the declaration, not a number, so the sum is refused (a4b answers seen 46: the path executed it)")

# ---- Plan 29.12 step 4e (Opus, 2 December): the ONE opening of a declaration record on every route, a frame row included (a bare-name read in the code of a call opens it), and the path head of a graph record's
# written value (a bare name at the head of a `\` path is a reference atom, resolved backwards and upwards from the holder).
case("S4E_frame_row_declared_pointer", "@int: q @x in the DATA of a call, read by name", "read", ["int: x 5", "@int: q @x", "int: k 0"], ["k := " + BS + "q", "Case" + BS + "seen := k + 37"], "exit 0", "int: seen 42", STEP4,
     "the row q of the frame holds the declaration record until a read opens it: `" + BS + "q` is the int of x (a4b answers 2: the row stays a record)")
case("S4E_path_head_holder_record", "@int: q @(Box" + BS + "x), the head Box a record of the holder", "read", ["Box:", "    int: x 5", "@int: q @(Box" + BS + "x)"],
     ["Case" + BS + "seen := " + BS + "(Case" + BS + "q) + 37"], "exit 0", "int: seen 42", STEP4,
     "the head of the path in the written value of q is a bare name, resolved backwards from the holder: Box stands before q; the step x after the `" + BS + "` is free of order")

# ---- Plan 29.12 step 5 (Opus, 2 December): a written Structure of merge takes a declaration record as a field by the ONE rule -- the place is made from the record's own head TYPE, whatever it is.
case("S5_merge_literal_pointer_int", "merge((int: a 1); (@int: p @x)): the field `@int: p @x` of the written Structure", "read", [],
     ["int: x 5", "@: R merge((int: a 1); (@int: p @x))", "int: k 0", "k := " + BS + "(R" + BS + "p)", "Case" + BS + "seen := k + 37"], "exit 0", "int: seen 42", STEP4,
     "the group `(@int: p @x)` is a field of the written Structure: its place is a pointer leaf to int made with the written value, read through R: 5")
case("S5_merge_literal_pointer_char", "merge((int: a 1); (@char: p @c)): the field `@char: p @c` of the written Structure", "read", [],
     ["char: c 5", "@: R merge((int: a 1); (@char: p @c))", "int: k 0", "k := " + BS + "(R" + BS + "p)", "Case" + BS + "seen := k + 37"], "exit 0", "int: seen 42", STEP4,
     "the same rule for another head type: the place is a pointer leaf to char (no type branch); the read of its target into the int place goes by the table's pair char -> int: 5")

names = [r[0] for r in ROWS]
assert len(names) == len(set(names)), "two controls share a name"
head = "program\tform\tcheck\texpected\texpected printed line after the run\trule"
(HERE / "EXPECTED.tsv").write_text("\n".join([head] + ["\t".join(r) for r in ROWS]) + "\n", encoding="utf-8",
                                   newline="\n")
print("controls", len(ROWS))
