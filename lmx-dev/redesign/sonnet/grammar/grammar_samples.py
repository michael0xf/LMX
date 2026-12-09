r"""The expected results of tests/grammar.lm2 (stage 3, phase G): the roles of a method's DATA and CODE.

usage: python -I -B grammar_samples.py OUT_FILE

A case is a group whose method run is read with the group as its DATA. A refused case holds the line `refused RULE path`: the
rule, and the numbers of the fields from the group down to the slot where the refused form starts (a one-line body stays
flat, so the form of `run: x: a.b` is field 0 of the field 1 of the group, and its argument field 0 of it: 1 0 0). The markup is written by hand from the rules of
design/stage-3-translator/G-SUBPARSER.md, never taken from a run; the text after a leaf is the item as toLmx prints it, its
lines joined by spaces, and after a call, a declaration, a member or a branch the head of its Frame. OUT_FILE is
tests/grammar-reference.txt: for each case a line `== name source-bytes markup-bytes`, then the source and the markup.
"""
import pathlib
import sys

CASES = {
    # a Structure named by a TYPE word starts with a field, a declaration with the name it declares
    "type_named": (r"""probe:
    ulong:
        return: ulong
        now:
            return: 1
    size_t:
        size_t: zero 0U
        return: size_t
        half:
            return: zero
    int: plain x + 1
    run:
        return: 0
""", r"""data
  member ulong:
  member size_t:
  declaration int:
    declared plain
    value
      name x
      operator +
      literal 1
  member run:
code
  return
    literal 0
"""),
    # a line that writes a TYPE as a path under a pointer series declares the name its last Frame opens with
    "type_path": (r"""probe:
    @Calls\Host: entry
    @Manager\Pair: add @RunningManager\item_schedule\add
    return: int
    run:
        @Calls\Body: action @arena_lexical_result\run
        return: action
""", r"""data
  declaration
    declared entry
  declaration
    declared add
    value
      path
        name @RunningManager
        name item_schedule
        name add
  result return: int
  member run:
code
  declaration
    declared action
    value
      path
        name @arena_lexical_result
        name run
  return
    name action
"""),
    # declarations of DATA and of CODE: records, TYPE heads with a value and modifiers holding declarations; a result; a member
    "declarations": (r"""probe:
    int: x
    @char: name
    [4]int: table
    const: int: limit 10
    return: int
    run:
        int: y 5
        size_t: i y + 1
        @Model: m
        uninit: int: u
        return: y
""", r"""data
  declaration int: x
  declaration @char: name
  declaration [4]int: table
  declaration const:
    declaration int: limit 10
  result return: int
  member run:
code
  declaration int: y 5
  declaration size_t:
    declared i
    value
      name y
      operator +
      literal 1
  declaration @Model:
    declared m
  declaration uninit:
    declaration int: u
  return
    name y
"""),
    # control: a keyword has its role with the stream of its body, a block is a group in it; a bare return and end
    "control": (r"""probe:
    size_t: n
    return: int
    run:
        size_t: i 0U
        while: i < n
            if: i = 3U
                break
            else:
                i := i + 1U
        until: i = n
        return
        end: run
""", r"""data
  declaration size_t: n
  result return: int
  member run:
code
  declaration size_t: i 0U
  while
    name i
    operator <
    name n
    group
      if
        name i
        operator =
        literal 3U
        group
          break
      else
        name i
        operator :=
        name i
        operator +
        literal 1U
  until
    name i
    operator =
    name n
  return
  end
    name run
"""),
    # calls by name and by path, and expressions, each a statement of its own; the occurrences of a call are those of its body
    "calls": (r"""probe:
    return: int
    run:
        f(1)
        a\b\c(x)
        x := h()
        (p\q)
        return: f(x) + 1
""", r"""data
  result return: int
  member run:
code
  call f:
    literal 1
  call
    path
      name a
      name b
      call c:
        name x
  expression
    name x
    operator :=
    call h:
  expression
    path
      name p
      name q
  return
    call f:
      name x
    operator +
    literal 1
"""),
    # alias, os branches, whose bodies are DATA there, and a group member
    "data": (r"""probe:
    Pair :: (int int)
    os:
        win:
            int: h 1
        default:
            int: h 2
    inner:
        return: int
        get:
            return: 1
    return: int
    run:
        return: 0
""", r"""data
  alias (Pair :: (int int))
  os
    branch win:
      block
        declaration int: h 1
    branch default:
      block
        declaration int: h 2
  member inner:
  result return: int
  member run:
code
  return
    literal 0
"""),
    # a branch of os that is no Structure has no block: it is a branch node of its own, which binding refuses (B8)
    "os_bare": (r"""probe:
    return: int
    run:
        os:
            linux:
                int: z 1
            default
""", r"""data
  result return: int
  member run:
code
  os
    branch linux:
      block
        declaration int: z 1
    branch default
"""),
    # a body of one line that holds a sign is one expression; comments, a disabled Frame and marks are no items
    "one_line": (r"""probe:
    # DATA
    return: int
    run:
        # CODE
        #skip: 1
        x := 1 {mark}
""", r"""data
  result return: int
  member run:
code
  expression
    name x
    operator :=
    literal 1
"""),
    # the body of if and while is one stream: no cut where a condition ends and a block begins, whatever the operators are
    "conditions": (r"""probe:
    return: int
    run:
        if: ! flag && p\next != 0 f()
        while: - x < 0
            x := x + 1
        if: a[i] ? 1 : 0
            g()
        if: (x) [0] = 1
            return: 1
""", r"""data
  result return: int
  member run:
code
  if
    operator !
    name flag
    operator &&
    path
      name p
      name next
    operator !=
    literal 0
    call f:
  while
    operator -
    name x
    operator <
    literal 0
    group
      name x
      operator :=
      name x
      operator +
      literal 1
  if
    index a[]
      name i
    operator ?
    literal 1
    operator :
    literal 0
    group
      call g:
  if
    group
      name x
    square []
      literal 0
    operator =
    literal 1
    group
      return
        literal 1
"""),
    # a path: a root and the steps after each \; a square and the name after it are one composite step, written glued or
    # apart; a leading \ is a sign of its own
    "paths": (r"""probe:
    return: int
    run:
        a\b\c
        p\[1]q\r
        p \ [1] q
        (@s)\t
        v[i]\w
        \x := \y
        @s\t := 5
""", r"""data
  result return: int
  member run:
code
  expression
    path
      name a
      name b
      name c
  expression
    path
      name p
      composite
        square []
          literal 1
        name q
      name r
  expression
    path
      name p
      composite
        square []
          literal 1
        name q
  expression
    path
      group
        name @s
      name t
  expression
    path
      index v[]
        name i
      name w
  expression
    operator \
    name x
    operator :=
    operator \
    name y
  expression
    path
      name @s
      name t
    operator :=
    literal 5
"""),
    # a square has the occurrences of its body as parts, whatever it is: an index, a slice, an operation or an Array; a Frame
    # in it is a frame, for what its head names decides, and a group ends the square's reading
    "squares": (r"""probe:
    return: int
    run:
        x := a[i]
        x := a[lo():hi():step()]
        x := a[lo:hi:step]
        x := a[::2]
        x := a[flag ? 1 : 2:6]
        x := a[b[i]][j]
        x := a[f: (g(1))]
        x := a[length(b) - 1]
        c := A [*] B
        c := A [*: 1:0] B
        c := A [*(1:0)] B
        c := A [+: 1:0; reduce := min] B
        c := [+: 1:] A
        x := [1 2; 3 4]
        x := a[(f(x))]
        x := a[p\q]
""", r"""data
  result return: int
  member run:
code
  expression
    name x
    operator :=
    index a[]
      name i
  expression
    name x
    operator :=
    index a[]
      frame lo:
      operator :
      frame hi:
      operator :
      frame step:
  expression
    name x
    operator :=
    index a[]
      frame lo:
        frame hi:
          name step
  expression
    name x
    operator :=
    index a[]
      operator ::
      literal 2
  expression
    name x
    operator :=
    index a[]
      name flag
      operator ?
      literal 1
      operator :
      literal 2
      operator :
      literal 6
  expression
    name x
    operator :=
    index a[]
      index b[]
        name i
    square []
      name j
  expression
    name x
    operator :=
    index a[]
      frame f:
        group
          call g:
            literal 1
  expression
    name x
    operator :=
    index a[]
      frame length:
        name b
      operator -
      literal 1
  expression
    name c
    operator :=
    name A
    square []
      operator *
    name B
  expression
    name c
    operator :=
    name A
    square []
      frame *:
        literal 1
        operator :
        literal 0
    name B
  expression
    name c
    operator :=
    name A
    square []
      operator *
      group
        literal 1
        operator :
        literal 0
    name B
  expression
    name c
    operator :=
    name A
    square []
      frame +:
        literal 1
        operator :
        literal 0
      name reduce
      operator :=
      name min
    name B
  expression
    name c
    operator :=
    square []
      frame +:
        literal 1
        operator :
    name A
  expression
    name x
    operator :=
    square []
      group
        literal 1
        literal 2
      group
        literal 3
        literal 4
  expression
    name x
    operator :=
    index a[]
      group
        call f:
          name x
  expression
    name x
    operator :=
    index a[]
      path
        name p
        name q
"""),
    # a depth modifier has the occurrences of its expression as parts, and attaches to nothing: what follows it is for P4
    "depths": (r"""probe:
    return: int
    run:
        c := a .(d + 1)+ b
        c := a .(2)[*] b
        c := 1 + .(2) myFunc(a b)
        c := f(a .(1) + b)
        c := .((a)) + b
""", r"""data
  result return: int
  member run:
code
  expression
    name c
    operator :=
    name a
    depth
      name d
      operator +
      literal 1
    operator +
    name b
  expression
    name c
    operator :=
    name a
    depth
      literal 2
    square []
      operator *
    name b
  expression
    name c
    operator :=
    literal 1
    operator +
    depth
      literal 2
    call myFunc:
      name a
      name b
  expression
    name c
    operator :=
    call f:
      name a
      depth
        literal 1
      operator +
      name b
  expression
    name c
    operator :=
    depth
      group
        name a
    operator +
    name b
"""),
    # what the dot refusals leave: a door with its tail, an exact name, a step of a path, and the operator .:
    "doors": (r"""probe:
    return: int
    run:
        x := c.sqrt(9)
        y := py.math.sqrt(9) + `a.b`
        z := data\file.txt
        c := a .: b
""", r"""data
  result return: int
  member run:
code
  expression
    name x
    operator :=
    call c.sqrt:
      literal 9
  expression
    name y
    operator :=
    call py.math.sqrt:
      literal 9
    operator +
    name `a.b`
  expression
    name z
    operator :=
    path
      name data
      name file.txt
  expression
    name c
    operator :=
    name a
    operator .:
    name b
"""),
    # what S9 leaves: a name that is only used, as a path step or a call, takes any name; a declared name of the portable form
    "names": (r"""probe:
    return: int
    run:
        x := data\всякаяХрень
        y := всякаяХрень(1)
        int: _a1 2
""", r"""data
  result return: int
  member run:
code
  expression
    name x
    operator :=
    path
      name data
      name всякаяХрень
  expression
    name y
    operator :=
    call всякаяХрень:
      literal 1
  declaration int: _a1 2
"""),
    # actuals are the occurrences of the body of a call, adjacent values are not joined, a group holds its own
    "actuals": (r"""probe:
    return: int
    run:
        f(a := 5 u)
        g(h(1) 2, (b c))
""", r"""data
  result return: int
  member run:
code
  call f:
    name a
    operator :=
    literal 5
    name u
  call g:
    call h:
      literal 1
    literal 2
    group
      name b
      name c
"""),
}


