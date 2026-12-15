#!/usr/bin/env python3
"""Render the pin tables (task -13): current pin vs the receipt-derived pin."""
import re

summary = open("/tmp/mig13-summary.tsv", encoding="utf-8").read().splitlines()[1:]
updates = []
keeps = []
for line in summary:
    f = line.split("\t")
    name, cls, answer, pin, fans = f[0], f[1], f[5], f[9], f[11]
    if not pin:
        continue
    obs = fans if (fans and fans not in ("", "-")) else answer
    m = re.match(r"run (\d+)$", obs)
    if m:
        want = "1 1 " + m.group(1)
    elif obs == "-":
        want = "0 1 0"
    elif obs.startswith("build "):
        want = "2 1 " + obs.split()[1]
    else:
        want = "?"
    if pin == want:
        keeps.append((name, pin))
    else:
        updates.append((name, pin, want))

with open("/tmp/mig13-pins.md", "w", encoding="utf-8", newline="\n") as h:
    h.write("### Pins needing the update (current -> receipt-derived)\n\n")
    h.write("| row | pin now | receipt-derived |\n| --- | --- | --- |\n")
    for n, p, w in updates:
        h.write("| %s | `%s` | `%s` |\n" % (n, p, w))
    h.write("\n### Rows whose pin already agrees (%d)\n\n" % len(keeps))
    h.write(", ".join("%s `%s`" % (n, p) for n, p in keeps) + "\n")
    h.write("\nupdates: %d; keeps: %d\n" % (len(updates), len(keeps)))
print("updates %d keeps %d" % (len(updates), len(keeps)))
