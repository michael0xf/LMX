# Conversion of the literal dotted member emissions of the L2->L1 generator to the address form (coder, 2026-11-27).
# In the string literals of c.fprintf / c.fputs / c.snprintf / c.sprintf calls, a member of a record is reached
# through the record's address:
#   a READ  `BASE.member`    -> `(@ (BASE))\\member` (the arguments of BASE stay where they were);
#   a WRITE `BASE.member: v` -> one typed pointer made before the statement
#                               `mptr := lm_compiler_member_pointer("TYPE", "BASEFMT", number, ind)`
#                               `if: mptr < 0` / `return: X`, then `l2_t%d\\member: v` with mptr as the argument.
# BASE is a record name: an optional `%s` (the indentation), an identifier, an optional %d, an optional [..], or
# `%s` / `%s%s` alone (the name lives in a variable), followed by zero or more pointer members `\\x`.
# A line listed in POINTER_BASES names a POINTER by %s: there the member is `BASE\\member` without an address.
#   python -I convert_dotted.py OUT_DIR REPORT SOURCE...
# Nothing is written in place: converted files go to OUT_DIR under their own names; the report lists every changed
# line with its old and new literal. What the script cannot finish is marked MANUAL in the report.
import io
import os
import re
import sys

SPEC = re.compile(r"%[-+ #0]*[0-9]*(?:\.[0-9]+)?(?:hh|h|ll|l|z|j|t|L)?[diouxXeEfgGcsp%]")
ATOM = r"(?:%s%s|%s|(?:%s)?[A-Za-z_][A-Za-z_0-9]*(?:%d)?(?:\[[^\]\[]*\])?)"
TOKEN = re.compile(r"(?<![A-Za-z0-9_.@%])(" + ATOM + r"(?:\\\\[A-Za-z_][A-Za-z_0-9]*)*)\.([a-z_][a-z_0-9]*|%s)")
NOT_MEMBER = ("lm1", "lm2", "lm3", "lmx", "h", "c", "o", "exe", "txt", "log", "ps1", "py", "json", "md", "sha256",
              "tmp", "bak", "build", "frames", "sig", "org", "com")
TYPES = {        # line -> type word of the record named by %s (lines of l2_frontend_lower.lm2)
    2464: "LmxWalkValue", 6851: "LmxWalkPlace", 6918: "LmxWalkPlace", 7159: "LmxWalkPlace", 7162: "LmxWalkPlace",
    10322: "LmxWalkPlace", 10326: "LmxWalkPlace", 10330: "LmxWalkPlace", 10334: "LmxWalkPlace", 10338: "LmxWalkPlace",
    20735: "LmxWalkPlace", 22094: "LmxWalkPlace",
}
PREFIX_TYPES = [
    ("l2_wv", "LmxWalkValue"), ("l2_owv", "LmxWalkValue"), ("l2_cv", "LmxWalkValue"), ("l2_isv", "LmxWalkValue"),
    ("l2_scontext", "LmxWalkValue"), ("l2_actual_result", "LmxWalkValue"), ("l2_received", "LmxWalkValue"),
    ("l2_input_values", "LmxWalkValue"), ("l2_av", "LmxWalkValue"),
    ("l2_owp", "LmxWalkPlace"), ("l2_ocp", "LmxWalkPlace"), ("l2_dfp", "LmxWalkPlace"), ("l2_rcp", "LmxWalkPlace"),
    ("l2_own_address", "LmxWalkPlace"), ("l2_pad_span", "LmxExecutionRoots"), ("l2_gr_", "LmxExecutionRoots"),
]
CORE_TYPES = {}  # file name -> {line: type word}
POINTER_BASES = ()  # lines where a %s name is a pointer, not a record
CALL_RE = re.compile(r"c\.(fprintf|fputs|snprintf|sprintf)\(")
SIMPLE = re.compile(r"^(\s*)if: c\.fprintf\((.*)\) < 0\s*$")
STATEMENT = re.compile(r"^(if:|while:|return:|else:|---|continue\b|break\b)|^[^\s:=]+(?:\[[^\]]*\])? := |^(?:c\.|lm_compiler_|lmx_)[A-Za-z_0-9.]*\(")
HEAD = re.compile(r"^(fn|sub): ")
MASK = "\x00"


