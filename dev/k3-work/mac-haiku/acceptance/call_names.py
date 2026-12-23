"""The name of the call that a refusal of a call shows, read from the case's text (mac-haiku).

The interpreter says only that a call names nothing it can run (CALL_WORDS). The case shows which calls name nothing in the program: the kernel's files and
the case's file are the program, and a call names a method when some block of the program ends with the call's names. A C function (`c.name(`) names no
block. The refused call is named as the first call of the entry's text that names nothing in the program; the other such calls follow in brackets. When the
entry's text shows none, the first of the case's file is named. The text is read, not the run's trace: a call in a branch the run does not take counts here.
"""
import re
from pathlib import Path

CALL_WORDS = "a call of what is not one method of the program is not interpreted yet"
HEADER_LINE = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
CALL_TOKEN = re.compile(r"(?<![\w.\\])((?:[A-Za-z_]\w*\.)?[A-Za-z_]\w*(?:\\[A-Za-z_]\w*)*)\(")
STRING = re.compile(r'"(?:\\.|[^"\\])*"')
NOT_CALLS = {"sizeof", "length"}


def blocks_of(lines):
    """Each block of an LMX text: its path of names from the top, and the line where its body ends (the first line not indented under its header)."""
    found, stack = [], []
    for number, line in enumerate(lines):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        while stack and indent <= stack[-1][0]:
            stack.pop()[2]["end"] = number
        match = HEADER_LINE.match(line)
        if match:
            block = {"path": tuple(name for _, name, _ in stack) + (match.group(2),), "start": number, "end": len(lines)}
            found.append(block)
            stack.append((indent, match.group(2), block))
    return found


def suffixes(paths):
    """Every tail of every path: a call with the names of a tail names a block of the program."""
    out = set()
    for path in paths:
        for at in range(len(path)):
            out.add(path[at:])
    return out


def calls_in(lines, start, end):
    """The calls written in lines[start:end], in order: (line number, the token as written, its names or None for a C function)."""
    calls = []
    for number in range(start, end):
        text = lines[number]
        if text.lstrip().startswith("#"):
            continue
        for match in CALL_TOKEN.finditer(re.sub(r"#.*$", "", STRING.sub('""', text))):
            token = match.group(1)
            if token in NOT_CALLS:
                continue
            calls.append((number, token, None if token.startswith("c.") else tuple(token.split("\\"))))
    return calls


def name_calls(rows, results, root, kernel_dir):
    """Renames the refusals of a call in `results` (case -> (outcome, words)) to the call the case shows; other words are left as they are."""
    kernel_paths = []
    for path in sorted(kernel_dir.glob("*.lm2")):
        kernel_paths += [block["path"] for block in blocks_of(path.read_text(encoding="utf-8").splitlines())]
    kernel_known = suffixes(kernel_paths)
    for row in rows:
        outcome, words = results[row["case"]]
        if outcome != "note" or words != CALL_WORDS:
            continue
        lines = (root / Path("lmx-dev/kernel-3/tests") / row["file"]).read_text(encoding="utf-8").splitlines()
        blocks = blocks_of(lines)
        known = kernel_known | suffixes(block["path"] for block in blocks)
        wanted = tuple(row["entry"].split("\\"))
        entry = next((block for block in blocks if block["path"] == wanted), None)
        if entry is None:
            entry = next((block for block in blocks if block["path"][-len(wanted):] == wanted), None)

        def unnamed(calls):
            names = []
            for _, token, call in calls:
                if (call is None or call not in known) and token not in names:
                    names.append(token)
            return names
        names = unnamed(calls_in(lines, entry["start"], entry["end"])) if entry else []
        if not names:
            names = unnamed(calls_in(lines, 0, len(lines)))
        if names:
            extra = f" (also: {', '.join(names[1:])})" if len(names) > 1 else ""
            results[row["case"]] = (outcome, f"{CALL_WORDS}: {names[0]}{extra}")
