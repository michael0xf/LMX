"""classify.py CATALOG.tsv CALLEES.tsv OUT.tsv (haiku, 28 December 2026): the classes of the calls of Names\\arena_bytes_count\\intern.

The result of each call is followed in graph3p (git objects, read only). Its uses in the same method (up to 14 lines) are classed:
- compared (`name = 0`, `name != 0`, `name@ = 0`, `0 != name` ...): find;
- stored into a field, a cell or a state (`x\\field := name`, `state\\wanted := name`, `cell[i] := name`): intern;
- passed to a method: the method's class from CALLEES.tsv (callee, class, evidence), where it is listed; a method not listed:
  unclear, with its name;
- returned (`return: name`): unclear, the caller decides;
- a call with no bound name, inside another call: the class of that outer method; compared right after: find; returned: unclear.
A row is intern if any of its uses is intern; find if all uses are find; otherwise unclear, with the reason of its first unclear use.
The class the finder gave stays as finder_class. The two comment rows stay comments.
"""
import csv
import re
import sys

sys.path.insert(0, "C:/Nyasha_Planet/LMX/dev/k3-work/haiku/intern-places")
import context_uses as cu  # noqa: E402

CALLEE_ALL = re.compile(r"([A-Za-z_]\w*(?:\\[A-Za-z_]\w*)+)\(")
COMPARE_AFTER = r"@?\s*(?:!=|<=|>=|==|<|>|=)(?!=)"
COMPARE_BEFORE = r"(?<![:\w])(?:!=|<=|>=|=|<|>)\s*"


