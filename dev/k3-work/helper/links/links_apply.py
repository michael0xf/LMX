# links_apply.py (helper, 26 December 2026, second pass). Applies Opus's rules to every reference to LMX_blog/ in the scope.
# Sentence-level decisions are in links-run2/md_overrides.json (key "doc|line|index-of-the-link-in-the-line").
# Writes the copies, the patch, the table, the flags and the per-document summary into links-run2/.
import json, difflib
exec(open(r"C:\Users\mtkra\AppData\Local\Temp\claude\s\205011052117\scratchpad\links_full.py", encoding="utf-8").read())

EXCLUDE_LINE = {
    "to_finder.md": "`LMX_blog/` — уточнения автора по датам",
    "LMX_blog/README.md": "В датированных записях собраны",
    "READ.ME": "В `LMX_blog/` сохраняйте",
    "AGENTS.md": "Read and follow [the mandatory guide",
    "AGENT_RULES.md": "**Слова автора приводятся слово в слово",
}
OVERRIDES = json.loads((OUT / "md_overrides.json").read_text(encoding="utf-8"))
USED = set()
KLABEL = re.compile(r"^К\d+$")


def records(text):
    recs, covered = [], []
    for m in MD.finditer(text):
        tok = TOKEN.search(m.group(2))
        raw = tok.group(1) if tok else ""
        recs.append({"kind": "md", "s": m.start(), "e": m.end(), "text": m.group(1), "target": m.group(2), "raw": raw})
        covered.append((m.start(), m.end()))
    for m in TOKEN.finditer(text):
        if any(a <= m.start() < b for a, b in covered):
            continue
        recs.append({"kind": "bare", "s": m.start(), "e": m.end(), "text": "", "target": "", "raw": m.group(1)})
    recs.sort(key=lambda r: r["s"])
    return recs


def C_clean(text):
    t = re.sub(r"LMX_blog/\S*", "", text)
    t = re.sub(r"(?i)\bжурнал[а-яё]*\b", "", t)
    t = re.sub(r"\.md\b", "", t)
    return re.sub(r"\s+", " ", t).strip()


def apply_override(doc, rec, ov):
    head = ov.split("|", 1)[0]
    extra = dict(p.split("=", 1) for p in ov.split("|")[1:])
    text = rec["text"]
    if head in ("off", "off-dash"):
        return (head, None, "override")
    if head == "off-keep":
        return ("off-keep", text, "override")
    if head == "keep":
        return ("keep", None, "override")
    if head.startswith("anchor:"):
        anc = head.split(":", 1)[1]
        if anc not in ANCHORS:
            return ("flag-anchor-missing", None, anc)
        return ("anchor", "[%s](%s#%s)" % (extra.get("text", text), rel_target(doc, TARGET_DOC), anc), "override")
    if head.startswith("doc:"):
        target = head.split(":", 1)[1]
        if target == doc:
            return ("off", None, "override-self-link")
        return ("doc", "[%s](%s)" % (text, rel_target(doc, target)), "override")
    raise SystemExit("bad override: %r" % ov)


def decide_md(doc, rec, key):
    if key in OVERRIDES:
        USED.add(key)
        return apply_override(doc, rec, OVERRIDES[key])
    raw = rec["raw"]
    frag_part = raw.partition("#")[2]
    entry = norm_entry(raw)
    frag = re.sub(r"[.,:;!?]+$", "", frag_part) if frag_part else ""
    k = cls(entry)
    kind, value, note = map_lookup(entry, frag)
    text = rec["text"]
    tl = text.strip()
    if kind == "anchor":
        if value not in ANCHORS:
            return ("flag-anchor-missing", None, note + ":" + str(value))
        newtext = "решение" if (POINTER.search(tl) and len(tl.split()) <= 4) else text
        return ("anchor", "[%s](%s#%s)" % (newtext, rel_target(doc, TARGET_DOC), value), note)
    if kind == "doc":
        if value == doc:
            return ("off", None, "self-link")
        newtext = "правило" if (POINTER.search(tl) and len(tl.split()) <= 4) else text
        return ("doc", "[%s](%s)" % (newtext, rel_target(doc, value)), note)
    if kind == "ambiguous":
        return ("flag-ambiguous", None, note + ":" + "; ".join(map(str, value)))
    copy = rec["target"].startswith("http")
    if k in ("exists", "folder", "partial") and kind == "absent" and not copy:
        return ("keep", None, "not in the map: " + k)
    if tl == "":
        return ("flag-empty-text", None, note)
    if KLABEL.match(tl):
        return ("off-B", None, "label of an answer")
    if FILELIKE.search(text):
        return ("off-C", C_clean(text), note)
    if POINTER.search(tl) and len(tl.split()) <= 4:
        return ("off-B", None, note)
    return ("off-A", text, note)


def remove_with_seps(line, s, e):
    before, after = line[:s], line[e:]
    if before.endswith(". ") and after.startswith("."):
        return before[:-1] + after[1:]
    if before.endswith(" — ") and (after[:1] in ".,;:!?)" or after == ""):
        return before[:-3] + after
    if before.endswith("(") and after.startswith(")"):
        nb, na = before[:-1], after[1:]
        if nb.endswith(" ") and na[:1] in ".,;:!?":
            nb = nb[:-1]
        return nb + na
    m = re.match(r"(, |; )", after)
    if m:
        return before + after[m.end():]
    m2 = re.search(r"(, |; )$", before)
    if m2:
        return before[:m2.start()] + after
    if before.endswith(" ") and (after[:1] in ".,;:!?" or after.startswith(" ")):
        before = before[:-1]
    return before + after


