# links_apply3.py (helper, 26 December 2026, third pass). Opus's rules of the afternoon: a reference word stays as text unless it is
# in brackets or after a dash; «там же» goes with its link; the subject words stay as text; the 2026-12-19 rule is in the book.
# Run: python links_apply3.py <absolute output folder that holds md_overrides3.json>
import json, difflib, sys
exec(open(r"C:\Users\mtkra\AppData\Local\Temp\claude\s\205011052117\scratchpad\links_full.py", encoding="utf-8").read())

EXCLUDE_LINE = {
    "to_finder.md": "`LMX_blog/` — уточнения автора по датам",
    "LMX_blog/README.md": "В датированных записях собраны",
    "READ.ME": "В `LMX_blog/` сохраняйте",
    "AGENTS.md": "Read and follow [the mandatory guide",
    "AGENT_RULES.md": "**Слова автора приводятся слово в слово",
}
OVERRIDES = json.loads((OUT / "md_overrides3.json").read_text(encoding="utf-8"))
USED = set()
# «там же» without a place goes together with its link (opus, 26 December)
MANUAL_AFTER = {
    ("design/strings-delimiters/DESIGN-STRINGS-DELIMITERS.md", 133): [("К23–К26 (там же).", "К23–К26.")],
    ("design/l1-to-l2/DESIGN-L1-TO-L2.md", 28): [("К32–К36 (там же).", "К32–К36.")],
    ("design/strings-delimiters/DESIGN-STRINGS-DELIMITERS.md", 154): [("(К26 — там же)", "(К26)")],
}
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


def rel_link(doc, target):
    path, _, frag = target.partition("#")
    return rel_target(doc, path) + ("#" + frag if frag else "")


def context(line, s, prev=""):
    """Is the reference inside brackets, or after a dash? A reference that opens its line is judged by the line before it."""
    before = line[:s]
    if before.strip() == "" and prev.strip():
        before = prev.rstrip() + " " + before
    return (before.count("(") - before.count(")")) > 0, before.rstrip().endswith("—")


def apply_override(doc, rec, ov):
    head = ov.split("|", 1)[0]
    extra = dict(p.split("=", 1) for p in ov.split("|")[1:])
    text = rec["text"]
    if head == "off":
        return ("off", None, "override")
    if head == "off-keep":
        return ("off-keep", text, "override: link goes, words stay")
    if head == "keep":
        return ("keep", None, "override")
    if head.startswith("anchor:"):
        anc = head.split(":", 1)[1]
        if anc not in ANCHORS:
            return ("flag-anchor-missing", None, anc)
        return ("anchor", "[%s](%s#%s)" % (extra.get("text", text), rel_target(doc, TARGET_DOC), anc), "override")
    if head.startswith("link:"):
        return ("anchor-book", "[%s](%s)" % (extra.get("text", text), rel_link(doc, head.split(":", 1)[1])), "override: anchor of the book")
    raise SystemExit("bad override: %r" % ov)


_ANCHOR_IDS = {}


def anchor_ok(path, frag):
    """Does the file named by path hold an anchor (an id) named frag? No fragment needs no anchor."""
    if not frag:
        return True
    if path not in _ANCHOR_IDS:
        f = ROOT / path
        _ANCHOR_IDS[path] = set(re.findall(r'id="([^"]+)"', f.read_text(encoding="utf-8", errors="replace"))) if f.exists() else None
    ids = _ANCHOR_IDS[path]
    return ids is not None and frag in ids


def journal_targets(raw, label):
    """The map's section for the journal entries that live documents still link; None where the section names no row."""
    entry = norm_entry(raw)
    frag = re.sub(r"[.,:;!?]+$", "", raw.partition("#")[2]) if "#" in raw else ""
    keys = []
    if re.fullmatch(r"К\d+", label or ""):
        keys.append("%s (%s)" % (entry, label))
    if frag:
        keys.append("%s#%s" % (entry, frag))
    keys.append(entry)
    for key in keys:
        if key in JOURNAL_ROWS:
            return JOURNAL_ROWS[key]
    return None


RESHENIE = {"запись": "решение", "журнал": "решение", "журнале": "решении", "журнала": "решения", "журналу": "решению", "журналом": "решением",
            "журналы": "решения", "журналов": "решений", "журналах": "решениях"}
PRAVILO = {"журнал": "правило"}


def case_word(text, pointer, mapping):
    """A pointer word, alone or as the head of its phrase (with a date or an author after it), takes the form of its case
    from the mapping; any other text stays as it is."""
    t = text.strip()
    if not pointer:
        return text
    head, sep, rest = t.partition(" ")
    if head.lower() not in mapping:
        return text
    word = mapping[head.lower()]
    word = word[0].upper() + word[1:] if head[:1].isupper() else word
    return word + (sep + rest if sep else "")


def shown(text, pointer, mapping):
    """The words a link shows once it goes to an anchor: a file name of the journal is «решение» and its date (opus's C rule),
    the English «the entry» is «the decision», anything else takes its case through case_word."""
    t = text.strip()
    if "LMX_blog/" in t:
        date = re.search(r"\d{4}-\d{2}-\d{2}", t)
        return mapping.get("журнал", "решение") + (" " + date.group(0) if date else "")
    if t.lower() == "the entry":
        return "the decision"
    return case_word(text, pointer, mapping)