def load_callees(path):
    table = {}
    with open(path, encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row.get("callee") and row.get("class"):
                table[row["callee"]] = (row["class"].strip(), row.get("evidence", "").strip())
    return table


def enclosing_callee(text, pos):
    """The innermost callee whose parenthesis is open at pos (a column in text), or None."""
    best = None
    for m in CALLEE_ALL.finditer(text):
        open_at = m.end() - 1
        if open_at >= pos:
            continue
        depth, close = 0, None
        for i in range(open_at, len(text)):
            if text[i] == "(":
                depth += 1
            elif text[i] == ")":
                depth -= 1
                if depth == 0:
                    close = i
                    break
        if close is None or close > pos:
            best = m.group(1)
    return best


def class_of_callee(callee, callees, where):
    if callee in callees:
        cls, ev = callees[callee]
        return cls, f"{where} {callee}: {ev}"[:220]
    return "unclear", f"{where} {callee}: not in the callee table"


def mask_literals(line):
    """The line with the text of its double-quoted literals blanked (positions kept), so that a name inside a string is no use."""
    return re.sub(r'"(?:[^"\\]|\\.)*"', lambda m: '"' + " " * (len(m.group(0)) - 2) + '"', line)


def uses_in_line(line, name, callees):
    """Classes of every use of `name` on one line: a list of (class, reason). A rebinding `name := ...` counts the uses on its right."""
    line = mask_literals(line)
    s = line.strip()
    pat = re.compile(r"\b" + re.escape(name) + r"\b")
    body = line
    if re.match(r"\s*" + re.escape(name) + r"\s*:=", line):
        body = line[line.index(":=") + 2:]
        offset = line.index(":=") + 2
    else:
        offset = 0
    if s.startswith("#") or not pat.search(body):
        return []
    results = []
    if re.match(r"return:\s*" + re.escape(name) + r"\b", s):
        return [("unclear", "returned: the caller decides")]
    lhs = re.match(r"\s*([A-Za-z_][\w\\]*(?:\[[^\]]*\]|@)?)\s*:=", line)
    if lhs and re.search(r"[\\\[\]@.]", lhs.group(1)) and not re.match(r"\s*" + re.escape(name) + r"\s*:=", line):
        for m in pat.finditer(line):
            if m.start() > line.index(":=") and enclosing_callee(line, m.start()) is None:
                return [("intern", "stored into " + lhs.group(1) + " (a field or a record)")]
    store = re.search(r"([A-Za-z_][\w\\]*(?:\[[^\]]*\]|@)?)\s*:=\s*" + re.escape(name) + r"\b", body)
    if store and re.search(r"[\\\[\]@.]", store.group(1)):
        results.append(("intern", "stored into " + store.group(1)))
    for m in pat.finditer(body):
        at = m.start()
        before = body[max(0, at - 3):at]
        after = body[m.end():m.end() + 6]
        if re.match(r"@?\s*(?:!=|<=|>=|==|<|>|=)(?!=)", after) or re.search(r"(?<![:\w])(?:!=|<=|>=|=|<|>)\s*$", body[:at]):
            results.append(("find", "compared only"))
            continue
        if store and m.start() == store.start() + store.group(0).rfind(name):
            continue
        outer = enclosing_callee(body, at)
        if outer:
            results.append(class_of_callee(outer, callees, "passed to"))
        elif re.search(r"\blength\(\s*$", body[:at]):
            results.append(("find", "only its length is read"))
        else:
            results.append(("unclear", "use not recognised: " + s[:90]))
    return results


def row_class(row, callees):
    file, line = row["file"], int(row["line"])
    lines = cu.lines_of(file)
    text = lines[line - 1]
    pos = text.find("arena_bytes_count\\intern(")
    outer_now = enclosing_callee(text, pos) if pos >= 0 else None
    if outer_now:
        # the call is an argument of another call: the name goes there, and a variable that takes the outer result is not the name
        return class_of_callee(outer_now, callees, "passed in place to")
    name, found = cu.uses(file, line)
    if name is None:
        store = re.search(r"([A-Za-z_][\w\\]*(?:\[[^\]]*\]|@)?)\s*:=\s*Names\\arena_bytes_count\\intern\(", text)
        if store and re.search(r"[\\\[\]@.]", store.group(1)):
            return "intern", "stored into " + store.group(1) + " (a field of a state or a record)"
        pos = text.find("arena_bytes_count\\intern(")
        outer = enclosing_callee(text, pos) if pos >= 0 else None
        if outer:
            return class_of_callee(outer, callees, "passed in place to")
        close = text.find(")", pos) if pos >= 0 else -1
        tail = text[close + 1:close + 12] if close >= 0 else ""
        if re.match(r"\s*(?:!=|=|<|>)\s*0", tail) or re.search(COMPARE_BEFORE + r"0\b", text[max(0, pos - 12):pos]):
            return "find", "compared in place"
        if text.strip().startswith("return:"):
            return "unclear", "returned in place: the caller decides"
        return "unclear", "no bound name and no enclosing call found"
    classes = []
    for ln, _t, _c in found:
        classes.extend(uses_in_line(lines[ln - 1], name, callees))
    if not classes:
        return "unclear", f"bound to {name}; no later use in 14 lines"
    for cls, why in classes:
        if cls == "intern":
            return "intern", why
    for cls, why in classes:
        if cls == "text":
            return "text", why
    if all(cls == "find" for cls, _ in classes):
        return "find", classes[0][1]
    first = next(why for cls, why in classes if cls == "unclear")
    return "unclear", first


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t"))
    callees = load_callees(sys.argv[2])
    out_rows, counts = [], {}
    for row in rows:
        if row["class"] == "comment":
            new_class, reason = "comment", row["reason"]
        else:
            new_class, reason = row_class(row, callees)
        out_rows.append([row["file"], row["line"], row["method"], row["call"], row["result_use"], new_class, reason,
                         row["class"]])
        key = (row["file"], new_class)
        counts[key] = counts.get(key, 0) + 1
    with open(sys.argv[3], "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["file", "line", "method", "call", "result_use", "class", "reason", "finder_class"])
        writer.writerows(out_rows)
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