def mask(text):
    """Hide the escapes that hold letters (\\n, \\t, \\r, \\", \\'); the pointer member \\\\ stays visible."""
    out = []
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text) and text[i + 1] in "ntr\"'":
            out.append(MASK * 2)
            i += 2
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def close_paren(line, open_index):
    depth = 0
    i = open_index
    while i < len(line):
        ch = line[i]
        if ch == '"':
            i += 1
            while i < len(line) and line[i] != '"':
                if line[i] == "\\":
                    i += 1
                i += 1
            if i >= len(line):
                return -1
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def split_args(text):
    args = []
    depth = 0
    start = 0
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            i += 1
            while i < len(text) and text[i] != '"':
                if text[i] == "\\":
                    i += 1
                i += 1
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            args.append(text[start:i])
            start = i + 1
        i += 1
    args.append(text[start:])
    return args


def name_core(base):
    """The record name without pointer steps and without a leading indentation %s."""
    core = base.split("\\\\")[0]
    if core.startswith("%s") and core != "%s":
        core = core[2:]
    return core


def word_type(core):
    plain = core.split("%")[0]
    for prefix, word in PREFIX_TYPES:
        if plain == prefix:
            return word
    return None


class Converter:
    def __init__(self, lines, source, report):
        self.lines, self.source, self.report = lines, source, report
        self.inserts = {}   # line index -> lines placed before it
        self.changed = 0

    def note(self, index, text):
        self.report.write("%s:%d %s\n" % (os.path.basename(self.source), index + 1, text))

    def return_text(self, index):
        following = index + 1
        while following < len(self.lines) and not self.lines[following].strip():
            following += 1
        text = self.lines[following].strip()
        if not text.startswith("return: "):
            return None
        return text[len("return: "):].strip()

    def rebuild(self, content, masked, specs, varargs, tokens, pointers, index, cut):
        """Walk the literal left to right; returns [(content, args)], two parts when cut >= 0."""
        parts = []
        out = []
        new_args = []
        pos = 0
        ai = 0

        def copy(upto):
            nonlocal pos
            if cut >= 0 and pos < cut <= upto:
                copy_range(pos, cut)
                parts.append(("".join(out), list(new_args)))
                out.clear()
                del new_args[:]
                pos = cut
            copy_range(pos, upto)
            pos = upto

        def copy_range(a, b):
            nonlocal ai
            base = a
            for s in specs:
                if s.start() >= a and s.end() <= b:
                    out.append(content[base:s.start()])
                    out.append(s.group(0))
                    new_args.append(varargs[ai])
                    ai += 1
                    base = s.end()
            out.append(content[base:b])

        for m in tokens:
            copy(m.start())
            base, member = m.group(1), m.group(2)
            is_write = masked[m.end():m.end() + 1] == ":"
            inside = [s for s in specs if m.start() <= s.start() and s.end() <= m.end()]
            shared = pointers.get(name_core(base)) if "\\\\" not in base else None
            if not is_write:
                if shared is not None:
                    # a read of a record whose typed pointer this statement has made already
                    if len(inside) > 1:
                        out.append("%s")
                        new_args.extend(varargs[ai:ai + len(inside) - 1])
                        ai += len(inside) - 1
                    out.append("l2_t%d")
                    new_args.append(shared)
                    ai += 1
                    out.append("\\\\" + member)
                    pos = m.end()
                    continue
                out.append("(@ (")
                out.append(base)
                out.append("))\\\\")
                out.append(member)
                new_args.extend(varargs[ai:ai + len(inside)])
                ai += len(inside)
            else:
                var = shared
                if "\\\\" in base:
                    self.note(index, "MANUAL-CHAIN a write through a pointer member: " + base + "." + member)
                if inside:
                    last = inside[-1]
                    if len(inside) > 1:
                        # the leading %s is the indentation; the identifier of the record is replaced by the pointer
                        out.append("%s")
                        new_args.extend(varargs[ai:ai + len(inside) - 1])
                        ai += len(inside) - 1
                    out.append("l2_t%d")
                    new_args.append(var)
                    ai += 1
                else:
                    out.append("l2_t%d")
                    new_args.append(var)
                out.append("\\\\" + member)
            pos = m.end()
            if cut >= 0 and pos == cut:
                parts.append(("".join(out), new_args))
                out = []
                new_args = []
        copy(len(masked))
        parts.append(("".join(out), new_args))
        return parts

    def function_start(self, index):
        while index >= 0 and not HEAD.match(self.lines[index]):
            index -= 1
        return index

    def same_block(self, first, last, record, number):
        """Two statements of one block, with nothing between them that names the record's variables."""
        level = len(self.lines[first]) - len(self.lines[first].lstrip())
        words = set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", " ".join(e for e in (record, number) if e is not None and not e.startswith('"'))))
        for i in range(first + 1, last):
            text = self.lines[i]
            stripped = text.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if len(text) - len(text.lstrip()) <= level:
                return False
            if any(re.search(r"\b%s\b" % w, stripped) for w in words):
                return False
        return True

    def pointer_lines(self, key, match, specs, varargs, masked, indent, index):
        """The typed pointer of a written record: returns (variable, lines to insert before the statement)."""
        core = name_core(key)
        inside = [s for s in specs if match.start() <= s.start() and s.end() <= match.end()]
        order = [s.start() for s in specs]

        def arg(spec):
            return varargs[order.index(spec.start())]
        if core == "%s":
            record, number = arg(inside[-1]), "-1"
        elif core.endswith("%d"):
            record, number = '"' + core + '"', arg(inside[-1])
        elif re.match(r"^[A-Za-z_][A-Za-z_0-9]*\[%d\]$", core):
            record, number = '"' + core + '"', arg(inside[-1])
        else:
            record, number = '"' + core + '"', "-1"
        if key.startswith("%s%s"):
            ind = arg(inside[0])
        elif masked.startswith("%s"):
            ind = varargs[0]
        else:
            ind = '"' + re.match(r"^\s*", masked).group(0) + '"'
        word = TYPES.get(index + 1) or word_type(core)
        if word is None:
            self.note(index, "MANUAL-TYPE unknown type of " + core)
            word = "TYPE?"
        known = self.pointers.setdefault(self.function_start(index), [])
        identity = (record, number, word)
        for old in known:
            if old[0] == identity and self.same_block(old[2], index, record, number):
                self.note(index, "  pointer %s of this record already made in the function (line %d)" % (old[1], old[2] + 1))
                return old[1], ""
        var = "mptr" if not known else "mptr%d" % (len(known) + 1)
        known.append((identity, var, index))
        fail = self.return_text(index)
        if fail is None:
            fail = "1"
        text = "%s%s := lm_compiler_member_pointer(\"%s\", %s, %s, %s)\n%sif: %s < 0\n%s    return: %s\n"
        return var, text % (indent, var, word, record, number, ind, indent, var, indent, fail)

    def convert_line(self, index):
        line = self.lines[index].rstrip("\r")
        if line.lstrip().startswith("#"):
            return
        simple = SIMPLE.match(line)
        work = line
        touched = False
        for call in reversed(list(CALL_RE.finditer(line))):
            kind = call.group(1)
            open_index = call.end() - 1
            close_index = close_paren(work, open_index)
            if close_index < 0:
                continue
            args = split_args(work[open_index + 1:close_index])
            slot = {"fprintf": 1, "fputs": 0, "snprintf": 2, "sprintf": 1}[kind]
            if len(args) <= slot:
                continue
            literal = args[slot].strip()
            if len(literal) < 2 or literal[0] != '"' or not literal.endswith('"') or literal.endswith('\\"'):
                continue
            content = literal[1:-1]
            masked = mask(content)
            specs = [m for m in SPEC.finditer(masked) if m.group(0) != "%%"]
            varargs = [] if kind == "fputs" else [a.strip() for a in args[slot + 1:]]
            if len(specs) != len(varargs):
                self.note(index, "SKIP %s: %d specifiers, %d arguments | %s" % (kind, len(specs), len(varargs), content[:60]))
                continue
            tokens = []
            for m in TOKEN.finditer(masked):
                base, member = m.group(1), m.group(2)
                if name_core(base) == "c" or member in NOT_MEMBER:
                    continue
                line_break = masked.rfind(MASK + MASK, 0, m.start())
                line_start = 0 if line_break < 0 else line_break + 2
                if "#" in masked[line_start:m.start()] and '"' not in masked[line_start:m.start()]:
                    continue  # a comment line inside the emitted text
                if re.match(r"[a-z_][a-z_0-9]*\.[a-z_]", masked[m.end():m.end() + 4]):
                    self.note(index, "MANUAL-CHAIN three levels: " + masked[m.start():m.end() + 12])
                tokens.append(m)
            if not tokens:
                continue
            writes = [m for m in tokens if masked[m.end():m.end() + 1] == ":"]
            keys = []
            for m in writes:
                if name_core(m.group(1)) not in keys:
                    keys.append(name_core(m.group(1)))
            pointers = {}
            before = ""
            cut = -1
            if writes:
                self.note(index, "%s, %d write(s) to %s" % (kind, len(writes), ", ".join(keys)))
                first = writes[0]
                core = name_core(first.group(1))
                declared = re.search(r": " + re.escape(core) + MASK + MASK, masked[:first.start()])
                if kind != "fprintf":
                    self.note(index, "MANUAL-POINTER the write is not in an fprintf statement")
                    continue
                if declared and not (simple is not None and len(keys) == 1):
                    self.note(index, "MANUAL-SPLIT the written record is declared in the same literal")
                    continue
                if not declared and simple is None:
                    self.note(index, "MANUAL-POINTER the statement is not a simple fprintf")
                    continue
                if not declared and self.return_text(index) is None:
                    self.note(index, "MANUAL-POINTER no failure return follows the statement")
                    continue
                indent = re.match(r"^\s*", line).group(0)
                for key in keys:
                    match = next(m for m in writes if name_core(m.group(1)) == key)
                    pointers[key], text = self.pointer_lines(match.group(1), match, specs, varargs, masked, indent, index)
                    before += text
                if declared:
                    cut = masked[:first.start()].rfind(MASK + MASK) + 2
            parts = self.rebuild(content, masked, specs, varargs, tokens, pointers, index, cut)
            self.note(index, "  tokens: " + " ".join(("W:" if masked[m.end():m.end() + 1] == ":" else "r:") + m.group(0).replace(" ", "") for m in tokens))
            self.note(index, "  old: " + content[:240])
            for part in parts:
                self.note(index, "  new: " + part[0][:240])
            head = [a.strip() for a in args[:slot]]
            if cut >= 0:
                first_call = ", ".join(head + ['"' + parts[0][0] + '"'] + parts[0][1])
                middle = ") < 0\n" + simple.group(1) + "    return: " + self.return_text(index) + "\n" + before
                new_call = first_call + middle + simple.group(1) + "if: c.fprintf(" + ", ".join(head + ['"' + parts[1][0] + '"'] + parts[1][1])
            else:
                tail = [args[slot + 1].strip()] if kind == "fputs" else []
                new_call = ", ".join(head + ['"' + parts[0][0] + '"'] + parts[0][1] + tail)
                if writes:
                    self.inserts.setdefault(index, []).extend(before.split("\n")[:-1])
            work = work[:open_index + 1] + new_call + work[close_index:]
            touched = True
        if touched:
            self.lines[index] = work + ("\r" if self.lines[index].endswith("\r") else "")
            self.changed += 1

    def declare_locals(self):
        for index in sorted(self.inserts):
            start = index
            while start >= 0 and not HEAD.match(self.lines[start]):
                start -= 1
            names = [re.match(r"^\s*(mptr[0-9]*) :=", text).group(1) for text in self.inserts[index] if re.match(r"^\s*mptr[0-9]* :=", text)]
            if start < 0 or not names:
                continue
            body = start + 1
            while body < len(self.lines):
                stripped = self.lines[body].strip()
                if stripped and not stripped.startswith("#") and STATEMENT.match(stripped):
                    break
                body += 1
            seen = "".join(self.lines[start:body])
            add = ["    int: %s 0" % name for name in names if not re.search(r"\bint: %s " % name, seen)]
            self.extra.setdefault(body, []).extend(add)
        # the declarations go before the first statement of the function
        for body in sorted(self.extra):
            self.inserts[body] = self.extra[body] + self.inserts.get(body, [])


def main():
    out_dir, report_path = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    report = io.open(report_path, "w", encoding="utf-8", newline="\n")
    for source in sys.argv[3:]:
        text = io.open(source, encoding="utf-8", newline="").read()
        lines = text.split("\n")
        converter = Converter(lines, source, report)
        converter.extra = {}
        converter.pointers = {}
        for index in range(len(lines)):
            converter.convert_line(index)
        converter.declare_locals()
        result = []
        for index, line in enumerate(lines):
            if index in converter.inserts:
                result.extend(converter.inserts[index])
            result.append(line)
        io.open(os.path.join(out_dir, os.path.basename(source)), "w", encoding="utf-8", newline="").write("\n".join(result))
        print(os.path.basename(source), "changed lines", converter.changed)
    report.close()


if __name__ == "__main__":
    main()
