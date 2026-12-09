r"""The expected results of tests/grammar.lm2 (stage 3, phase G): the roles of a method's DATA and CODE.

usage: python -I -B grammar_samples.py OUT_FILE

A case is a group whose method run is read with the group as its DATA. The markup is written by hand from the rules of
design/stage-3-translator/G-SUBPARSER.md, never taken from a run; the text after a leaf is the item as toLmx prints it,
its lines joined by spaces.
OUT_FILE is tests/grammar-reference.txt: for each case a line `== name source-bytes markup-bytes`, then the source and the
markup.
"""
import pathlib
import sys

CASES = {
    # declarations of DATA and of CODE: records, TYPE heads and modifiers; a result; a member
    "declarations": ("""probe:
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
""", """data
  declaration int: x
  declaration @char: name
  declaration [4]int: table
  declaration const: int: limit 10
  result return: int
  member run
code
  declaration int: y 5
  declaration size_t: i y + 1
  declaration @Model: m
  declaration uninit: int: u
  return
    expression
      name y
"""),
    # control: while with a block, if and else, break, until, a bare return and end
    "control": ("""probe:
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
""", """data
  declaration size_t: n
  result return: int
  member run
code
  declaration size_t: i 0U
  while
    condition
      name i
      operator <
      name n
    block
      if
        condition
          name i
          operator =
          literal 3U
        block
          break
      else
        block
          expression
            name i
            operator :=
            name i
            operator +
            literal 1U
  until
    condition
      name i
      operator =
      name n
  return
  end end: run
"""),
    # calls by name and by path, and expressions, each a statement of its own; the occurrences of a call are those of its body
    "calls": ("""probe:
    return: int
    run:
        f(1)
        a\\b\\c(x)
        x := h()
        (p\\q)
        return: f(x) + 1
""", """data
  result return: int
  member run
code
  call f
    literal 1
  call
    path
      name a
      name b
      call c
        name x
  expression
    name x
    operator :=
    call h
  expression
    path
      name p
      name q
  return
    expression
      call f
        name x
      operator +
      literal 1
"""),
    # alias, os branches, whose bodies are DATA there, and a group member
    "data": ("""probe:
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
""", """data
  alias (Pair :: (int int))
  os
    branch win
      block
        declaration int: h 1
    branch default
      block
        declaration int: h 2
  member inner
  result return: int
  member run
code
  return
    expression
      literal 0
"""),
    # a body of one line that holds a sign is one expression; comments, a disabled Frame and marks are no items
    "one_line": ("""probe:
    # DATA
    return: int
    run:
        # CODE
        #skip: 1
        x := 1 {mark}
""", """data
  result return: int
  member run
code
  expression
    name x
    operator :=
    literal 1
"""),
    # a condition is the chain from the first field: operands joined by signs, prefixes, indexes and a conditional
    "conditions": ("""probe:
    return: int
    run:
        if: ! flag && p\\next != 0 f()
        while: - x < 0
            x := x + 1
        if: a[i] ? 1 : 0
            g()
        if: (x) [0] = 1
            return: 1
""", """data
  result return: int
  member run
code
  if
    condition
      operator !
      name flag
      operator &&
      path
        name p
        name next
      operator !=
      literal 0
    block
      call f
  while
    condition
      operator -
      name x
      operator <
      literal 0
    block
      expression
        name x
        operator :=
        name x
        operator +
        literal 1
  if
    condition
      index a[i]
      operator ?
      literal 1
      operator :
      literal 0
    block
      call g
  if
    condition
      group
        name x
      square [0]
      operator =
      literal 1
    block
      return
        expression
          literal 1
"""),
    # a path: a root and the steps after each \; a square and the name after it are one composite step, written glued or
    # apart; a leading \ is a sign of its own
    "paths": ("""probe:
    return: int
    run:
        a\\b\\c
        p\\[1]q\\r
        p \\ [1] q
        (@s)\\t
        v[i]\\w
        \\x := \\y
        @s\\t := 5
""", """data
  result return: int
  member run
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
        square [1]
        name q
      name r
  expression
    path
      name p
      composite
        square [1]
        name q
  expression
    path
      group
        name @s
      name t
  expression
    path
      index v[i]
      name w
  expression
    operator \\
    name x
    operator :=
    operator \\
    name y
  expression
    path
      name @s
      name t
    operator :=
    literal 5
"""),
    # actuals are the occurrences of the body of a call, adjacent values are not joined, a group holds its own
    "actuals": ("""probe:
    return: int
    run:
        f(a := 5 u)
        g(h(1) 2, (b c))
""", """data
  result return: int
  member run
code
  call f
    name a
    operator :=
    literal 5
    name u
  call g
    call h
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
