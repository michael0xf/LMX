# Read-only extraction for OPUS-HAIKU-PW-COUNTER-ROWS-20261130-23.
# Writes dev/physical_write/haiku/COUNTER-ROWS.md from the stage programs, the verdict files and the interp.log files.
import re
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
ROWS = REPO / "dev/physical_write/opus/counter/lists/graph-rows-by-tag.tsv"
STAGE = REPO / "build2/opus-s2/stage-pwn01/tests/graph"
RECEIPTS = REPO / "build2/opus-s2/pwn01"
OUT = REPO / "dev/physical_write/haiku/COUNTER-ROWS.md"

LHS_RE = re.compile(r"^\s*([^\s:=]+)\s*:=\s*(.*?)\s*$")
NUM_RE = re.compile(r"^-?\d+([uUlL]|[uU][lL]{1,2})?$|^-?\d+\.\d+$")
TYPES = r"(?:int|double|char|long|unsigned|size_t|float|short)"
IDENT = r"[A-Za-z_][A-Za-z_0-9]*"


def is_comment(line):
    return line.lstrip().startswith("#")


def find_writes(lines):
    out = []
    for i, line in enumerate(lines, 1):
        if is_comment(line):
            continue
        m = LHS_RE.match(line)
        if not m:
            continue
        lhs, rhs = m.group(1), m.group(2)
        if "\\" in lhs or "[" in lhs:
            kind = "путь" if "\\" in lhs else "индекс"
            out.append((i, kind, lhs, rhs, line.rstrip()))
    return out


def last_field(lhs):
    seg = re.split(r"\\", lhs)[-1]
    return re.sub(r"\[.*$", "", seg) or lhs


def find_decls(lines, name):
    pats = [
        re.compile(rf"(?:{TYPES}|@\w*)\s*:\s*@?{re.escape(name)}\b"),
        re.compile(rf"@\s*:\s*{re.escape(name)}\b"),
        re.compile(rf"^\s*{re.escape(name)}\s*\("),
        re.compile(rf"^\s*{re.escape(name)}\s*:\s*$"),
    ]
    found = []
    for i, line in enumerate(lines, 1):
        if is_comment(line):
            continue
        if any(p.search(line) for p in pats):
            found.append((i, line.strip()))
    return found


def declared_kind(lines, name):
    for line in lines:
        if is_comment(line):
            continue
        if re.search(rf"\b{TYPES}\s*:\s*{re.escape(name)}\b", line):
            return "int"
    for line in lines:
        if is_comment(line):
            continue
        if re.search(rf"^\s*{re.escape(name)}\s*[\(:]", line) or re.search(rf"@\s*:\s*{re.escape(name)}\s*\(", line):
            return "record"
    for line in lines:
        if is_comment(line):
            continue
        m = re.search(rf"@\s*:\s*{re.escape(name)}\s+({IDENT})", line)
        if m:
            return f"reference:{m.group(1)}"
    return None


def classify(rhs, lines):
    v = rhs.strip()
    if v == "":
        return "пусто (reading)"
    if NUM_RE.match(v):
        return "число (number literal)"
    if v.startswith("@"):
        return "ссылка @x (reference)"
    if v.startswith("("):
        return "структура или группа ( … ) (Structure or group)"
    depth, top_ops = 0, False
    for ch in v:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif depth == 0 and ch in "+-*/%<>=&|!":
            top_ops = True
    if top_ops:
        return "выражение (expression)"
    m = re.match(rf"^({IDENT})\s*\(", v)
    if m:
        return f"вызов {m.group(1)}() (call)"
    if re.match(rf"^{IDENT}\[", v):
        return "индексное чтение (index read; вне списка, reading)"
    if re.match(rf"^{IDENT}(?:\\{IDENT})+\s*\(", v):
        return f"вызов по пути {v.split('(')[0].strip()}() (call by path)"
    if "\\" in v:
        return "путь чтения (path read; вне списка, reading)"
    if re.match(rf"^{IDENT}$", v):
        kind = declared_kind(lines, v)
        if kind == "int":
            return "int-имя (int name)"
        if kind == "record":
            return "имя записи или типа (name of a declared Structure)"
        if kind and kind.startswith("reference"):
            return "имя ссылки " + kind + " (reading)"
        return "имя, которое программа не объявляет (undeclared name, reading)"
    return "вне списка (reading): " + v[:60]


def pw_blocks(log_lines):
    hits = [i for i, l in enumerate(log_lines) if "PW-" in l]
    blocks = []
    for i in hits:
        a, b = max(0, i - 2), min(len(log_lines) - 1, i + 2)
        if blocks and a <= blocks[-1][1] + 1:
            blocks[-1][1] = max(blocks[-1][1], b)
            blocks[-1][2].append(i)
        else:
            blocks.append([a, b, [i]])
    return blocks


