#!/usr/bin/env python3
"""Move the direct C library, atomic and stdio calls of the kernel draft behind the reusable LMX methods.

    wrappers.py ROOT [--apply]      ROOT holds kernel/ and tests/

Every call `c.NAME(actuals)` of the table below is rewritten on its token span, nested calls first, to the call of the
wrapper method with the actuals in the order of its DATA. The line is rebuilt from the original text between the tokens, so
spacing and comments outside the call are untouched. The wrapper bodies themselves (kernel/memory.lm2 and the portable
groups of kernel/platform.lm2) are not rewritten.
"""
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

repo = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4])
sys.path.insert(0, str(repo / "lmx-dev/bootstrap"))
sys.path.insert(0, str(repo / "docs/core_catalog/tools"))
sys.setrecursionlimit(100000)
from syntax import _ExpressionParser, lex, parse_source
from call_syntax import format_actuals

SKIP_FILES = {("kernel", "memory.lm2")}            # the wrapper bodies keep the door

SIMPLE = {
    "memcpy": "Memory\\destination_source_count\\copy",
    "memmove": "Memory\\destination_source_count\\move",
    "memset": "Memory\\destination_value_count\\fill",
    "memcmp": "Memory\\left_right_count\\compare",
    "strcmp": "Memory\\left_right\\compare",
    "strlen": "Memory\\text\\measure",
    "calloc": "Memory\\count_size\\allocate",
    "malloc": "Memory\\bytes\\allocate",
    "free": "Memory\\address\\free",
    "puts": "Platform\\text\\line",
    "exit": "Platform\\code\\exit",
    "getenv": "Platform\\name\\environment",
    "fopen": "Platform\\path_mode\\open",
    "fclose": "Platform\\stream\\close",
    "rewind": "Platform\\stream\\rewind",
}
ATOMIC = {"__atomic_load_n", "__atomic_store_n", "__atomic_exchange_n"}


def raw_spans(line, tokens):
    """(start, end) of every token in the raw line: a string or character token holds its decoded text, so its end is scanned."""
    spans = []
    for token in tokens:
        start = token.column - 1
        if token.kind in ("string", "char"):
            k = start
            if line[k] in "LuU":
                k += 1
            quote = line[k]
            k += 1
            while k < len(line) and line[k] != quote:
                k += 2 if line[k] == "\\" else 1
            end = k + 1
        else:
            end = start + len(token.text)
        spans.append((start, end))
    return spans


def split_actuals(tokens, lo, hi):
    """Read ordinary Expressions; legacy one-field Structures may unwrap."""
    parts, depth, start = [], 0, lo
    for k in range(lo, hi):
        text = tokens[k].text
        if text in ("(", "[", "{"):
            depth += 1
        elif text in (")", "]", "}"):
            depth -= 1
        elif depth == 0 and text == ";":
            parts.append((start, k))
            start = k + 1
    parts.append((start, hi))
    actuals = []
    for start, end in parts:
        parser = _ExpressionParser(tokens[start:end])
        fields = []
        while parser.peek() is not None:
            begin = parser.pos
            parser.expression()
            fields.append((start + begin, start + parser.pos))
            if parser.peek() is not None and parser.peek().text == ",":
                parser.take()
        if len(parts) > 1 and len(fields) != 1:
            raise ValueError("A multi-field semicolon Structure is not a list of C actuals")
        actuals.extend(fields)
    return actuals


