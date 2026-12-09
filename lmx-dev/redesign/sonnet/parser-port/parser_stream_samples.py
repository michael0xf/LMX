r"""The expected results of tests/parser_stream.lm2 (PORT step 3): levels, fences, blank lines, comments and blocks.

usage: python -I -B parser_stream_samples.py GRAPH_TRANS_PROD_EXE OUT_FILE

GRAPH_TRANS_PROD_EXE is the win-s5-19 graph tool, run as in parser_output_samples.py. A tree of FORMER is the former P0's
tree of the source, its `##` tails dropped and a block text atom written as the string it holds; a refusal is written
`REFUSED code line:column message`. Where the former P0 differs from the grammar (a dedent through several levels,
end/return/until as trailers) the tree is written here from the grammar (GRAMMAR). It drops comments, so the trees that
show them are written from the rule of PORT (COMMENTS). OUT_FILE is tests/parser-stream-reference.txt: for each case a
line `== name source-bytes tree-bytes comments`, the source (\ written \\, CR written \r and the byte 0 written \0) and
the expected text.
parser-stream-long.txt beside it is a file longer than one part of parse_file.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

FORMER = {
    "standalone_fence": "---\n",
    "nest": "a:\n    b: c\n        d\n    e\nf g\n",
    "chain": "a: b: x\n  c\n",
    "chain_empty": "a: b:\n  c\n",
    "anonymous": "x\n    y\n    z\nw\n",
    "dedent_mid": "a:\n    b:\n        c\n    d\n",
    "blank": "a:\n    b\n\n    c\nd\n",
    "blank_spaces": "a:\n    b\n  \t\n    c\n",
    "fence_open": "a\n---\n    b\nc\n",
    "fence_close": "a:\n    b\n    ---\n        c\n    d\n---\ne\n",
    "fence_root_deeper": "---\n    x\n",
    "fence_end": "a\n---\n",
    "fence_twice": "a:\n    b\n    ---\n    ---\n        c\n",
    "fence_indented": "x\n    ---\n    y\n",
    "fence_long": "a\n" + "-" * 80 + "\n    b\n",
    "dots": "a:\n. b:\n. . c\n. d\ne\n",
    "dot_first": ".\n. . x\n",
    "dot_gap": ".\n. . x\n. y\n",
    "dot_root": ".\nx\n",
    "dot_item": ". x\ny\n",
    "dot_items": "a\n. x\n. y\nz\n",
    "dot_comment": "a:\n    b\n. # sep\n. . c\n",
    "wrap_fence": "a: x\n    b\n    ---\n    c\n",
    "wrap_fence_child": "a: x\n    ---\n        c\n",
    "wrap_block": "a: x\n===\nq\n===\n    y\n",
    "wrap_deeper": "a: x\n    b\n        c\n    d\ne\n",
    "wrap_inner": "a: b: x\n    d\n",
    "wrap_declaration": "int: x 5\n    y\n",
    "soft_then_zero": "a: b: x\ny\n",
    "end_inside": "f:\n    x\n    end: f\ny\n",
    "block": "x:\n===\ntext\n===\ny\n",
    "block_root": "===\ntext\n===\ny\n",
    "block_empty": "a\n===\n===\n",
    "block_fence": "a\n---\n===\ntext\n===\n",
    "block_chain": "a: b: c\n===\nq\n===\n",
    "block_blank": "x:\n===\n\ntext\n\n===\ny\n",
    "block_signs": "x:\n====\na === b\n====\n",
    "raw": "a\n***\nnote\n***\nb\n",
    "raw_stars": "a\n***\n****\n** x\n***\nb\n",
    "raw_at_end": "a\n***\n***",
    "column_jump": "a:\n    b\n        c\n",
    "column_first": "a:\n        b\n",
    "tabs": "a:\n\tb\n\t\tc\n        d\n",
    "dash_comment": "a:\n    b\n--- # done\nc\n",
    "bom": "\ufeffa b\n",
    "crlf": "a:\r\n    b\r\n\r\nc\r\n",
    "no_final_break": "a:\n    b",
    "numbers": "f: 1 2U 0x10\n    g\n",
    "declarations": "int: x 5\nlong:\n    c\n    7\n",
    "refused_dedent": "a:\n    b\n  c\n",
    "refused_dedent_wrap": "a: b: x\n        d\n    e\n",
    "refused_unmatched": "a:\n    b\n        c\n     d\n",
    "refused_increase": "a:\n. . . b\n",
    "refused_first_level": ". . . x\n",
    "refused_dashes_text": "--- x\n",
    "refused_dashes_long": "-" * 81 + "\n",
    "refused_raw_open": "a\n***\nnote\n",
    "refused_raw_text": "*** x\n***\n",
    "refused_raw_long": "*" * 81 + "\n",
    "refused_block_open": "===\ntext\n",
    "refused_block_text": "=== x\n===\n",
    "refused_block_long": "=" * 81 + "\n",
    # forms of step 4; and a line that starts like a fence and is none, which read in parts stays a layout line
    "call": "a(b)\n",
    "stars": "a\n** x\n",
}
GRAMMAR = {
    # a dedent completes any number of levels (grammar 16)
    "dedent_many": ("a:\n    b:\n        c:\n            d\ne\n",
                    'structure fields=2\n  frame head="a" body=structure fields=1\n    frame head="b" body=structure fields=1\n'
                    '      frame head="c" body=structure fields=1\n        atom "d"\n  atom "e"\n'),
    "dot_dedent": ("a\n.\n. . b\nc\n",
                   'structure fields=3\n  atom "a"\n  structure fields=1\n    atom "b"\n  atom "c"\n'),
    # a delimiter two or more levels below the deepest open one is refused (grammar 2.6.1)
    "refused_delimiter": (". . .\nx\n", "REFUSED 8 1:6 source level has no open parent structure\n"),
    # a delimiter one level below the deepest open one stands in its body (grammar 2.6.1)
    "marker_below": ("x\n y\n  ---\n     c\na:\n d\n  ---\n     e\n",
                     'structure fields=3\n  atom "x"\n  structure fields=2\n    atom "y"\n    structure fields=1\n'
                     '      atom "c"\n  frame head="a" body=structure fields=2\n    atom "d"\n    structure fields=1\n'
                     '      atom "e"\n'),
    # a point directly before a digit starts a number wherever it stands, at the start of a line too (grammar 1.3, 2.4)
    "dot_numbers": ("x .5 .5e3\n(b, .713e12) f(.5,-.5)\nc:\n    .5 .5\n",
                    'structure fields=6\n  atom "x"\n  atom "0.5"\n  atom "5e+02"\n  structure fields=2\n'
                    '    atom "b"\n    atom "7.13e+11"\n  frame head="f" body=structure fields=2\n    atom "0.5"\n'
                    '    structure fields=2\n      atom "-"\n      atom "0.5"\n  frame head="c" body=structure fields=2\n'
                    '    atom "0.5"\n    atom "0.5"\n'),
    # the dots that set a level stop before a number: .5 is 0.5 at level 0, ..5 is .5 at level 1, and 5 at level 1 is . 5
    "dot_levels": ("a:\n.5\nb:\n..5\nc:\n. 5\n",
                   'structure fields=4\n  frame head="a" body=structure fields=0\n  atom "0.5"\n'
                   '  frame head="b" body=structure fields=1\n    atom "0.5"\n'
                   '  frame head="c" body=structure fields=1\n    atom "5"\n'),
    # a dot inside a word is a byte of it, a doubled one too (grammar 7.3)
    "dot_words": ("[TK..e, []] a..(2) b.. c\n",
                  'structure fields=5\n  Square structure fields=2\n    atom "TK..e"\n    Square structure fields=0\n'
                  '  atom "a."\n  frame head="." body=structure fields=1\n    atom "2"\n  atom "b.."\n  atom "c"\n'),
    # a number runs as a C preprocessing number; one that names no number is one field (grammar 1.3)
    "number_spellings": ("x 08 0x 1e 1e+x 1.2.foo 1..5\n",
                         'structure fields=7\n  atom "x"\n  atom "08"\n  atom "0x"\n  atom "1e"\n  atom "1e+x"\n'
                         '  atom "1.2.foo"\n  atom "1..5"\n'),
    # a comma part is grouped for a sign; the depth field .(E) is a Frame, no sign
    "depth_parts": ("(a, .(2)) f(.(2), b) (a, .(2) + c)\n",
                    'structure fields=3\n  structure fields=2\n    atom "a"\n    frame head="." body=structure fields=1\n'
                    '      atom "2"\n  frame head="f" body=structure fields=2\n    frame head="." body=structure fields=1\n'
                    '      atom "2"\n    atom "b"\n  structure fields=2\n    atom "a"\n    structure fields=3\n'
                    '      frame head="." body=structure fields=1\n        atom "2"\n      atom "+"\n      atom "c"\n'),
    # the byte 0 belongs to raw text and comments alone (grammar 1.2)
    "refused_zero_word": ("a\0b\n", "REFUSED 30 1:2 NUL byte outside raw text and comments\n"),
    "refused_zero_exact": ("x `a\0b`\n", "REFUSED 30 1:5 NUL byte outside raw text and comments\n"),
    "refused_zero_string": ('x "a\0b"\n', "REFUSED 30 1:5 NUL byte outside raw text and comments\n"),
    "zero_raw": ('"""a\0b"""\n===\nc\0\n===\nd # \0\n***\n\0\n***\n',
                 'structure fields=3\n  atom ""a\\0b""\n  atom ""c\\0""\n  atom "d"\n'),
    # end, return and until are ordinary fields where they are written
    "end_words": ("f:\n    x\nend: f\nreturn: 0\nuntil: y\n",
                  'structure fields=4\n  frame head="f" body=structure fields=1\n    atom "x"\n'
                  '  frame head="end" body=structure fields=1\n    atom "f"\n'
                  '  frame head="return" body=structure fields=1\n    atom "0"\n'
                  '  frame head="until" body=structure fields=1\n    atom "y"\n'),
    # == is no composite sign, so it reads as two = atoms (grammar 3.2); the translator refuses it, not the parser
    "double_equals": ("== x\n", 'structure fields=3\n  atom "="\n  atom "="\n  atom "x"\n'),
    # a bracket group of several lines is read as a document of its own (grammar 2.5)
    "group_lines": ("D: (\n    a\n    b\n        c\n    d\n)\n",
                    'structure fields=1\n  frame head="D" body=structure fields=1\n    structure fields=4\n'
                    '      atom "a"\n      atom "b"\n      structure fields=1\n        atom "c"\n      atom "d"\n'),
    "group_dots": ("D: (\n. a\n. b\n)\n",
                   'structure fields=1\n  frame head="D" body=structure fields=1\n    structure fields=2\n'
                   '      atom "a"\n      atom "b"\n'),
    "group_comma": ("f(a + 1,\n    b)\n",
                    'structure fields=1\n  frame head="f" body=structure fields=2\n    structure fields=3\n'
                    '      atom "a"\n      atom "+"\n      atom "1"\n    atom "b"\n'),
    # a comma separates expressions (grammar 2.3): the one before it and the one after it become a Structure where they hold
    # several fields, and a value right after a value begins the next expression, so a comma gathers nothing earlier
    "comma_expressions": ("f(a, -b)\nf(a + 1, b)\nf(a b - c, d)\nf(a b, c)\nf(a -b)\n",
                          'structure fields=5\n'
                          '  frame head="f" body=structure fields=2\n    atom "a"\n    structure fields=2\n'
                          '      atom "-"\n      atom "b"\n'
                          '  frame head="f" body=structure fields=2\n    structure fields=3\n      atom "a"\n'
                          '      atom "+"\n      atom "1"\n    atom "b"\n'
                          '  frame head="f" body=structure fields=3\n    atom "a"\n    structure fields=3\n'
                          '      atom "b"\n      atom "-"\n      atom "c"\n    atom "d"\n'
                          '  frame head="f" body=structure fields=3\n    atom "a"\n    atom "b"\n    atom "c"\n'
                          '  frame head="f" body=structure fields=3\n    atom "a"\n    atom "-"\n    atom "b"\n'),
    # an expression between two commas is one Structure, once
    "comma_between": ("f(a, b + c, d)\n",
                      'structure fields=1\n  frame head="f" body=structure fields=3\n    atom "a"\n'
                      '    structure fields=3\n      atom "b"\n      atom "+"\n      atom "c"\n    atom "d"\n'),
    # in a vertical body the comma groups the expression before it and the one after it, never the declarations and the
    # lines around them (grammar 2.3)
    "comma_body": ("f:\n    int: n 1\n    x := y,\n    \\p := m\n    return: 0\n",
                   'structure fields=1\n  frame head="f" body=structure fields=4\n'
                   '    frame head="int" body=structure fields=2\n      atom "n"\n      atom "1"\n'
                   '    structure fields=3\n      atom "x"\n      atom ":="\n      atom "y"\n'
                   '    structure fields=4\n      atom "\\"\n      atom "p"\n      atom ":="\n      atom "m"\n'
                   '    frame head="return" body=structure fields=1\n      atom "0"\n'),
    # a Frame written with a colon holds the rest of its item, so no sign after it continues it: the line below it begins
    # the next expression, and the comma after that line gathers the declaration above it into nothing (grammar 2.3)
    "comma_colon_frame": ("f:\n    int: n 1\n    \\p := m,\n    return: 0\n",
                          'structure fields=1\n  frame head="f" body=structure fields=3\n'
                          '    frame head="int" body=structure fields=2\n      atom "n"\n      atom "1"\n'
                          '    structure fields=4\n      atom "\\"\n      atom "p"\n      atom ":="\n      atom "m"\n'
                          '    frame head="return" body=structure fields=1\n      atom "0"\n'),
    # a ; parts the segments, and the comma parts of a segment end with it
    "comma_segments": ("f(a - b, c d; e - f)\n",
                       'structure fields=1\n  frame head="f" body=structure fields=2\n    structure fields=3\n'
                       '      structure fields=3\n        atom "a"\n        atom "-"\n        atom "b"\n'
                       '      atom "c"\n      atom "d"\n    structure fields=3\n      atom "e"\n      atom "-"\n'
                       '      atom "f"\n'),
    # a missing position stands between two commas; the expression after it begins after a comma
    "comma_skipped": ("f(a,, -b)\n",
                      'structure fields=1\n  frame head="f" body=structure fields=3\n    atom "a"\n'
                      '    PositionalSkip atom ""\n    structure fields=2\n      atom "-"\n      atom "b"\n'),
    # one trailing separator is allowed and holds no position
    "comma_trailing": ("f(a - b,)\n",
                       'structure fields=1\n  frame head="f" body=structure fields=1\n    structure fields=3\n'
                       '      atom "a"\n      atom "-"\n      atom "b"\n'),
    "group_nested": ("f(g(a\n        b)\n    c)\n",
                     'structure fields=1\n  frame head="f" body=structure fields=2\n'
                     '    frame head="g" body=structure fields=2\n      atom "a"\n      atom "b"\n    atom "c"\n'),
    # a blank line closes no bracket (grammar 16), and a line left of the group's first leaves it
    "group_blank": ("f: (1\n      \n    2)\n",
                    "REFUSED 5 2:1 blank line inside an unclosed form (the opening delimiter is at 1:4)\n"),
    "group_shallow": ("D: (\n        a\n    b\n)\n",
                      "REFUSED 13 3:5 bounded form continuation must stay inside the form\n"),
    # Mix marks are documents of their own, each a Structure named { among the fields (grammar 2.8)
    "mix_mark": ("{a}\n", 'structure fields=1\n  MIX structure fields=1\n    atom "a"\n'),
    "mix_inline": ("x: {color: red} a\n",
                   'structure fields=1\n  frame head="x" body=structure fields=2\n    MIX structure fields=1\n'
                   '      frame head="color" body=structure fields=1\n        atom "red"\n    atom "a"\n'),
    "mix_waits": ("a:\n    b\n{m}\n    c\n",
                  'structure fields=1\n  frame head="a" body=structure fields=3\n    atom "b"\n'
                  '    MIX structure fields=1\n      atom "m"\n    atom "c"\n'),
    "mix_end": ("a:\n    b\n{m}\n",
                'structure fields=1\n  frame head="a" body=structure fields=2\n    atom "b"\n'
                '    MIX structure fields=1\n      atom "m"\n'),
    # at the end it stays in the block of the last line, not in a body that no line opened
    "mix_end_inline": ("a: x\n{m}\n",
                       'structure fields=2\n  frame head="a" body=structure fields=1\n    atom "x"\n'
                       '  MIX structure fields=1\n    atom "m"\n'),
    "mix_blank": ("a:\n{m}\n\n    b: 1\n",
                  'structure fields=3\n  frame head="a" body=structure fields=0\n  MIX structure fields=1\n'
                  '    atom "m"\n  structure fields=1\n    frame head="b" body=structure fields=1\n      atom "1"\n'),
    "mix_leading": ("a:\n{c} b\n",
                    'structure fields=1\n  frame head="a" body=structure fields=2\n    MIX structure fields=1\n'
                    '      atom "c"\n    atom "b"\n'),
    "mix_dashes": ("a\n--- {m}\nb\n",
                   'structure fields=3\n  atom "a"\n  MIX structure fields=1\n    atom "m"\n  atom "b"\n'),
    "mix_comment": ("f(a {# )} b)\n",
                    'structure fields=1\n  frame head="f" body=structure fields=3\n    atom "a"\n'
                    '    MIX structure fields=0\n    atom "b"\n'),
    "mix_empty": ("x: {}\n", 'structure fields=1\n  frame head="x" body=structure fields=1\n    MIX structure fields=0\n'),
    # spaces after { are no indentation, where the former P0 opened a level (levels inside braces begin at zero)
    "mix_spaced": ("{ x }\ny: ( z\n)\n",
                   'structure fields=2\n  MIX structure fields=1\n    atom "x"\n  frame head="y" body=structure fields=1\n'
                   '    structure fields=1\n      atom "z"\n'),
    "mix_multiline": ("x: {p: (q\n   r)}\ny: 1\n",
                      'structure fields=2\n  frame head="x" body=structure fields=1\n    MIX structure fields=1\n'
                      '      frame head="p" body=structure fields=1\n        structure fields=2\n'
                      '          atom "q"\n          atom "r"\n  frame head="y" body=structure fields=1\n    atom "1"\n'),
    # the marks of a string are Mix trees kept after its atom at the number of its characters before them; one that
    # fails gives nothing, an unmatched { is text, and the reader goes on after them (grammar 2.8.3)
    "string_mark": ('x: "a{m}" b, c\ny: 1\n',
                    'structure fields=2\n  frame head="x" body=structure fields=3\n    atom ""a{m}""\n'
                    '      MIX at 2 structure fields=1\n        atom "m"\n    atom "b"\n    atom "c"\n'
                    '  frame head="y" body=structure fields=1\n    atom "1"\n'),
    "string_mark_faults": ('x: "{(}{a ?}{z}" y\n',
                           'structure fields=1\n  frame head="x" body=structure fields=2\n    atom ""{(}{a ?}{z}""\n'
                           '      MIX at 4 structure fields=2\n        atom "a"\n        atom "?"\n'
                           '      MIX at 9 structure fields=1\n        atom "z"\n    atom "y"\n'),
    "string_mark_unmatched": ('x: """{ "{y}" {z"""\n',
                              'structure fields=1\n  frame head="x" body=structure fields=1\n'
                              '    atom ""{ \\"{y}\\" {z""\n'),
    "string_mark_nested": ('x: """a{p: "q{r}"}"""\n',
                           'structure fields=1\n  frame head="x" body=structure fields=1\n'
                           '    atom ""a{p: \\"q{r}\\"}""\n      MIX at 4 structure fields=1\n'
                           '        frame head="p" body=structure fields=1\n          atom ""q{r}""\n'
                           '            MIX at 2 structure fields=1\n              atom "r"\n'),
    "string_mark_group": ('D: (\n    "{a}" b\n)\n',
                          'structure fields=1\n  frame head="D" body=structure fields=1\n    structure fields=2\n'
                          '      atom ""{a}""\n        MIX at 1 structure fields=1\n          atom "a"\n'
                          '      atom "b"\n'),
    # a # glued to a Structure disables it and goes into its name; followed by a space or the line end it opens a
    # comment; before anything else it is refused. % is only the remainder sign (grammar 2.7)
    "off_atom": ("#x\n", "REFUSED 6 1:1 unexpected character in field list\n"),
    "off_paren": ("x #)\n", "REFUSED 6 1:3 unexpected character in field list\n"),
    "off_mark_paren": ("x: a {#)} b\n", "REFUSED 6 1:7 unexpected character in field list\n"),
    "off_remainder": ("x %(y + 1)\n",
                      'structure fields=3\n  atom "x"\n  atom "%"\n  structure fields=3\n    atom "y"\n'
                      '    atom "+"\n    atom "1"\n'),
    "off_frame": ("#x: 1\ny\n",
                  'structure fields=2\n  frame head="#x" body=structure fields=1\n    atom "1"\n  atom "y"\n'),
    "off_block": ('#Draft:\n    title: "Draft"\n    pages: 12\nPublished:\n    title: "First edition"\n',
                  'structure fields=2\n  frame head="#Draft" body=structure fields=2\n'
                  '    frame head="title" body=structure fields=1\n      atom ""Draft""\n'
                  '    frame head="pages" body=structure fields=1\n      atom "12"\n'
                  '  frame head="Published" body=structure fields=1\n'
                  '    frame head="title" body=structure fields=1\n      atom ""First edition""\n'),
    "off_after_atom": ("#Draft: 1\nx #(y + 1)\n",
                       'structure fields=3\n  frame head="#Draft" body=structure fields=1\n    atom "1"\n  atom "x"\n'
                       '  frame head="#" body=structure fields=3\n    atom "y"\n    atom "+"\n    atom "1"\n'),
    "off_composite": ("#a[i]: 1\n",
                      'structure fields=1\n  frame head="#a[i]" body=structure fields=1\n    atom "1"\n'),
    # a path starts with an atom, which a # does not disable
    "off_path": ("#a\\b: 1\n", "REFUSED 6 1:1 unexpected character in field list\n"),
    "off_square": ("#a[i] y\n",
                   'structure fields=2\n  frame head="#a[" body=structure fields=1\n    atom "i"\n  atom "y"\n'),
    "off_anonymous": ("#(a b) c\n",
                      'structure fields=2\n  frame head="#" body=structure fields=2\n    atom "a"\n    atom "b"\n'
                      '  atom "c"\n'),
    "off_after_comma": ("#f(a), #g: 1\n",
                        'structure fields=2\n  frame head="#f" body=structure fields=1\n    atom "a"\n'
                        '  frame head="#g" body=structure fields=1\n    atom "1"\n'),
    "off_in_call": ("f(a, #(b))\n",
                    'structure fields=1\n  frame head="f" body=structure fields=2\n    atom "a"\n'
                    '    frame head="#" body=structure fields=1\n      atom "b"\n'),
    "off_declaration": ("#int: x 5\n",
                        'structure fields=1\n  frame head="#int" body=structure fields=2\n    atom "x"\n    atom "5"\n'),
    "off_nested": ("#x: f\n    #y: 1\nz\n",
                   'structure fields=2\n  frame head="#x" body=structure fields=2\n    atom "f"\n'
                   '    structure fields=1\n      frame head="#y" body=structure fields=1\n        atom "1"\n'
                   '  atom "z"\n'),
    "off_group": ("D: (\n    a\n    #b:\n        c\n    d\n)\n",
                  'structure fields=1\n  frame head="D" body=structure fields=1\n    structure fields=3\n'
                  '      atom "a"\n      frame head="#b" body=structure fields=1\n        atom "c"\n      atom "d"\n'),
    "off_lost": ("#x: a ) b\n", "REFUSED 33 1:7 unmatched closing parenthesis\n"),
}
# comments are fields named # (PORT): each source with its tree, comments shown
COMMENTS = {
    "comment_places": ("# top\nD:\n    # inner\n    f: a # tail\n",
                       'structure fields=2\n  comment " top"\n  frame head="D" body=structure fields=3\n'
                       '    comment " inner"\n    frame head="f" body=structure fields=1\n      atom "a"\n    comment " tail"\n'),
    "comment_column0": ("f:\n    a\n# note\n    b\n",
                        'structure fields=1\n  frame head="f" body=structure fields=3\n    atom "a"\n    comment " note"\n'
                        '    atom "b"\n'),
    "comment_deeper": ("f:\n    a\n        # deep\nb\n",
                       'structure fields=2\n  frame head="f" body=structure fields=2\n    atom "a"\n    comment " deep"\n'
                       '  atom "b"\n'),
    "comment_order": ("f:\n    a:\n        x\n# first\n        # second\n    b\n",
                      'structure fields=1\n  frame head="f" body=structure fields=4\n'
                      '    frame head="a" body=structure fields=1\n      atom "x"\n    comment " first"\n    comment " second"\n'
                      '    atom "b"\n'),
    "comment_blank": ("f:\n    a\n    # in f\n\nb\n",
                      'structure fields=2\n  frame head="f" body=structure fields=2\n    atom "a"\n    comment " in f"\n'
                      '  atom "b"\n'),
    "comment_blank_root": ("f:\n    a\n# root\n\nb\n",
                           'structure fields=3\n  frame head="f" body=structure fields=1\n    atom "a"\n  comment " root"\n'
                           '  atom "b"\n'),
    "comment_last": ("f:\n    a\n    # last",
                     'structure fields=1\n  frame head="f" body=structure fields=2\n    atom "a"\n    comment " last"\n'),
    "comment_raw": ("a\n***\nnote one\n\nnote two\n***\nb\n",
                    'structure fields=3\n  atom "a"\n  comment "note one\\n\\nnote two"\n  atom "b"\n'),
    "comment_raw_empty": ("***\n***\n", 'structure fields=1\n  comment ""\n'),
    "comment_dashes": ("a:\n    b\n--- # done\nc\n",
                       'structure fields=3\n  frame head="a" body=structure fields=1\n    atom "b"\n  comment " done"\n'
                       '  atom "c"\n'),
    "comment_dots": ("a:\n    b\n. # sep\n. . c\n",
                     'structure fields=1\n  frame head="a" body=structure fields=3\n    atom "b"\n    comment " sep"\n'
                     '    structure fields=1\n      atom "c"\n'),
    "comment_before_dashes": ("a:\n    b\n    # inside a\n---\nc\n",
                              'structure fields=2\n  frame head="a" body=structure fields=2\n    atom "b"\n'
                              '    comment " inside a"\n  atom "c"\n'),
    "comment_tail_only": ("a: x\n    # c\nb\n",
                          'structure fields=2\n  frame head="a" body=structure fields=2\n    atom "x"\n    comment " c"\n'
                          '  atom "b"\n'),
    "comment_tail_wrap": ("a: x\n    # c\n    y\n",
                          'structure fields=1\n  frame head="a" body=structure fields=2\n    atom "x"\n'
                          '    structure fields=2\n      comment " c"\n      atom "y"\n'),
    "comment_anonymous": ("x\n    # c\n    y\n",
                          'structure fields=2\n  atom "x"\n  structure fields=2\n    comment " c"\n    atom "y"\n'),
    "comment_head": ("a: # head\n    b\n",
                     'structure fields=2\n  frame head="a" body=structure fields=1\n    atom "b"\n  comment " head"\n'),
    "comment_spaced_forms": ("# x: 1\n#\n",
                             'structure fields=2\n  comment " x: 1"\n  comment ""\n'),
    "comment_in_mark": ("x: a {# )} b\n",
                        'structure fields=1\n  frame head="x" body=structure fields=3\n    atom "a"\n'
                        '    MIX structure fields=1\n      comment " )"\n    atom "b"\n'),
    "comment_spaces": ("#  two  spaces \t\r\n#\n",
                       'structure fields=2\n  comment "  two  spaces"\n  comment ""\n'),
    "comment_group": ("f(a, # one\n    b) # two\n",
                      'structure fields=2\n  frame head="f" body=structure fields=3\n    atom "a"\n'
                      '    comment " one"\n    atom "b"\n  comment " two"\n'),
    "comment_disabled": ("#x: 1 # off\ny\n",
                         'structure fields=3\n  frame head="#x" body=structure fields=1\n    atom "1"\n'
                         '  comment " off"\n  atom "y"\n'),
    "comment_mix": ("x: {a # in\n    b}\n",
                    'structure fields=1\n  frame head="x" body=structure fields=1\n    MIX structure fields=3\n'
                    '      atom "a"\n      comment " in"\n      structure fields=1\n        atom "b"\n'),
    "comment_before_mark": ("{a}\n# c\nx\n",
                            'structure fields=3\n  MIX structure fields=1\n    atom "a"\n  comment " c"\n'
                            '  atom "x"\n'),
}
TAIL = re.compile(r"\s##(?:\s+(?:\{[^{}]*\}|\[[^\[\]]*\]))*\s*$")
BLOCK = re.compile(r'atom "(={3,})[ \t]*\n(?:(.*?)\n)?\1"\n', re.DOTALL)
ERROR = re.compile(r"P0 parse error (\d+) at (\d+:\d+): (.*)")


def escaped(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")


def former(tool: pathlib.Path, source: pathlib.Path) -> str:
    done = subprocess.run([str(tool), "0", "entry", "0", "--", "p0", str(source), "flags"],
                          cwd=tool.parents[1] / "src", capture_output=True, timeout=60)
    if done.returncode != 0:
        error = ERROR.search(done.stderr.decode("utf-8", "replace"))
        if not error:
            raise SystemExit(f"{source.name}: {done.stderr.decode('utf-8', 'replace')}")
        return f"REFUSED {error[1]} {error[2]} {error[3].strip()}\n"
    text = done.stdout.decode("utf-8").replace("\r\n", "\n").split("l2_eternal_driver:", 1)[0]
    text = "".join(TAIL.sub("", line) + "\n" for line in text.splitlines())
    return BLOCK.sub(lambda found: f'atom ""{escaped(found[2] or "")}""\n', text)


def case(name: str, source: str, expected: str, comments: int) -> bytes:
    # a source's \, CR and byte 0 are written \\, \r and \0: git keeps the file's line ends as LF, and a tracked text
    # file holds no byte 0
    data = source.encode("utf-8").replace(b"\\", b"\\\\").replace(b"\r", b"\\r").replace(b"\0", b"\\0")
    tree = expected.encode("utf-8")
    return f"== {name} {len(data)} {len(tree)} {comments}\n".encode("ascii") + data + tree


def main(argv: list[str]) -> None:
    tool, out = pathlib.Path(argv[0]).resolve(), pathlib.Path(argv[1])
    parts = []
    with tempfile.TemporaryDirectory() as work:
        for name, source in FORMER.items():
            path = pathlib.Path(work, name + ".lm2")
            path.write_bytes(source.encode("utf-8"))
            parts.append(case(name, source, former(tool, path), 0))
    parts.extend(case(name, source, expected, 0) for name, (source, expected) in GRAMMAR.items())
    parts.extend(case(name, source, expected, 1) for name, (source, expected) in COMMENTS.items())
    out.write_bytes(b"".join(parts))
    # 600 Frames in 5400 bytes, which parse_file reads in parts
    out.with_name("parser-stream-long.txt").write_bytes(b"a:\n    b\n" * 600)


if __name__ == "__main__":
    main(sys.argv[1:])
