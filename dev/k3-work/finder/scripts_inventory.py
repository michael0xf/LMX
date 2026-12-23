"""Inventory of the tracked scripts (finder, reading only).

Rows: every tracked .py .sh .mjs .js .ps1 .bat .cmd outside lmx-dev/old, steps, third_party, html/vendor, and dev/.
dev/ scripts are counted per folder (page), not as rows.
Fields: path, lines, purpose (first comment or docstring line, five words), starter (who names it),
needs (processes, files, network, browser, foreign libraries), last commit (short hash, date), alive.
"""
import os
import re
import subprocess
import sys
from collections import defaultdict, Counter

ROOT = r"C:\Nyasha_Planet\LMX"
OUT = os.path.join(ROOT, "dev", "k3-work", "finder")
EXT = (".py", ".sh", ".mjs", ".js", ".ps1", ".bat", ".cmd")
SKIP = ("lmx-dev/old/", "steps/", "third_party/", "html/vendor/")

os.chdir(ROOT)
tracked = subprocess.run(["git", "ls-files"], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
tracked = [t for t in tracked if t]
scripts = [t for t in tracked if t.endswith(EXT) and not t.startswith(SKIP)]
nondev = [s for s in scripts if not s.startswith("dev/")]
dev = [s for s in scripts if s.startswith("dev/")]

# last commit that touched each file (first occurrence in the newest-first log)
log = subprocess.run(["git", "log", "--name-only", "--format=@@%h %ad", "--date=short"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
last = {}
cur = None
for line in log.split("\n"):
    if line.startswith("@@"):
        cur = line[2:].split(" ", 1)
    elif line and cur:
        if line not in last:
            last[line] = (cur[0], cur[1])

# naming corpus: tracked text files outside old, third_party, vendor
corpus = {}
for t in tracked:
    if t.startswith(SKIP) or t.endswith((".gz", ".png", ".jpg", ".pdf", ".zip", ".exe", ".o", ".bin")):
        continue
    p = os.path.join(ROOT, t)
    try:
        if os.path.getsize(p) > 3_000_000:
            continue
        with open(p, "rb") as fh:
            b = fh.read()
        if b"\x00" in b[:2000]:
            continue
        corpus[t] = b.decode("utf-8", errors="replace")
    except OSError:
        pass

NONSTD = {"numpy", "requests", "yaml", "bs4", "playwright", "selenium", "pytest", "pandas", "matplotlib",
          "scipy", "websocket", "websockets", "aiohttp", "httpx", "mcp", "fastmcp", "PIL", "lxml", "toml"}
PROC = re.compile(r"subprocess|os\.system|Popen|os\.popen|\bcall\(|check_output|Start-Process|Invoke-Expression|\bcmd /c|\bbash -c|\bgcc\b|\bcc\b|\bmake\b|\bcmake\b|\btinycc\b|\bcompile\b")
NET = re.compile(r"socket|urllib|requests\.|http\.client|\bcurl\b|\bwget\b|Invoke-WebRequest|fetch\(|https?://|urlopen|\bssh\b|\bscp\b")
BROWSER = re.compile(r"playwright|selenium|chromium|chrome|webdriver|headless|puppeteer")
FILES = re.compile(r"open\(|Path\(|read_text|write_text|Get-Content|Set-Content|os\.remove|shutil|os\.makedirs|mkdir|\.read\(|fopen")
ENV = re.compile(r"os\.environ|getenv|\$env:|process\.env|%[A-Z_]+%")
WSL = re.compile(r"\bwsl\b|/opt/apps|/mnt/c")

def purpose(text):
    # docstring first line, else first comment line, else first non-empty line
    m = re.search(r'"""(.*?)"""', text, re.S)
    cand = None
    if m:
        for l in m.group(1).split("\n"):
            if l.strip():
                cand = l.strip()
                break
    if not cand:
        for l in text.split("\n"):
            s = l.strip()
            if s.startswith("#") and not s.startswith("#!") and len(s.strip("# ")) > 3:
                cand = s.lstrip("#").strip()
                break
            if s.startswith("//") or s.startswith("REM") or s.startswith("::"):
                cand = s.lstrip("/:REM ").strip()
                break
    if not cand:
        return "(no comment)"
    words = re.findall(r"[^\s]+", cand)
    return " ".join(words[:5])

def needs_of(path, text):
    out = []
    if PROC.search(text): out.append("processes")
    if NET.search(text): out.append("network")
    if BROWSER.search(text): out.append("browser")
    if FILES.search(text): out.append("files")
    if ENV.search(text): out.append("env")
    if WSL.search(text): out.append("WSL paths")
    if path.endswith(".py"):
        imps = set(re.findall(r"^\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", text, re.M))
        ns = sorted(i for i in imps if i in NONSTD)
        if ns: out.append("foreign: " + ",".join(ns))
    return "; ".join(out) if out else "none found"

def starter(path):
    base = os.path.basename(path)
    stem = os.path.splitext(base)[0]
    refs = defaultdict(list)
    pats = [re.escape(path), re.escape(base)]
    for other, text in corpus.items():
        if other == path:
            continue
        if any(p in text for p in pats):
            refs[other].append(1)
    if not refs:
        return "nobody found", []
    names = sorted(refs)
    kind = []
    for n in names:
        if n == "AGENTS.md" or n.endswith(("AGENTS.md", "AGENT_RULES.md", "USAGE.md", "README.md", "READ.ME")):
            kind.append("docs")
        elif n.startswith("tools/") or n.startswith("tests/") or n.endswith(("Makefile", "mcp.json")):
            kind.append("tool")
        elif n.endswith((".sh", ".py", ".ps1", ".bat", ".mjs", ".js", ".cmd")):
            kind.append("script")
        elif n.startswith("html/") or n.startswith("docs/"):
            kind.append("site/docs")
        else:
            kind.append("other")
    k = Counter(kind).most_common()
    return ", ".join(f"{a} x{b}" for a, b in k) + " (" + ", ".join(names[:3]) + ")", names

rows = []
for p in nondev:
    text = corpus.get(p, "")
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    st, names = starter(p)
    live_names = [n for n in names if n.startswith(("tools/", "tests/", "docs/", "html/", "steps/", "lmx-dev/kernel", "dev/k3-work/"))] + [n for n in names if n.endswith(("AGENTS.md", "README.md", "USAGE.md", "AGENT_RULES.md"))]
    h, d = last.get(p, ("-", "-"))
    alive = "alive: named by " + str(len(names)) + " living file(s)" if names else "left over? nothing living names it"
    rows.append([p, lines, purpose(text), st, needs_of(p, text), h, d, alive])

with open(os.path.join(OUT, "SCRIPTS-INVENTORY-20261223.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\t".join(["path", "lines", "what it does (5 words)", "started by", "needs", "last commit", "date", "alive"]) + "\n")
    for r in rows:
        fh.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")

# dev/ per folder
dev_by = defaultdict(list)
for p in dev:
    dev_by["/".join(p.split("/")[:2])].append(p)
dev_lines = []
for folder in sorted(dev_by, key=lambda f: -len(dev_by[f])):
    ps = dev_by[folder]
    tot = sum((corpus.get(p, "").count("\n")) for p in ps)
    dates = [last[p][1] for p in ps if p in last]
    newest = max(dates) if dates else "-"
    ext = Counter(os.path.splitext(p)[1] for p in ps)
    dev_lines.append((folder, len(ps), tot, newest, ", ".join(f"{e} {c}" for e, c in ext.most_common())))

with open(os.path.join(OUT, "SCRIPTS-INVENTORY-DEV-COUNTS.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\t".join(["folder", "scripts", "lines", "newest commit", "by extension"]) + "\n")
    for r in dev_lines:
        fh.write("\t".join(str(x) for x in r) + "\n")

print("nondev rows:", len(rows), "dev scripts:", len(dev), "dev folders:", len(dev_lines))
print("alive (named):", sum(1 for r in rows if r[7].startswith("alive")), "left over?:", sum(1 for r in rows if r[7].startswith("left")))
print("with no comment:", sum(1 for r in rows if r[2] == "(no comment)"))
