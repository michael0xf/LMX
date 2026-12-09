r"""The expected results of tests/grammar.lm2 (stage 3, phase G): the roles of a method's DATA and CODE.

usage: python -I -B grammar_samples.py OUT_FILE

A case is a group whose method run is read with the group as its DATA. The markup is written by hand from the rules of
design/stage-3-translator/G-SUBPARSER.md, never taken from a run; the text after a leaf is the item as toLmx prints it, its
lines joined by spaces, and after a call, a declaration, a member or a branch the head of its Frame. OUT_FILE is
tests/grammar-reference.txt: for each case a line `== name source-bytes markup-bytes`, then the source and the markup.
"""
import pathlib
import sys

CASES = {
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


def main(argv: list[str]) -> None:
    parts = []
    for name, (source, markup) in CASES.items():
        data, tree = source.encode("utf-8"), markup.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
