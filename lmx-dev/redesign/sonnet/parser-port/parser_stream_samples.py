r"""The expected results of tests/parser_stream.lm2 (PORT step 3): levels, fences, blank lines, comments and blocks.

usage: python -I -B parser_stream_samples.py GRAPH_TRANS_PROD_EXE OUT_FILE

GRAPH_TRANS_PROD_EXE is the win-s5-19 graph tool, run as in parser_output_samples.py. A tree of FORMER is the former P0's
tree of the source, its `##` tails dropped and a block text atom written as the string it holds; a refusal is written
`REFUSED code line:column message`. Where the former P0 differs from the grammar (a dedent through several levels,
end/return/until as trailers) the tree is written here from the grammar (GRAMMAR). It drops comments, so the trees that
show them are written from the rule of PORT (COMMENTS). OUT_FILE is tests/parser-stream-reference.txt: for each case a
line `== name source-bytes tree-bytes comments`, the source (\ written \\ and CR written \r) and the expected text.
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
}
GRAMMAR = {
    # a dedent completes any number of levels (grammar 16)
    "dedent_many": ("a:\n    b:\n        c:\n            d\ne\n",
                    'structure fields=2\n  frame head="a" body=structure fields=1\n    frame head="b" body=structure fields=1\n'
                    '      frame head="c" body=structure fields=1\n        atom "d"\n  atom "e"\n'),
    "dot_dedent": ("a\n.\n. . b\nc\n",
                   'structure fields=3\n  atom "a"\n  structure fields=1\n    atom "b"\n  atom "c"\n'),
    # a delimiter at a level with nothing open at it, the next line back at the root
    "refused_delimiter": (". . .\nx\n", "REFUSED 8 1:6 source level has no open parent structure\n"),
    # end, return and until are ordinary fields where they are written
    "end_words": ("f:\n    x\nend: f\nreturn: 0\nuntil: y\n",
                  'structure fields=4\n  frame head="f" body=structure fields=1\n    atom "x"\n'
                  '  frame head="end" body=structure fields=1\n    atom "f"\n'
                  '  frame head="return" body=structure fields=1\n    atom "0"\n'
                  '  frame head="until" body=structure fields=1\n    atom "y"\n'),
    # the forms of step 4 and step 5 are refused by the stand-in reader of step 3
    "stand_in": ("a(b)\n", "REFUSED 100 1:2 not carried yet: step 3 reads words and name: Frames\n"),
    "stand_in_mix": ("{a}\n", "REFUSED 100 1:1 not carried yet: Mix and % elements are step 5\n"),
    "stand_in_off": ("% x\n", "REFUSED 100 1:1 not carried yet: Mix and % elements are step 5\n"),
    # Lines that start like a fence and are none: read in parts, the former P0 ends the reading early where a part ends
    # inside such a line; the grammar decides -- the line is a layout line (the stand-in refuses it here)
    "stand_in_stars": ("a\n** x\n", "REFUSED 100 2:1 not carried yet: step 3 reads words and name: Frames\n"),
    "stand_in_equals": ("== x\n", "REFUSED 100 1:1 not carried yet: step 3 reads words and name: Frames\n"),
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
    "comment_spaces": ("#  two  spaces \t\r\n#\n",
                       'structure fields=2\n  comment "  two  spaces"\n  comment ""\n'),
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
    # a source's \ and CR are written \\ and \r: git keeps the file's line ends as LF
    data = source.encode("utf-8").replace(b"\\", b"\\\\").replace(b"\r", b"\\r")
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
