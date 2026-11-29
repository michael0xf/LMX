"""Adds the frees of the per-file and per-scan buffers to the port parts. Every old text must occur exactly once;
nothing is written unless every edit applies. Run inside the port folder (plain Python, no sandbox needed)."""
from pathlib import Path

PARTS = Path(__file__).resolve().parent / "parts"

EDITS = {
    "10_scan.lm2": [
        ("    if: cps = 0 || boff = 0 || clean = 0 || pst = 0 || cols = 0 || fence = 0\n        return: 0U\n    ---\n",
         "    if: cps = 0 || boff = 0 || clean = 0 || pst = 0 || cols = 0 || fence = 0\n"
         "        c.free(cps)\n        c.free(boff)\n        c.free(clean)\n        c.free(pst)\n        c.free(cols)\n        c.free(fence)\n"
         "        return: 0U\n    ---\n"),
        ("    return: nrows\nend: p10_scan\n",
         "    c.free(cps)\n    c.free(boff)\n    c.free(clean)\n    c.free(pst)\n    c.free(cols)\n    c.free(fence)\n"
         "    return: nrows\nend: p10_scan\n"),
    ],
    "11_norm.lm2": [
        ("        outn[0] := n\n        return: 1\n",
         "        outn[0] := n\n        c.free(ri)\n        c.free(rs)\n        c.free(removed)\n        c.free(reason)\n        return: 1\n"),
        ("    out[0] := ob\n    outn[0] := ol\n    proj[0] := 1\n    return: 0\nend: p10_norm_text\n",
         "    c.free(pa)\n    c.free(pbz)\n    c.free(ri2)\n    c.free(rs2)\n    c.free(w2)\n    c.free(ri)\n    c.free(rs)\n"
         "    c.free(removed)\n    c.free(reason)\n"
         "    out[0] := ob\n    outn[0] := ol\n    proj[0] := 1\n    return: 0\nend: p10_norm_text\n"),
    ],
    "12_md.lm2": [
        ("            p10_put_strs(tp, tpl, tpc, 8U, wl, nwl)\n            if: uproj = 0\n",
         "            p10_put_strs(tp, tpl, tpc, 8U, wl, nwl)\n"
         "            c.free(rl)\n            c.free(rc)\n            c.free(rr)\n            c.free(wl)\n"
         "            if: rev != body\n                c.free(rev)\n            ---\n"
         "            c.free(body)\n"
         "            if: uproj = 0\n"),
    ],
    "13_sha.lm2": [
        ("    hex[64] := 0\n    return: hex\nend: p10_sha256\n",
         "    hex[64] := 0\n    c.free(m)\n    c.free(kk)\n    c.free(hh)\n    c.free(w)\n    return: hex\nend: p10_sha256\n"),
    ],
    "22_main.lm2": [
        ("            int@: ri0 c.calloc(capr * 10U, 4U)\n            char@@: rs0 c.calloc(capr * 3U, c.sizeof(c.size_t))\n",
         ""),
        ("            p10_put_strs(@ tp, @ tpl, @ tpc, 8U, wl0, nwl0)\n            count := nrec0\n",
         "            p10_put_strs(@ tp, @ tpl, @ tpc, 8U, wl0, nwl0)\n"
         "            c.free(rl0)\n            c.free(rc0)\n            c.free(rr0)\n            c.free(wl0)\n"
         "            count := nrec0\n"),
        ("        if: count > 0U || nwarn > 0U\n"
         "            p10_put_entry(@ fb, @ fl, @ fc, display, is_md, ub, ubl, tr, trl, tp, tpl, early, proj, changed, sha_b, sha_a)\n"
         "        ---\n        f := f + 1U\n",
         "        if: count > 0U || nwarn > 0U\n"
         "            p10_put_entry(@ fb, @ fl, @ fc, display, is_md, ub, ubl, tr, trl, tp, tpl, early, proj, changed, sha_b, sha_a)\n"
         "        ---\n"
         "        c.free(tr)\n        c.free(tp)\n        c.free(ub)\n"
         "        if: outbuf != buf\n            c.free(outbuf)\n        ---\n"
         "        c.free(buf)\n"
         "        if: changed != 0\n            c.free(sha_b)\n            c.free(sha_a)\n        ---\n"
         "        f := f + 1U\n"),
    ],
}

plan = {}
for name, pairs in EDITS.items():
    p = PARTS / name
    text = p.read_text(encoding="utf-8")
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            raise SystemExit(f"{name}: expected 1 match, found {n}: {old[:60]!r}")
        text = text.replace(old, new)
    plan[name] = text

for name, text in plan.items():
    (PARTS / name).write_text(text, encoding="utf-8", newline="\n")
print("applied", sum(len(v) for v in EDITS.values()), "edits to", len(EDITS), "parts")
