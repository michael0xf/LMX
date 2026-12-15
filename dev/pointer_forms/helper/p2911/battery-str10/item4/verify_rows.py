"""battery-str10 item 4 -- decode the emitted word rows of p.lm1 and p.c and
check, per case and mode:
  (a) the row exists on both (p.lm1 and p.c);
  (b) the declared length N equals the decoded byte count of the literal;
  (c) the p.lm1 row decodes byte-equal to the p.c literal (the C literal
      carries the atom);
  (d) the atom decodes byte-equal to the str09 emitted atom (str09 printed
      the atom bytes raw in the L1 text, str10 prints escapes; the atom
      itself is the same).
AS-IS report, no fitting.  Request CODER-HELPER-CORPUS-MIGRATION-20261204-13.

    python3 -I verify_rows.py RUNS_DIR STR09_LOGS_DIR OUT_TSV OUT_TXT
"""
import os
import re
import sys

ROW = re.compile(r'lmx_graph_word\(([a-z0-9_]+), "((?:[^"\\]|\\.)*)", *(\d+)U\)')


def decode_c(s):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            if n == "n":
                out.append(10); i += 2; continue
            if n == "t":
                out.append(9); i += 2; continue
            if n == "r":
                out.append(13); i += 2; continue
            if n == '"':
                out.append(34); i += 2; continue
            if n == "\\":
                out.append(92); i += 2; continue
            if n == "0":
                m = re.match(r"[0-7]{1,3}", s[i + 1:])
                if m:
                    out.append(int(m.group(0), 8)); i += 1 + len(m.group(0)); continue
            if n == "x":
                m = re.match(r"[0-9a-fA-F]{1,2}", s[i + 2:])
                if m:
                    out.append(int(m.group(0), 16)); i += 2 + len(m.group(0)); continue
            out.append(ord(n)); i += 2; continue
        out += c.encode("utf-8")
        i += 1
    return bytes(out)


def rows_of(path):
    if not os.path.exists(path):
        return []
    text = open(path, "rb").read().decode("utf-8", "replace")
    return ROW.findall(text)


def main():
    runs, ref9, out_tsv, out_txt = sys.argv[1:5]
    t = open(out_tsv, "w", encoding="utf-8", newline="\n")
    h = open(out_txt, "w", encoding="utf-8", newline="\n")
    t.write("case\tmode\tdecl\tlm1-dec-bytes\tc-dec-bytes\tlen-ok\tlm1==c\tstr09-atom-equal\n")
    bad = 0
    for case in sorted(os.listdir(runs)):
        if not os.path.isdir(os.path.join(runs, case)):
            continue
        for mode in ("native", "forced"):
            d = os.path.join(runs, case, mode)
            lm1 = rows_of(os.path.join(d, "p.lm1"))
            pc = rows_of(os.path.join(d, "p.c"))
            nine = os.path.join(ref9, case, "native_p.lm1")
            r9 = rows_of(nine) if os.path.exists(nine) else []
            # the atom row = the LONGEST literal in the file (the probe word);
            # keyed by the gv variable name across p.lm1 / p.c / str09
            def longest(rs):
                return max(rs, key=lambda r: len(decode_c(r[1]))) if rs else None
            r1, rc_, r9v = longest(lm1), longest(pc), longest(r9)
            if not r1 or not rc_:
                t.write("%s\t%s\tNO-ROW\t\t\t\t\t%s\n" % (case, mode, "yes" if r9 else "n/a"))
                bad += 1
                continue
            (v1name, v1, n1), (vcname, vc, nc) = r1, rc_
            b1, bc = decode_c(v1), decode_c(vc)
            b9 = decode_c(r9v[1]) if r9v else None
            len_ok = (int(n1) == len(b1)) and (int(nc) == len(bc))
            eq = b1 == bc
            eq9 = ("yes" if b9 == b1 else "NO") if b9 is not None else "n/a"
            if not (len_ok and eq):
                bad += 1
            t.write("%s\t%s\t%sU\t%d\t%d\t%s\t%s\t%s\n" % (
                case, mode, n1, len(b1), len(bc), len_ok, eq, eq9))
            h.write("===== %s %s\n lm1 var=%s decl=%sU decoded=%d bytes %r\n c   var=%s decl=%sU decoded=%d bytes %r\n str09 native decoded=%r\n" % (
                case, mode, v1name, n1, len(b1), b1, vcname, nc, len(bc), bc, b9))
    t.close()
    h.close()
    print("rows checked; problems:", bad)


if __name__ == "__main__":
    main()
