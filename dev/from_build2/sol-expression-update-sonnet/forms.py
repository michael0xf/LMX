"""P0 token summary and built record of each form in forms.txt."""
import re
from pathlib import Path

ns = {"__name__": "p"}
exec(compile(Path(__file__).with_name("probe.py").read_text(encoding="utf-8"), "probe.py", "exec"), ns)
run, HERE, posix = ns["run"], ns["HERE"], ns["posix"]
for line in (HERE / "forms.txt").read_text(encoding="utf-8").splitlines():
    name, expr = line.split("\t")
    source = posix(HERE / ("f-%s.lm3" % name))
    phase, log = run("p0-" + name, ["p0", source, "nodes"])
    rows = log.splitlines()
    at = next((i for i, r in enumerate(rows) if ('head="Observed' + chr(92) + 'seen') in r), None)
    toks = []
    if at is not None:
        depth = len(rows[at]) - len(rows[at].lstrip())
        j = at + 1
        while j < len(rows) and len(rows[j]) - len(rows[j].lstrip()) > depth:
            r = rows[j]
            span = re.search(r"@(\d+)\+(\d+)", r)
            m = re.match(r'\s*atom "(.*?)"', r)
            h = re.match(r'\s*frame head="(.*?)"', r)
            tag = m.group(1) if m else ("F(%s)" % h.group(1) if h else "S")
            if span:
                tag += "@%s+%s" % span.groups()
            toks.append("." * ((len(r) - len(r.lstrip()) - depth - 2) // 2) + tag)
            j += 1
    phase2, log2 = run("check-" + name, ["check", source])
    built = re.findall(r"^Case: .*$", log2, re.M)[:1]
    said = re.findall(r"^(?:graph: \d+:\d+: .*|P0 parse error .*)$", log + "\n" + log2, re.M)[:1]
    print("%-15s %-18s %-6s %s\n%34s%s" % (name, expr, phase2, " ".join(toks), "", (built or said or [""])[0]))