# a method whose CODE is the given lines
def method(*lines: str) -> str:
    return "probe:\n    return: int\n    run:\n" + "".join(f"        {line}\n" for line in lines)


# what is refused without a name resolved: (case, the source, the rule, the path of fields). The empty door as a head, `c.: x 1`,
# is not here: the parser reads `.:` as one token, so it is `c`, `.:` and `x 1`; and `x: c.(1)` is the word `c` and a depth
# modifier, a refusal of D050, where the former P0 said D036
REFUSALS = [
    ("refuse_dotted_word", method("x: a.b"), "D049", (1, 0, 0)),
    ("refuse_dotted_path", method("x: a.b.c"), "D049", (1, 0, 0)),
    ("refuse_dotted_root", method(r"x: a.Lib\T"), "D049", (1, 0, 0)),
    ("refuse_dotted_head", method("x: pyx.abs(1)"), "D049", (1, 0, 0)),
    ("refuse_dotted_member", "probe:\n    return: int\n    a.b: x\n    run:\n        return: 0\n", "D049", (1,)),
    ("refuse_dot_after_space", method("x: a .b"), "D049", (1, 0, 1)),
    ("refuse_dot_before_sign", method("a .+ b"), "D049", (1, 1)),
    ("refuse_dot_after_group", method("x: (a b).+"), "D049", (1, 0, 1)),
    ("refuse_dot_after_call", method("x: f(a).b"), "D049", (1, 0, 1)),
    ("refuse_dot_after_index", method("x: a[1].b"), "D049", (1, 0, 1)),
    ("refuse_door_empty", method("x: c."), "D036", (1, 0, 0)),
    ("refuse_door_empty_py", method("x: py."), "D036", (1, 0, 0)),
    ("refuse_door_empty_group", method("x: c. (1)"), "D036", (1, 0, 0)),
    ("refuse_door_empty_square", method("x: c.[1]"), "D036", (1, 0, 0)),
    ("refuse_door_empty_nested", method("x: (c.; a)"), "D036", (1, 0, 0, 0, 0)),
    ("refuse_door_empty_dot", method("x: c. .abs(-7)"), "D036", (1, 0, 0)),
    ("refuse_depth_last", method("x: a .(0)"), "D050", (1, 0, 1)),
    ("refuse_depth_alone", method("a .(0)"), "D050", (1, 1)),
    ("refuse_depth_door", method("x: c.(1)"), "D050", (1, 0, 1)),
    ("refuse_string_head", method('"s": 1'), "S1", (1, 0)),
    ("refuse_spelling_big", method("x: 99999999999999999999"), "S3", (1, 0, 0)),
    ("refuse_spelling_tail", method("x: 1.2.foo"), "S3", (1, 0, 0)),
    ("refuse_spelling_exponent", method("x: 1e999"), "S3", (1, 0, 0)),
    ("refuse_spelling_octal", method("x: 08"), "S3", (1, 0, 0)),
    ("refuse_spelling_hex", method("x: 0x"), "S3", (1, 0, 0)),
    ("refuse_spelling_char", method("x: '\\x100'"), "S3", (1, 0, 0)),
    ("refuse_name_record", method("int: имя 1"), "S9", (1, 0)),
    ("refuse_name_declared", method("size_t: имя 1 + 2"), "S9", (1, 0, 0)),
    ("refuse_name_exact", method("int: `a b` 1"), "S9", (1, 0)),
    ("refuse_name_member", "probe:\n    return: int\n    имя: x\n    run:\n        return: 0\n", "S9", (1,)),
]
for name, source, rule, path in REFUSALS:
    CASES[name] = (source, f"refused {rule} {' '.join(map(str, path))}\n")


def main(argv: list[str]) -> None:
    parts = []
    for name, (source, markup) in CASES.items():
        data, tree = source.encode("utf-8"), markup.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
