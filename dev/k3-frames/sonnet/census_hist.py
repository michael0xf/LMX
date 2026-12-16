"""census_hist.py RUN_OUTPUT [OUT.md]: the histogram of the refusal rules of the census of lower_draft (the output of LowerDraftCheck\\run): rule, count, share, and one example method (module path,
group, method, the word the refusal stands at). The first forty refusals of each rule are written as blocks `  refused:` (path, group, method, rule, word); the table of the rules ends the output."""
import re, sys, pathlib

def parse(path):
    text = pathlib.Path(path).read_bytes().decode("utf-8", "replace").replace("\r", "")
    lines = text.split("\n")
    summary = {}
    order = []
    lowered = refused = None
    owners = frames = None
    i = 0
    while i < len(lines):
        m = re.match(r"methods lowered: (\d+)", lines[i])
        if m: lowered = int(m.group(1))
        m = re.match(r"methods refused: (\d+)", lines[i])
        if m: refused = int(m.group(1))
        if lines[i] == "rule:" and i + 2 < len(lines):
            rule = lines[i + 1]
            m = re.match(r"\s+methods (\d+)", lines[i + 2])
            if m:
                summary[rule] = int(m.group(1)); order.append(rule)
        m = re.match(r"owners: (\d+)", lines[i])
        if m: owners = int(m.group(1))
        m = re.match(r"frames: (\d+)", lines[i])
        if m: frames = int(m.group(1))
        i += 1
    first_summary = next((k for k, l in enumerate(lines) if l.startswith("methods lowered:")), len(lines))
    blocks = []
    cur = None
    for l in lines[:first_summary]:
        if l == "  refused:":
            cur = []; blocks.append(cur)
        elif cur is not None:
            cur.append(l)
    examples = {}
    for b in blocks:
        k = next((k for k in range(2, len(b)) if b[k] in summary), None)
        if k is None:
            continue
        rule = b[k]
        if rule in examples:
            continue
        path = b[0]
        group = b[k - 2] if k - 2 >= 1 else "-"
        method = b[k - 1]
        word = b[k + 1] if k + 1 < len(b) and b[k + 1].strip() else "-"
        examples[rule] = (path, group, method, word)

    return summary, examples, lowered, refused, owners, frames


new = parse(sys.argv[1])
old = parse(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].endswith(".md") else None
summary, examples, lowered, refused, owners, frames = new
out = []
out.append("methods in the census: %s; lowered %s; refused %s; owners %s; frames %s" % (lowered + refused, lowered, refused, owners, frames))
if old:
    out.append("OLD census: methods %s; lowered %s; refused %s; owners %s; frames %s" % (old[2] + old[3], old[2], old[3], old[4], old[5]))
out.append("")
out.append("| # | rule | methods now | old | change | share of the refused | one example (module / group \\ method, at the word) |")
out.append("| ---: | --- | ---: | ---: | ---: | ---: | --- |")
rules = sorted(set(summary) | (set(old[0]) if old else set()), key=lambda r: -summary.get(r, 0))
for n, rule in enumerate(rules, 1):
    now = summary.get(rule, 0); was = old[0].get(rule, 0) if old else 0
    e = examples.get(rule)
    ex = "%s / %s \\ %s, at `%s`" % (e[0].replace("lmx-dev/kernel-3/", ""), e[1], e[2], e[3]) if e else "-"
    share = 100.0 * now / refused if refused else 0.0
    out.append("| %d | `%s` | %d | %s | %s | %.1f%% | %s |" % (n, rule, now, was if old else "-", ("%+d" % (now - was)) if old else "-", share, ex))
out.append("")
out.append("sum of the rules: %d (refused %s)" % (sum(summary.values()), refused))
result = "\n".join(out)
print(result)
outs = [a for a in sys.argv[2:] if a.endswith(".md")]
if outs:
    pathlib.Path(outs[0]).write_text(result + "\n", encoding="utf-8")