class Rewriter:
    def __init__(self, fields_of):
        self.fields_of = fields_of          # field name -> set of layout type spellings
        self.stats = Counter()
        self.problems = []

    def family(self, place):
        last = place.replace("@", "").replace("(", "").replace(")", "").split("\\")[-1]
        types = self.fields_of.get(last)
        if types is None:
            if last == "world":
                return "cell"
            return None
        if types <= {"@int"}:
            return "flag"
        if types <= {"@size_t"}:
            return "counter"
        return "cell"

    def render(self, line, tokens, spans, lo, hi):
        """Text of tokens[lo:hi] with the table applied; every other character is copied from the raw line."""
        out = []
        i = lo
        previous_end = None
        while i < hi:
            start, end = spans[i]
            if previous_end is not None:
                out.append(line[previous_end:start])
            name = tokens[i].text[2:] if tokens[i].text.startswith("c.") else None
            if name and (name in SIMPLE or name in ATOMIC or name in ("fread", "fwrite", "fputs", "printf", "UINT_MAX")):
                replaced = self.call(line, tokens, spans, i, hi, name)
                if replaced is not None:
                    text, close = replaced
                    out.append(text)
                    previous_end = spans[close][1]
                    i = close + 1
                    continue
            out.append(line[start:end])
            previous_end = end
            i += 1
        return "".join(out)

    def call(self, line, tokens, spans, i, hi, name):
        if name == "UINT_MAX":
            self.stats[name] += 1
            return "Platform\\uint\\maximum()", i
        if i + 1 >= hi or tokens[i + 1].text != "(":
            return None
        depth, close = 0, None
        for k in range(i + 1, hi):
            if tokens[k].text == "(":
                depth += 1
            elif tokens[k].text == ")":
                depth -= 1
                if depth == 0:
                    close = k
                    break
        if close is None:
            self.problems.append((tokens[i].line, "unclosed call " + name))
            return None
        raw = spans
        parts = split_actuals(tokens, i + 2, close)
        actuals = [self.render(line, tokens, raw, a, b) for a, b in parts]
        self.stats[name] += 1
        if name in SIMPLE:
            return "%s(%s)" % (SIMPLE[name], format_actuals(actuals)), close
        if name in ATOMIC:
            place = "".join(tokens[k].text for k in range(parts[0][0], parts[0][1]))
            order = "".join(tokens[k].text for k in range(parts[-1][0], parts[-1][1]))
            family = self.family(place)
            if family is None:
                self.problems.append((tokens[i].line, "atomic place of unknown family: " + place))
                return None
            acquire = order == "c.__ATOMIC_ACQUIRE"
            release = order == "c.__ATOMIC_RELEASE"
            if name == "__atomic_load_n":
                method = {"flag": "flag", "counter": "counter", "cell": "cell"}[family] + "\\" + ("acquire" if acquire else "load")
                if family == "counter" and acquire:
                    self.problems.append((tokens[i].line, "acquire load of a counter"))
                return "Memory\\%s(%s)" % (method, actuals[0]), close
            if name == "__atomic_store_n":
                group = {"flag": "flag_value", "counter": "counter_value", "cell": "cell_value"}[family]
                if family == "counter" and release:
                    self.problems.append((tokens[i].line, "release store of a counter"))
                if family == "cell" and not release:
                    self.problems.append((tokens[i].line, "relaxed store of a cell"))
                return "Memory\\%s\\%s(%s)" % (group, "release" if release else "store", format_actuals(actuals[:2])), close
            if family != "flag" or not acquire:
                self.problems.append((tokens[i].line, "exchange outside the flag acquire form"))
                return None
            return "Memory\\flag_value_to_int\\exchange(%s)" % format_actuals(actuals[:2]), close
        if name == "fread":
            return "Platform\\stream_bytes_count\\read(%s)" % format_actuals([actuals[3], actuals[0], actuals[2]]), close
        if name == "fwrite":
            return "Platform\\stream_bytes_count\\write(%s)" % format_actuals([actuals[3], actuals[0], actuals[2]]), close
        if name == "fputs":
            return "Platform\\stream_text\\write(%s)" % format_actuals([actuals[1], actuals[0]]), close
        if name == "printf":
            self.problems.append((tokens[i].line, "printf is rewritten by hand"))
            return None
        return None


def main():
    tree = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    files = sorted(list((tree / "kernel").glob("*.lm2")) + list((tree / "tests").glob("*.lm2")))
    texts = {p: p.read_text(encoding="utf-8-sig") for p in files}
    fields_of = defaultdict(set)
    for st in parse_source(texts[tree / "kernel/layout.lm2"], "layout.lm2"):
        if st.tokens and st.tokens[0].text == "layout":
            for record in st.children:
                for field in record.children:
                    toks = [t.text for t in field.tokens]
                    if ":" in toks:
                        colon = toks.index(":")
                        fields_of[toks[colon + 1]].add("".join(toks[:colon]).replace("c.", ""))
    rewriter = Rewriter(fields_of)
    changed = {}
    selfcheck = 0
    for path, text in texts.items():
        if (path.parent.name, path.name) in SKIP_FILES:
            continue
        lines = text.split("\n")
        new_lines = list(lines)
        for index, line in enumerate(lines):
            if "c." not in line:
                continue
            try:
                tokens = lex(line, str(path))
            except Exception as error:
                rewriter.problems.append((path.name, index + 1, "lex: %s" % error))
                continue
            names = [t for t in tokens if t.text.startswith("c.")]
            if not names:
                continue
            spans = raw_spans(line, tokens)
            first, last = spans[0][0], spans[-1][1]
            try:
                identity = line[:first] + "".join(
                    (line[spans[k - 1][1]:spans[k][0]] if k else "") + line[spans[k][0]:spans[k][1]] for k in range(len(tokens))) + line[last:]
                if identity != line:
                    raise ValueError("the line is not reproduced from its tokens")
                rebuilt = line[:first] + rewriter.render(line, tokens, spans, 0, len(tokens)) + line[last:]
            except Exception as error:
                rewriter.problems.append((path.name, index + 1, "render: %s" % error))
                continue
            if rebuilt != line:
                new_lines[index] = rebuilt
        if new_lines != lines:
            changed[path] = "\n".join(new_lines)
    print("rewritten calls:", dict(rewriter.stats), "| files:", len(changed))
    for problem in rewriter.problems[:40]:
        print("PROBLEM", problem)
    if apply:
        for path, text in changed.items():
            path.write_bytes(text.encode("utf-8"))
        print("written:", len(changed))


if __name__ == "__main__":
    main()