def remove_dash(line, s, e):
    before, after = line[:s], line[e:]
    if before.endswith(" — "):
        before = before[:-3]
    return before + after


def process_line(doc, lineno, line):
    recs = records(line)
    table, flags, changed = [], [], line
    md_idx, n = {}, 0
    for i, rec in enumerate(recs):
        if rec["kind"] == "md":
            md_idx[i] = n
            n += 1
    for idx, rec in reversed(list(enumerate(recs))):
        s, e = rec["s"], rec["e"]
        before = line[s:e]
        if rec["kind"] == "bare":
            table.append({"doc": doc, "line": lineno, "kind": "bare", "class": cls(norm_entry(rec["raw"])), "entry": norm_entry(rec["raw"]),
                          "frag": "", "text": "", "before": before, "decision": "bare-keep", "after": "", "note": "bare mention kept"})
            continue
        key = "%s|%d|%d" % (doc, lineno, md_idx[idx])
        decision, new, note = decide_md(doc, rec, key)
        if decision in ("anchor", "doc", "off-keep", "off-A"):
            changed = changed[:s] + new + changed[e:]
        elif decision == "off-C":
            changed = remove_with_seps(changed, s, e) if new == "" else changed[:s] + new + changed[e:]
        elif decision in ("off", "off-B"):
            changed = remove_with_seps(changed, s, e)
        elif decision == "off-dash":
            changed = remove_dash(changed, s, e)
        elif decision in ("keep",) or decision.startswith("flag"):
            pass
        else:
            raise SystemExit("unknown decision %s" % decision)
        if decision.startswith("flag"):
            flags.append((doc, lineno, decision, before[:200], note))
        entry = norm_entry(rec["raw"])
        table.append({"doc": doc, "line": lineno, "kind": "md", "class": cls(entry), "entry": entry,
                      "frag": rec["raw"].partition("#")[2], "text": rec["text"], "before": before, "decision": decision,
                      "after": (new or ""), "note": note})
    return changed, table, flags


def join_punct(prev, cont):
    """A line that the change left with only punctuation, or starting with it, joins the line before it."""
    pv = prev.rstrip()
    if pv.endswith(","):
        pv = pv[:-1]
    if pv.endswith("—"):
        pv = pv[:-1].rstrip()
    return pv + cont.lstrip()


def main():
    all_table, all_flags = [], []
    copies = OUT / "copies"
    copies.mkdir(parents=True, exist_ok=True)
    patch_parts = []
    for doc in DOCS:
        raw = (ROOT / doc).read_bytes().decode("utf-8")
        lines = raw.split("\n")
        new_lines = []
        for i, line in enumerate(lines, 1):
            if doc in EXCLUDE_LINE and EXCLUDE_LINE[doc] in line:
                new_lines.append(line)
                continue
            if "LMX_blog/" not in line:
                new_lines.append(line)
                continue
            changed, table, flags = process_line(doc, i, line)
            for r in table:
                r["line_after"] = changed
            if changed != line and changed.strip() and changed.lstrip()[0] in ".,;:)" and new_lines and new_lines[-1].strip():
                new_lines[-1] = join_punct(new_lines[-1], changed)
            else:
                new_lines.append(changed)
            all_table.extend(table)
            all_flags.extend(flags)
        new_raw = "\n".join(new_lines)
        dest = copies / doc
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(new_raw.encode("utf-8"))
        if new_raw != raw:
            diff = difflib.unified_diff(raw.split("\n"), new_lines, fromfile="a/" + doc, tofile="b/" + doc, lineterm="")
            patch_parts.append("diff --git a/%s b/%s\n" % (doc, doc) + "\n".join(diff) + "\n")
    unused = sorted(set(OVERRIDES) - USED)
    print("unused overrides:", unused)
    (OUT / "links.patch").write_text("".join(patch_parts), encoding="utf-8", newline="\n")
    cols = ["doc", "line", "kind", "class", "entry", "frag", "text", "decision", "before", "after", "line_after", "note"]
    with open(OUT / "table.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for r in all_table:
            f.write("\t".join(str(r.get(c, "")).replace("\t", " ").replace("\n", " ") for c in cols) + "\n")
    with open(OUT / "flags.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("doc\tline\tdecision\tbefore\tnote\n")
        for fl in all_flags:
            f.write("\t".join(str(x).replace("\t", " ") for x in fl) + "\n")
    per = collections.OrderedDict()
    for r in all_table:
        d = per.setdefault(r["doc"], collections.Counter())
        d["refs"] += 1
        d[r["decision"]] += 1
    with open(OUT / "summary.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("doc\trefs\tto_anchor\tto_doc\ttaken_off\tkept\tflagged\n")
        for doc, c in per.items():
            off = sum(v for k, v in c.items() if k.startswith("off"))
            f.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % (doc, c["refs"], c["anchor"], c["doc"], off,
                                                    c["keep"] + c["bare-keep"], sum(v for k, v in c.items() if k.startswith("flag"))))
    tot = collections.Counter(r["decision"] for r in all_table)
    print("references:", len(all_table), dict(sorted(tot.items())))
    print("documents changed:", len(patch_parts), "flags:", len(all_flags), "documents in scope:", len(DOCS))


if __name__ == "__main__":
    main()
