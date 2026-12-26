# finder's rows by line number: rule, date, file, book quote and the anchor above the quoted line (kept only if the Russian page has it). usage: rows.py N...
import re, sys, pathlib
L = pathlib.Path("dev/k3-work/finder/JOURNAL-DECISIONS-NEW.tsv").read_text(encoding="utf-8").split("\n")
for n in map(int, sys.argv[1:]):
    c = L[n - 1].split("\t")
    where = c[6] if len(c) > 6 else ""
    m = re.search(r"(html/[\w./-]+?)\.en\.md:(\d+)", where)
    link = "?"
    if m:
        en = pathlib.Path(m.group(1) + ".en.md").read_text(encoding="utf-8").split("\n")
        ru = pathlib.Path(m.group(1) + ".ru.md").read_text(encoding="utf-8")
        for i in range(min(int(m.group(2)), len(en)) - 1, -1, -1):
            a = re.search(r'<a id="([^"]+)"', en[i])
            if a and ('id="%s"' % a.group(1)) in ru: link = "../%s.ru.md#%s" % (m.group(1), a.group(1)); break
    print("%d %s %s\n  R %s\n  L %s\n  Q %s" % (n, c[2], c[0][:70], c[4][:420], link, where[where.find("\""):][:260]))
