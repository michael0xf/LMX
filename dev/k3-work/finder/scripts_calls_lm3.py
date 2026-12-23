"""What each script outside dev/ calls, and which scripts do the same (finder, reading only).

Reads SCRIPTS-TO-LM3.tsv (the rows of the inventory, same paths) and the scripts themselves.
Writes SCRIPTS-TO-LM3-CALLS.tsv: path, lines, language, starter (from the inventory), programs called,
network, environment, browser, WSL paths, same-calls group, same-name group.
Heuristics: program names from literal command lists (python, shell line heads, PowerShell cmdlets),
network and environment by word. Run with the project venv, isolated: python -I.
"""
import os
import re
import subprocess
from collections import defaultdict

ROOT = r"C:\Nyasha_Planet\LMX"
OUT = os.path.join(ROOT, "dev", "k3-work", "finder")
rows = []
with open(os.path.join(OUT, "SCRIPTS-TO-LM3.tsv"), encoding="utf-8") as fh:
    header = fh.readline().rstrip("\n").split("\t")
    for line in fh:
        cells = line.rstrip("\n").split("\t")
        rows.append(dict(zip(header, cells)))

KNOWN = {"lmx", "lmx-dev", "sh", "bash", "python", "python3", "py", "tcc", "cc", "gcc", "clang", "make",
         "git", "wsl", "powershell", "pwsh", "cmd", "node", "npm", "npx", "curl", "sed", "awk", "grep",
         "timeout", "nohup", "ulimit", "free", "ps", "kill", "pgrep", "tasklist", "taskkill", "unzip", "tar",
         "sha256sum", "diff", "cp", "mv", "rm", "mkdir", "chmod", "find", "xargs", "sort", "wc", "tee", "env",
         "date", "uname", "nproc", "cat", "head", "tail", "time", "gh", "ssh", "scp", "sqlite3", "codex", "claude",
         "explorer", "start", "copy", "del", "move", "type", "mklink", "robocopy", "xcopy", "where", "tr", "cut"}
SH_KNOWN = KNOWN - {"start", "copy", "del", "move", "type", "where", "explorer", "mklink", "robocopy", "xcopy", "cmd", "claude", "codex", "env", "time", "date", "head", "tail", "cut", "tr", "sort", "copy"} | {"lmx"}
CMDLET = re.compile(r"\b(Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Expression|Get-Process|Stop-Process|"
                    r"Get-ChildItem|Get-Content|Set-Content|Remove-Item|Copy-Item|Move-Item|New-Item|Test-Path|"
                    r"Start-Sleep|Get-CimInstance|Get-ItemProperty|Set-ItemProperty|Stop-Service|Get-Service|wsl)\b", re.I)
NET = re.compile(r"socket|urllib|requests\.|http\.client|\bcurl\b|\bwget\b|Invoke-WebRequest|Invoke-RestMethod|fetch\(|"
                 r"https?://|urlopen|\bssh\b|\bscp\b|websocket|\bhttpx?\b|aiohttp|\bportpicker\b|\bbind\(|\blisten\(")
ENV = re.compile(r"os\.environ|os\.getenv|getenv\(|process\.env|\$env:|%[A-Z][A-Z_]+%|\$HOME|\$\{?[A-Z][A-Z_]+\}?")
BROWSER = re.compile(r"playwright|selenium|chromium|webdriver|puppeteer|msedge|chrome\.exe")
WSL = re.compile(r"\bwsl\b|/mnt/c|/opt/apps|\\\\wsl")
SUBPROC_LIST = re.compile(r"(?:run|Popen|call|check_output|check_call|spawn|execFile|exec|execSync|spawnSync)\(\s*\[?\s*[\"'`]([^\"'`]+)[\"'`]")
SYSTEM = re.compile(r"os\.system\(\s*[\"'`]([^\"'`\s]+)")
QUOTED_PROG = re.compile(r"[\[,(]\s*[\"']([A-Za-z0-9_.\-/\\:]+)[\"']")
SHELL_HEAD = re.compile(r"(?:^|&&|\|\||;|\||\$\(|`)\s*(?:sudo\s+)?([A-Za-z0-9_./\-]+)")
PS_AMP = re.compile(r"&\s*[\"']?([A-Za-z0-9_.\-/\\:$]+)[\"']?")
BAT_HEAD = re.compile(r"^\s*(?:@echo off\s*)?@?\s*([A-Za-z0-9_.\-]+)", re.M)


def base(name):
    name = name.replace("\\", "/").split("/")[-1].lower()
    return name[:-4] if name.endswith(".exe") else name


