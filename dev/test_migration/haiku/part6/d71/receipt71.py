import hashlib, sys
from pathlib import Path
sys.path.insert(0, ".")
import rec71
PART6 = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
def write(outname, title, names):
    dec = rec71.load()
    lines = [f"# Расписка Haiku: {title} (SONNET-HAIKU-TESTMIG-20261129-71)", "",
             "| строка | партия | база | попытка | значения | класс | маршрут / вопрос |", "| --- | --- | --- | --- | --- | --- | --- |"]
    cnt = {}
    for n in names:
        d = dec[n]
        cnt[d["class"]] = cnt.get(d["class"], 0) + 1
        lines.append(f"| {n} | {d['batch']} | {d['base']} | {d['attempt']} | {d['values']} | {d['class']} | {d['route']} |")
    lines += ["", "Классы: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())), "", "## Попытки (SHA-256)", ""]
    for n in names:
        p = PART6 / "attempts" / dec[n]["batch"] / n
        lines.append(f"- {hashlib.sha256(p.read_bytes()).hexdigest()}  part6/attempts/{dec[n]['batch']}/{n}")
    out = Path(outname)
    out.write_text(chr(10).join(lines) + chr(10), encoding="utf-8", newline=chr(10))
    b = out.read_bytes()
    print(out.name, "sha", hashlib.sha256(b).hexdigest(), "ctrl", sum(1 for c in b if c < 32 and c not in (9, 10)), cnt)
if __name__ == "__main__":
    write(sys.argv[1], sys.argv[2], sys.argv[3:])