def journal_decision(doc, rec, targets, note, tl, text):
    """The first target of the row (opus: a row with several targets names them all; the first is taken and listed)."""
    target = targets[0]
    path, _, frag = target.partition("#")
    if not anchor_ok(path, frag):
        return ("flag-anchor-missing", None, note + ": " + target)
    pointer = POINTER.search(tl) and len(tl.split()) <= 4
    if path == doc:
        return ("anchor-self", "[%s](#%s)" % (text, frag), note)
    if path == "docs/DECISIONS.md":
        return ("anchor", "[%s](%s)" % (shown(text, pointer, RESHENIE), rel_link(doc, target)), note)
    if path.startswith("html/"):
        return ("anchor-book", "[%s](%s)" % (shown(text, pointer, RESHENIE), rel_link(doc, target)), note)
    return ("anchor-doc", "[%s](%s)" % (shown(text, pointer, PRAVILO), rel_link(doc, target)), note)


def decide_md(doc, rec, key, brk, dash):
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
    copy = rec["target"].startswith("http")
    label = text.strip()
    jt = journal_targets(raw, label)
    if jt is not None:
        if not jt:
            kind, value, note = "none", None, "journal row: no target"
        else:
            kind, value, note = "journal", jt, "journal row" + ("" if len(jt) == 1 else ": %d targets, the first is taken" % len(jt))
    if kind == "journal":
        return journal_decision(doc, rec, value, note, tl, text)
    if kind == "anchor":
        if value not in ANCHORS:
            return ("flag-anchor-missing", None, note + ":" + str(value))
        newtext = "решение" if (POINTER.search(tl) and len(tl.split()) <= 4) else text
        return ("anchor", "[%s](%s#%s)" % (newtext, rel_target(doc, TARGET_DOC), value), note)
    if kind == "link":
        target = value
        if ".ru." in doc.rsplit("/", 1)[-1] and ".en." in target:
            target = target.replace(".en.", ".ru.")
        return ("anchor-book", "[%s](%s)" % (text, rel_link(doc, target)), "book: " + note)
    if kind == "doc":
        if value == doc:
            return ("off", None, "self-link")
        newtext = "правило" if (POINTER.search(tl) and len(tl.split()) <= 4) else text
        return ("doc", "[%s](%s)" % (newtext, rel_target(doc, value)), note)
    if kind == "ambiguous":
        # a record whose rows include «без цели» is taken as no target until speed's map names the rows (opus, 26 December)
        if isinstance(value, list) and any(str(t).startswith("none") for t in value):
            kind, note = "none", note + "; a row names no target: taken as no target"
        else:
            return ("flag-ambiguous", None, note + ":" + "; ".join(map(str, value)))
    if k in ("exists", "folder", "partial") and kind == "absent" and not copy:
        return ("keep", None, "not in the map: " + k)
    if tl == "":
        return ("flag-empty-text", None, note)
    reference = brk or dash
    if KLABEL.match(tl):
        return ("off-B", None, "label of an answer") if reference else ("off-A", text, "label of an answer, not in brackets: stays")
    if FILELIKE.search(text):
        return ("off-C", C_clean(text), note)
    if POINTER.search(tl) and len(tl.split()) <= 4:
        return ("off-B", None, note) if reference else ("off-A", text, "reference word not in brackets or after a dash: stays")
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


def remove_ref(line, s, e):
    """Takes a reference out with the dash before it, or with its separators."""
    before, after = line[:s], line[e:]
    if before.endswith(" — "):
        return before[:-3] + after
    return remove_with_seps(line, s, e)


def process_line(doc, lineno, line, prev=""):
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
        brk, dash = context(line, s, prev)
        key = "%s|%d|%d" % (doc, lineno, md_idx[idx])
        decision, new, note = decide_md(doc, rec, key, brk, dash)
        if decision in ("anchor", "anchor-book", "anchor-doc", "anchor-self", "doc", "off-keep", "off-A"):
            changed = changed[:s] + new + changed[e:]
        elif decision == "off-C":
            changed = remove_ref(changed, s, e) if new == "" else changed[:s] + new + changed[e:]
        elif decision in ("off", "off-B"):
            changed = remove_ref(changed, s, e)
        elif decision == "keep" or decision.startswith("flag"):
            pass
        else:
            raise SystemExit("unknown decision %s" % decision)
        if decision.startswith("flag"):
            flags.append((doc, lineno, decision, before[:200], note))
        entry = norm_entry(rec["raw"])
        table.append({"doc": doc, "line": lineno, "kind": "md", "class": cls(entry), "entry": entry,
                      "frag": rec["raw"].partition("#")[2], "text": rec["text"], "before": before, "decision": decision,
                      "after": (new or ""), "note": note})
    for old_m, new_m in MANUAL_AFTER.get((doc, lineno), []):
        assert changed.count(old_m) == 1, (doc, lineno, old_m)
        changed = changed.replace(old_m, new_m)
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
            changed, table, flags = process_line(doc, i, line, lines[i - 2] if i >= 2 else "")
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
    print("unused overrides:", sorted(set(OVERRIDES) - USED))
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
            to_anchor = sum(v for k, v in c.items() if k.startswith("anchor"))
            off = sum(v for k, v in c.items() if k.startswith("off"))
            kept = c["keep"] + c["bare-keep"]
            flagged = sum(v for k, v in c.items() if k.startswith("flag"))
            f.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % (doc, c["refs"], to_anchor, c["doc"], off, kept, flagged))
    tot = collections.Counter(r["decision"] for r in all_table)
    print("references:", len(all_table), dict(sorted(tot.items())))
    print("documents changed:", len(patch_parts), "flags:", len(all_flags), "documents in scope:", len(DOCS))


if __name__ == "__main__":
    main()