def render_block(log_lines, a, b, hits):
    out = ["```"]
    for j in range(a, b + 1):
        mark = ">" if j in hits else " "
        out.append(f"{mark}{j + 1:6d}: {log_lines[j][:150]}")
    out.append("```")
    return out


def main():
    tags = {}
    for line in ROWS.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row, t = line.split("\t", 1)
            tags[row] = t
    out = []
    out.append("# Факты строк счётчика физических записей (haiku, OPUS-HAIKU-PW-COUNTER-ROWS-20261130-23)")
    out.append("")
    out.append("Только чтение: программы из build2/opus-s2/stage-pwn01/tests/graph, вердикты и interp.log из")
    out.append("build2/opus-s2/pwn01/graph-partN. Суждения о виде правой части помечены (reading).")
    out.append("Скрипт: dev/physical_write/haiku/extract_counter_rows.py.")
    out.append("")
    for row, t in tags.items():
        out.append(f"## {row}")
        out.append("")
        out.append(f"- Теги: {t}")
        progs = [p for p in sorted(STAGE.glob(row + ".lm*")) if p.suffix in (".lm2", ".lm3")]
        if not progs:
            out.append("- Программа: не найдена в build2/opus-s2/stage-pwn01/tests/graph")
            out.append("")
            continue
        prog = progs[0]
        lines = prog.read_text(encoding="utf-8").split("\n")
        rel = prog.relative_to(REPO).as_posix()
        out.append(f"- Программа: {rel} ({len(lines)} строк)")
        writes = find_writes(lines)
        if not writes:
            out.append("- Явных записей по пути или индексу не найдено (проверено: строки вида LHS := ...")
            out.append("  с обратной косой или квадратной скобкой в левой части, без строк-комментариев).")
        else:
            out.append(f"- Явные записи по пути и индексу: {len(writes)}")
            for (i, kind, lhs, rhs, text) in writes:
                out.append(f"  - строка {i} ({kind}): `{text.strip()}`")
                fld = last_field(lhs)
                decls = find_decls(lines, fld)
                if decls:
                    for (di, dtext) in decls[:4]:
                        out.append(f"    - объявление {fld}: строка {di}: `{dtext[:110]}`")
                    if len(decls) > 4:
                        out.append(f"    - объявлений {fld} всего {len(decls)}; показаны первые четыре")
                else:
                    out.append(f"    - объявление {fld}: не найдено в программе (reading)")
                out.append(f"    - правая часть: `{rhs[:110]}`; вид: {classify(rhs, lines)}")
        vpath = sorted(RECEIPTS.glob(f"graph-part*/graph-rows/{row}.verdict"))
        if vpath:
            v = vpath[0].read_text(encoding="utf-8").splitlines()[0]
            out.append(f"- Вердикт ({vpath[0].parent.parent.name}/{vpath[0].name}): `{v}`")
        else:
            out.append("- Вердикт: файл не найден")
        logs = sorted(RECEIPTS.glob(f"graph-part*/graph-rows/{row}/interp.log"))
        if not logs:
            out.append("- interp.log: не найден")
            out.append("")
            continue
        log = logs[0]
        log_lines = log.read_text(encoding="utf-8", errors="replace").split("\n")
        pw_count = sum(1 for l in log_lines if "PW-" in l)
        out.append(f"- interp.log: {log.relative_to(REPO).as_posix()} ({len(log_lines)} строк), строк PW-: {pw_count}")
        tag_names = set(re.findall(r"PW-[A-Z0-9]+(?:-[A-Z0-9]+)*", t))
        log_names = set(re.findall(r"PW-[A-Z0-9]+(?:-[A-Z0-9]+)*", "\n".join(log_lines)))
        if tag_names <= log_names:
            cmp_note = "теги есть в логе"
        else:
            cmp_note = "в тегах, но не в логе: " + ", ".join(sorted(tag_names - log_names))
        extra = sorted(log_names - tag_names)
        cmp_note += "; в логе, но не в тегах: " + (", ".join(extra) if extra else "нет")
        out.append(f"- Теги против interp.log: {cmp_note}")
        if pw_count == 0:
            out.append("  - строк PW- нет")
        for a, b, hits in pw_blocks(log_lines):
            out.append(f"  - блок строк {a + 1}–{b + 1} (PW- на строках {', '.join(str(h + 1) for h in hits)}):")
            out.extend("    " + l for l in render_block(log_lines, a, b, hits))
        out.append("")
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("written", OUT, "lines", len(out))


if __name__ == "__main__":
    main()
