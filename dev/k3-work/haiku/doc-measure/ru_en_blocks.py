#!/usr/bin/env python3
"""The lmx blocks of every html/**/*.ru.md page that holds them, against the blocks of its html/**/*.en.md twin.

Read only: nothing is run, nothing is changed. The comparison is byte for byte, block by block, in the order of the page.
A difference that is only in comments is named apart: a comment is a # outside a quoted text that is followed by a space,
a tab, a line break or the end of the line (LMX_grammar: a space after # starts a comment). The English text is normative
(docs/spec/LMX_semantics.en.md, line 7: "The English text is normative; the Russian version follows it."), so each difference
is described as the Russian block against the English one.

Usage: python -I -B ru_en_blocks.py REPORT.md
"""

import difflib
import pathlib
import re
import sys

ROOT = pathlib.Path("C:/Nyasha_Planet/LMX")
OPENING = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^\s`]*)[^\n]*$")
COMMENT_END = " \t\r\n"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return handle.read()


def blocks(text):
    """The closed ```lmx blocks of a page, as doc_examples.blocks finds them: (the number of the body's first line, the body)."""
    found, fence, body, start = [], None, [], 0
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        if fence is not None:
            if re.match(r"^ {0,3}" + re.escape(fence[0]) + r"{" + str(fence[1]) + r",}\s*$", line):
                if fence[2] == "lmx":
                    found.append((start, "".join(body)))
                fence, body = None, []
            else:
                body.append(line)
            continue
        opening = OPENING.match(line)
        if opening:
            fence = (opening[1][0], len(opening[1]), opening[2].lower())
            start, body = number + 1, []
    return found


def split_comment(line):
    """The index of the # that starts a comment (outside quotes, followed by a space, a tab, a line break or the end), or None."""
    quote = None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\" and quote == '"':
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"`'":
            quote = ch
        elif ch == "#" and (i + 1 == len(line) or line[i + 1] in COMMENT_END):
            return i
        i += 1
    return None


def skeleton(body):
    """The block with the text of each comment replaced by #, every other byte and every line break kept."""
    out = []
    for line in body.splitlines(keepends=True):
        i = split_comment(line)
        if i is None:
            out.append(line)
        else:
            out.append(line[:i] + "#" + line[len(line.rstrip("\r\n")):])
    return out


def comment_texts(body):
    """The text of each comment of a block, from its # to the end of its line (without the line break)."""
    out = []
    for line in body.splitlines(keepends=True):
        i = split_comment(line)
        if i is not None:
            out.append(line[i:].rstrip("\r\n"))
    return out


def first_line(body):
    for line in body.splitlines():
        if line.strip():
            return " ".join(line.split())[:110]
    return "(empty block)"


def cell(text, width=150):
    text = " ".join(str(text).split()).replace("|", "\\|").replace("`", "'")
    return text if len(text) <= width else text[: width - 1] + "…"


def describe_code(en_code, ru_code):
    matcher = difflib.SequenceMatcher(None, en_code, ru_code, autojunk=False)
    hunks = [op for op in matcher.get_opcodes() if op[0] != "equal"]
    _, i1, i2, j1, j2 = hunks[0]
    en_text = " / ".join(line.strip() for line in en_code[i1:i2]) or "(no line)"
    ru_text = " / ".join(line.strip() for line in ru_code[j1:j2]) or "(no line)"
    return (f"{len(hunks)} place(s) differ in code; first: en `{cell(en_text, 110)}` / ru `{cell(ru_text, 110)}`")


def main():
    report = pathlib.Path(sys.argv[1])
    ru_pages = sorted((ROOT / "html").rglob("*.ru.md"))
    en_pages = sorted((ROOT / "html").rglob("*.en.md"))

    code_rows, comment_rows, count_rows, reverse_rows = [], [], [], []
    same = comment_only = code_diff = compared_pages = 0
    ru_with_blocks = 0
    seen_en = set()

    for ru in ru_pages:
        ru_blocks = blocks(read(ru))
        if not ru_blocks:
            continue
        ru_with_blocks += 1
        rel = ru.relative_to(ROOT).as_posix()
        twin = ru.with_name(ru.name[: -len(".ru.md")] + ".en.md")
        if not twin.is_file():
            count_rows.append(f"| `{rel}` | Russian has {len(ru_blocks)} lmx block(s) | no English twin file: "
                              f"`{twin.relative_to(ROOT).as_posix()}` | blocks 1–{len(ru_blocks)} have no English twin |")
            continue
        seen_en.add(twin)
        en_blocks = blocks(read(twin))
        en_rel = twin.relative_to(ROOT).as_posix()
        if not en_blocks:
            count_rows.append(f"| `{rel}` | Russian has {len(ru_blocks)} lmx block(s) | `{en_rel}` has no lmx block | "
                              f"blocks 1–{len(ru_blocks)} have no English twin |")
            continue
        compared_pages += 1
        for k in range(min(len(ru_blocks), len(en_blocks))):
            ru_body, en_body = ru_blocks[k][1], en_blocks[k][1]
            number = k + 1
            ru_sk, en_sk = skeleton(ru_body), skeleton(en_body)
            if ru_body == en_body:
                same += 1
            elif ru_sk == en_sk:
                comment_only += 1
                en_c, ru_c = comment_texts(en_body), comment_texts(ru_body)
                diff = next((i for i, (a, b) in enumerate(zip(en_c, ru_c)) if a != b), None)
                if diff is None:
                    detail = f"the comment lines differ in number: en {len(en_c)}, ru {len(ru_c)}"
                    shown_en = shown_ru = "(see the block)"
                else:
                    shown_en, shown_ru = cell(en_c[diff], 90), cell(ru_c[diff], 90)
                    detail = f"comment {diff + 1} of {len(en_c)} differs"
                comment_rows.append(f"| `{rel}` | {number} | {first_line(en_body)} | {detail} | en `{shown_en}` / ru `{shown_ru}` |")
            else:
                code_diff += 1
                code_rows.append(f"| `{rel}` | {number} | {first_line(en_body)} | {first_line(ru_body)} | "
                                 f"{describe_code(en_sk, ru_sk)} |")
        if len(ru_blocks) > len(en_blocks):
            extra = ", ".join(str(k + 1) for k in range(len(en_blocks), len(ru_blocks)))
            count_rows.append(f"| `{rel}` | Russian has {len(ru_blocks)} lmx block(s) | `{en_rel}` has {len(en_blocks)} | "
                              f"Russian blocks {extra} have no English twin block |")
        elif len(en_blocks) > len(ru_blocks):
            extra = ", ".join(str(k + 1) for k in range(len(ru_blocks), len(en_blocks)))
            reverse_rows.append(f"| `{en_rel}` | English has {len(en_blocks)} lmx block(s) | `{rel}` has {len(ru_blocks)} | "
                                f"English blocks {extra} have no Russian twin block |")

    for en in en_pages:
        if en in seen_en:
            continue
        en_blocks = blocks(read(en))
        if not en_blocks:
            continue
        rel = en.relative_to(ROOT).as_posix()
        twin = en.with_name(en.name[: -len(".en.md")] + ".ru.md")
        if not twin.is_file():
            reverse_rows.append(f"| `{rel}` | English has {len(en_blocks)} lmx block(s) | no Russian twin file | "
                                f"blocks 1–{len(en_blocks)} have no Russian twin |")
        else:
            reverse_rows.append(f"| `{rel}` | English has {len(en_blocks)} lmx block(s) | `{twin.relative_to(ROOT).as_posix()}` "
                                f"has no lmx block | blocks 1–{len(en_blocks)} have no Russian twin |")

    out = []
    out.append("# DOC-RU-EN-BLOCKS-20261222")
    out.append("")
    out.append("Haiku, 22 December 2026. The lmx blocks of every `html/**/*.ru.md` page that holds them, against the blocks of "
               "its `.en.md` twin, one for one, byte for byte. Read only: nothing is run, nothing is changed. A difference "
               "that is only in comments (a Russian comment) is named apart, in the second table. The English text is "
               "normative: `docs/spec/LMX_semantics.en.md`, line 7: «The English text is normative; the Russian version "
               "follows it.» So each difference is the Russian block against the English one, and the English decides.")
    out.append("")
    out.append(f"Russian pages with lmx blocks: {ru_with_blocks}; compared with an English twin that has blocks: {compared_pages}. "
               f"Blocks compared: {same + comment_only + code_diff}; identical bytes: {same}; differ only in comments: "
               f"{comment_only}; differ in code: {code_diff}; pages whose block counts differ or that have no twin "
               f"block: {len(count_rows)}; English pages with blocks that the Russian lacks: {len(reverse_rows)}.")
    out.append("")
    out.append("## 1. Blocks that differ in code (the English decides)")
    out.append("")
    out.append("| Russian page | block | first line (en) | first line (ru) | what differs |")
    out.append("|---|---|---|---|---|")
    out.extend(code_rows or ["| none | | | | |"])
    out.append("")
    out.append("## 2. Blocks that differ only in comments (Russian comment text, named apart)")
    out.append("")
    out.append("| Russian page | block | first line (en) | comments | first differing comment |")
    out.append("|---|---|---|---|---|")
    out.extend(comment_rows or ["| none | | | | |"])
    out.append("")
    out.append("## 3. Pages whose twin has no such block (the Russian has a block that the English does not)")
    out.append("")
    out.append("| Russian page | Russian blocks | English twin | what is missing |")
    out.append("|---|---|---|---|")
    out.extend(count_rows or ["| none | | | |"])
    out.append("")
    out.append("## 4. English pages with blocks that the Russian twin does not have")
    out.append("")
    out.append("| English page | English blocks | Russian twin | what is missing |")
    out.append("|---|---|---|---|")
    out.extend(reverse_rows or ["| none | | | |"])
    out.append("")
    report.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("ru pages with blocks", ru_with_blocks, "compared", compared_pages, "same", same, "comment-only", comment_only,
          "code", code_diff, "count rows", len(count_rows), "reverse rows", len(reverse_rows))


if __name__ == "__main__":
    main()
