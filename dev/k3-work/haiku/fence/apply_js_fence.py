#!/usr/bin/env python3
"""apply_js_fence.py [--apply] TREE   (haiku, 28 December 2026; the JavaScript reader of the fence of `#`, base 230 = be5e0b91d, in the
same commit as kernel 231; Opus's order of 28 December)

The sign of a raw file comment is `#` (the author's order of 28 December, grammar 2.7): a pure column-zero line of N `#` (3 <= N <= 80),
spaces or tabs after them, opens a raw block, the next equally long pure line closes it. The JavaScript reader (lmx-dev/js-parser/lexer.mjs)
asked the fence of `*`; it must ask the fence of `#` BEFORE the ordinary comment `#` (the comment branch read the line first in v2 of the
kernel's mind; here the order is in the code: the fence test sits above `if (ch === "#")`).

In the parser (no display) the fence is refused as before, with the same message; in the display (the highlighter) a fence is a comment
span up to its closing fence, and the `=` blocks stay as they are. The old `*` fence leaves the lexer: `***` is no fence any more, it is
an operator sign, as the kernel says (`***` is no operator of LMX: the reader's refusal).

Tests (lmx-dev/js-parser/tests): the raw file comment tests move to `#` (highlight.test.mjs: the fences, the incomplete block and the
marker loop; parser.test.mjs: the refusal). Nothing else of the tests changes: the operator `*` (parser.test.mjs:186) is no fence.

Dry run by default. --apply writes the files (the tree has lmx-dev/js-parser under it). Exit 0 when every edit was found exactly as many
times as it is written for, 3 when one was not (nothing is written then).
"""
import io
import os
import sys

LEXER = "lmx-dev/js-parser/lexer.mjs"
HIGHLIGHT_TEST = "lmx-dev/js-parser/tests/highlight.test.mjs"
PARSER_TEST = "lmx-dev/js-parser/tests/parser.test.mjs"

FENCE_CHECK = (
    '    if (ch === "#" && pos === lineStart && pureFence(text, pos, "#") !== null) {\n'
    '      const at = display ? null : new Token("op", ch, line, column, source);\n'
    '      if (!display && RAW_FILE_COMMENT.test(text.slice(pos))) {\n'
    '        throw new LMXParseError("raw file comments are outside the bootstrap subset", at);\n'
    '      }\n'
    '      const fence = pureFence(text, pos, "#");\n'
    '      const end = rawBlockEnd(text, fence.end, "#", fence.count);\n'
    '      const piece = text.slice(pos, end);\n'
    '      span(piece, "comment");\n'
    '      advance(piece);\n'
    '      continue;\n'
    '    }\n'
)

REPLACEMENTS = {
    LEXER: [
        (r'const RAW_FILE_COMMENT = /^\*{3,80}[ \t]*(?:\r\n|\r|\n|$)/;',
         r'const RAW_FILE_COMMENT = /^#{3,80}[ \t]*(?:\r\n|\r|\n|$)/;', 1),
        (r'    if (display && pos === lineStart && (ch === "*" || ch === "=")) {',
         r'    if (display && pos === lineStart && ch === "=") {', 1),
        (r'        span(piece, ch === "*" ? "comment" : "string");',
         r'        span(piece, "string");', 1),
        (r'    if (!display && column === 1 && ch === "*" && RAW_FILE_COMMENT.test(text.slice(pos))) {' + '\n'
         r'      throw new LMXParseError("raw file comments are outside the bootstrap subset", location);' + '\n'
         r'    }' + '\n',
         '', 1),
        ('    if (ch === "#") {\n      let end = pos;\n',
         FENCE_CHECK + '    if (ch === "#") {\n      let end = pos;\n', 1),
    ],
    HIGHLIGHT_TEST: [
        (r"""  const raw = '****\n***\n*****\n**** trailing\n\0 <img onerror=x> "unterminated\n****';""",
         r"""  const raw = '####\n###\n#####\n#### trailing\n\0 <img onerror=x> "unterminated\n####';""", 1),
        (r"""  const incomplete = '***\n# anything\n } "';""",
         r"""  const incomplete = '###\n# anything\n } "';""", 1),
        (r"  for (const marker of ['*', '=']) {", r"  for (const marker of ['#', '=']) {", 1),
        (r"        [raw, marker === '*' ? 'comment' : 'string'],",
         r"        [raw, marker === '#' ? 'comment' : 'string'],", 1),
    ],
    PARSER_TEST: [
        (r"  rejects(() => parseSource('***\ntext\n***\n'), /raw file comments/);",
         r"  rejects(() => parseSource('###\ntext\n###\n'), /raw file comments/);", 1),
    ],
}


def apply(tree, apply_it):
    bad = 0
    for rel, edits in REPLACEMENTS.items():
        path = os.path.join(tree, *rel.split("/"))
        text = io.open(path, encoding="utf-8", newline="").read()
        new = text
        for old, replacement, count in edits:
            found = new.count(old)
            if found != count:
                print("%s: %d occurrences of an edit (wanted %d): %s" % (rel, found, count, old[:90].replace("\n", "\\n")))
                bad += 1
                continue
            new = new.replace(old, replacement)
        print("%s: %d edits" % (rel, len(edits)))
        if apply_it and bad == 0 and new != text:
            io.open(path, "w", encoding="utf-8", newline="").write(new)
            print("   written")
    if bad:
        print("nothing written: %d edit(s) not found as expected" % bad)
        return 3
    print("edits found; %s" % ("written" if apply_it else "dry run: nothing written"))
    return 0


def main(argv):
    apply_it = "--apply" in argv
    paths = [a for a in argv if a != "--apply"]
    if len(paths) != 1:
        print("usage: apply_js_fence.py [--apply] TREE")
        return 2
    return apply(paths[0], apply_it)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