def programs(path, text, ext):
    found = set()
    if ext == ".py":
        for m in SYSTEM.finditer(text):
            found.add(base(m.group(1)))
        for m in re.finditer(r"(?:subprocess\.\w+|Popen|check_output|check_call|os\.spawn\w*)\(\s*\[([^\]]{0,400})\]", text):
            for q in re.finditer(r"[\"']([^\"']+)[\"']", m.group(1)):
                if base(q.group(1)) in KNOWN:
                    found.add(base(q.group(1)))
                    break
    elif ext in (".sh",):
        for line in text.split("\n"):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            for m in SHELL_HEAD.finditer(s):
                w = base(m.group(1))
                if w in SH_KNOWN:
                    found.add(w)
    elif ext in (".mjs", ".js"):
        for m in SUBPROC_LIST.finditer(text):
            found.add(base(m.group(1)))
    elif ext == ".ps1":
        for m in PS_AMP.finditer(text):
            w = base(m.group(1))
            if w in KNOWN or w.endswith(".exe"):
                found.add(w)
        for m in CMDLET.finditer(text):
            found.add(m.group(1).lower())
    elif ext in (".bat", ".cmd"):
        for m in BAT_HEAD.finditer(text):
            w = base(m.group(1))
            if w in {"python", "python3", "py", "node", "git", "lmx", "cmd", "powershell", "start", "copy", "type", "call", "mkdir", "del", "move", "wsl", "tcc", "cc", "gcc"}:
                found.add(w)
    return sorted(p for p in found if p and p not in ("", "."))


def stem(path):
    name = path.replace("\\", "/").split("/")[-1]
    name = name.rsplit(".", 1)[0].lower()
    return re.sub(r"[\d_\-]+", " ", name).strip()


records = []
for r in rows:
    path = r["path"]
    ext = os.path.splitext(path)[1].lower()
    full = os.path.join(ROOT, path)
    try:
        with open(full, "rb") as fh:
            raw = fh.read()
    except OSError:
        raw = b""
    text = raw.decode("utf-8", errors="replace")
    lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
    progs = programs(path, text, ext)
    net = sorted(set(m.group(0) for m in NET.finditer(text)))[:4]
    env = sorted(set(m.group(0) for m in ENV.finditer(text)))[:4]
    brow = sorted(set(m.group(0) for m in BROWSER.finditer(text)))[:3]
    wsl = bool(WSL.search(text))
    records.append(dict(path=path, lines=lines, lang=ext.lstrip("."), starter=r.get("started by", ""),
                        alive=r.get("alive", r.get("finder status", "")), progs=progs, net=net, env=env,
                        brow=brow, wsl=wsl, last=r.get("last commit", ""), date=r.get("date", ""),
                        stem=stem(path)))

by_calls = defaultdict(list)
for rec in records:
    if rec["progs"]:
        by_calls[(rec["lang"], tuple(rec["progs"]))].append(rec["path"])
by_stem = defaultdict(list)
for rec in records:
    by_stem[rec["stem"]].append(rec["path"])

out = os.path.join(OUT, "SCRIPTS-TO-LM3-CALLS.tsv")
cols = ["path", "lang", "lines", "starter", "alive", "last commit", "date", "programs called", "network",
        "environment", "browser", "WSL paths", "same calls (group size)", "same name pattern (group size)"]
with open(out, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\t".join(cols) + "\n")
    for rec in records:
        key = (rec["lang"], tuple(rec["progs"]))
        same_calls = len(by_calls.get(key, [])) if rec["progs"] else 0
        same_stem = len(by_stem[rec["stem"]])
        fh.write("\t".join([
            rec["path"], rec["lang"], str(rec["lines"]), rec["starter"][:160], rec["alive"][:60], rec["last"],
            rec["date"], ", ".join(rec["progs"]) or "none found", ", ".join(rec["net"]) or "none",
            ", ".join(rec["env"]) or "none", ", ".join(rec["brow"]) or "none",
            "yes" if rec["wsl"] else "no",
            f"{same_calls}" if same_calls else "-",
            f"{same_stem}" if same_stem > 1 else "-"]) + "\n")
print("rows", len(records), "file", out)
print("with programs", sum(1 for r in records if r["progs"]), "without", sum(1 for r in records if not r["progs"]))
print("calls groups (size>1):", sum(1 for k, v in by_calls.items() if len(v) > 1))
print("name groups (size>1):", sum(1 for k, v in by_stem.items() if len(v) > 1))
