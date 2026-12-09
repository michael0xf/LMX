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
    expression y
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
    condition i < n
    block
      if
        condition i = 3U
        block
          break
      else
        block
          expression i := i + 1U
  until
    condition i = n
  return
  end end: run
"""),
    # calls by name and by path, and expressions, each a statement of its own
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
  call f: 1
  call (a \\ b \\ c(x))
  expression (x := h())
  expression (p \\ q)
  return
    expression f(x) + 1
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
    expression 0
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
  expression x := 1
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
    condition ! flag && p \\ next != 0
    block
      call f:
  while
    condition - x < 0
    block
      expression x := x + 1
  if
    condition a[i] ? 1 : 0
    block
      call g:
  if
    condition (x) [0] = 1
    block
      return
        expression 1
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
