# links_full.py (helper, 26 December 2026): the final pass over the references to LMX_blog/ in the living documents, by Opus's rules of
# 26 December (the link map gives anchors; without a target the link goes, and its pointer word with it; C by the map or the date stays;
# bare mentions are decided by hand). Writes decisions, the table and the copies into OUT. Read-only on the repository.
import csv, collections, pathlib, re, subprocess, json, sys, posixpath

ROOT = pathlib.Path(r"C:\Nyasha_Planet\LMX")
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(r"C:\Users\mtkra\AppData\Local\Temp\claude\s\205011052117\scratchpad\links-run2")
OUT.mkdir(parents=True, exist_ok=True)
TARGET_DOC = "docs/DECISIONS.md"

# --- the map -----------------------------------------------------------------
MAP = (ROOT / "dev/k3-work/speed/decisions/LINKMAP.md").read_text(encoding="utf-8").split("\n")
sec = None
merged, renamed, nolist, work = {}, {}, set(), collections.defaultdict(list)
for line in MAP:
    if line.startswith("## "):
        sec = line
        continue
    if not sec:
        continue
    if sec.startswith("## Слитые"):
        m = re.match(r"- `([^`]+)` → `([^`]+)`", line)
        if m: merged[m.group(1)] = m.group(2)
    elif sec.startswith("## Переименованные"):
        m = re.match(r"- `([^`]+)` → `([^`]+)`", line)
        if m: renamed[m.group(1)] = m.group(2)
    elif sec.startswith("## Без цели"):
        m = re.match(r"- `([^`]+)`", line)
        if m: nolist.add(m.group(1))
    elif sec.startswith("## Строки о правилах"):
        m = re.match(r"\| `([^`]+)` \| (.+) \|$", line)
        if m: work[m.group(1)].append(m.group(2).strip())
ANCHORS = set(re.findall(r'<a id="([^"]+)"></a>', (ROOT / "docs/DECISIONS.md").read_text(encoding="utf-8")))
TRACKED = subprocess.run(["git", "ls-files", "LMX_blog"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
EXISTING = {q.relative_to(ROOT / "LMX_blog").as_posix() for q in (ROOT / "LMX_blog").rglob("*.md")}


def work_target(row):
    """A work-table cell: ('anchors', [..]) | ('doc', name) | ('none', None)."""
    if row.startswith("без цели"):
        return ("none", None)
    if row in ("AGENT_RULES.md", "AGENTS.md"):
        return ("doc", row)
    if re.fullmatch(r"[\w./-]+\.md(#[\w-]+)?", row.strip()):
        return ("link", row.strip())
    anchors = re.findall(r"`([^`]+)`", row)
    return ("anchors", anchors) if anchors else ("none", None)


def entry_level(entry):
    key = entry[:-3] if entry.endswith(".md") else entry
    if key in renamed:
        return ("anchor", renamed[key], "renamed-entry")
    if entry in work:
        targets = {work_target(c)[0] + ":" + str(work_target(c)[1]) for c in work[entry]}
        if len(targets) == 1:
            kind, val = work_target(work[entry][0])
            if kind == "anchors":
                return ("anchor", val[0], "work") if len(val) == 1 else ("ambiguous", val, "work-several-anchors")
            return (kind, val, "work")
        return ("ambiguous", sorted(targets), "work-different-targets")
    if key in nolist:
        return ("none", None, "no-target")
    return ("absent", None, "")


def map_lookup(entry, frag):
    """-> (kind, value, note). kind: anchor | doc | none | ambiguous | absent.
    A fragment the map does not name does not take the anchor of its entry (one entry holds several topics);
    only the 'no target' and 'document' rows of the entry apply to it."""
    if frag:
        if frag in merged:
            return ("anchor", merged[frag], "merged")
        if frag in renamed:
            return ("anchor", renamed[frag], "renamed")
        if frag in nolist:
            return ("none", None, "no-target")
        r = entry_level(entry)
        if r[0] in ("anchor", "ambiguous"):
            return ("absent", None, "fragment not in the map")
        return r
    return entry_level(entry)


def norm_entry(raw):
    """The file name of a reference: cut at #, the first colon followed by a digit, trailing punctuation."""
    e = raw.split("#", 1)[0]
    m = re.search(r":[0-9]", e)
    if m:
        e = e[:m.start()]
    return e.rstrip(".,:;!?")


def cls(entry):
    if entry == "":
        return "folder"
    if entry.endswith("/"):
        return "folder" if (ROOT / "LMX_blog" / entry).is_dir() else "missing"
    if entry in EXISTING:
        return "exists"
    if not entry.endswith(".md") and any(x.startswith(entry) for x in EXISTING):
        return "partial"
    return "missing"


def rel_target(doc, target_path):
    base = posixpath.dirname(doc) or "."
    return posixpath.relpath(target_path, base)


POINTER = re.compile(r"журнал|ответ|вопрос|запис|книг|источник|порядок|место|уточнени|решени|дословн|здесь|тут|смотри|подробн|ссылк|см\.", re.I)
FILELIKE = re.compile(r"LMX_blog|\.md\b|\d{4}-\d{2}-\d{2}", re.I)
MD = re.compile(r"\[([^\]\n]*)\]\(([^)\n]*LMX_blog/[^)\n]*)\)")
TOKEN = re.compile(r"LMX_blog/([^\s`'\"<>()\[\]{}|,]*)")

DOCS = [l.strip() for l in (OUT.parent / "links-list.txt").read_text(encoding="utf-8").split("\n") if l.strip()] if (OUT.parent / "links-list.txt").exists() else []
if "LMX_blog/README.md" not in DOCS:
    DOCS.append("LMX_blog/README.md")
DOCS = sorted(set(DOCS) - {"work_plan.md"})


# the section of the map that names a target for each journal entry that live documents still link (opus, b5c7dd821)
JOURNAL_ROWS = {}
_in_journal = False
for _line in MAP:
    if _line.startswith("## "):
        _in_journal = _line.startswith("## Записи журнала")
        continue
    if _in_journal and _line.startswith("|") and not _line.startswith("| ---") and not _line.startswith("| запись"):
        _cols = [c.strip() for c in _line.strip().strip("|").split("|")]
        if len(_cols) < 2:
            continue
        _keys = re.findall(r"`([^`]+)`", _cols[0])
        if not _keys:
            continue
        JOURNAL_ROWS[_keys[0]] = [t for t in re.findall(r"`([^`]+)`", _cols[1]) if ".md" in t]
