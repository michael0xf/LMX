import csv, collections, re, sys
from pathlib import Path
csv.field_size_limit(10**8)
ROOT = Path(sys.argv[1]); OUT = Path(sys.argv[2])
def table(p):
    return list(csv.reader((ROOT / p).open(encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
old = table("dev/k3-work/mac-finder/JOURNAL-DECISIONS-OLD-3.tsv")[1:]
new = table("dev/k3-work/finder/JOURNAL-DECISIONS-NEW.tsv")[1:]
judged = table("dev/k3-work/speed/journal/judged.tsv")[1:]
SECTIONS = [("grammar", "Запись и парсер"), ("graph", "Граф и его построитель"), ("names", "Имена"), ("types", "Типы и преобразования"),
            ("pointers", "Указатели и Model"), ("control", "Управление: циклы, переходы, метки, `until` и `else`, `retry`, `yield`"),
            ("calls", "Вызовы и ресиверы"), ("composition", "Кадр и граф; `copy`, `merge`, `import`, `include`"),
            ("actors", "Акторы, Thread, Message"), ("native", "Нативный L2, интерпретатор, компиляция"),
            ("checks", "Проверки: `test`, `satisfies`, `required`"), ("numbers", "Числа"), ("sys", "Операции `sys`"),
            ("work", "Правила работы, которые остаются правилами")]
MONTH = {"11": "ноября", "12": "декабря"}
anchors = {}
def anchor_of(path, line):
    p = ROOT / path
    if not p.is_file():
        return None
    if path not in anchors:
        found = []
        for i, l in enumerate(p.read_text(encoding="utf-8").splitlines(), start=1):
            for m in re.finditer(r'<a id="([^"]+)"', l):
                found.append((i, m.group(1)))
        anchors[path] = found
    best = None
    for i, a in anchors[path]:
        if i <= line:
            best = a
        else:
            break
    return best
ru_ids = {}
def in_ru(path_ru, a):
    if path_ru not in ru_ids:
        p = ROOT / path_ru
        ru_ids[path_ru] = set(re.findall(r'<a id="([^"]+)"', p.read_text(encoding="utf-8"))) if p.is_file() else set()
    return a in ru_ids[path_ru]
NAMES = {"LMX_semantics": "Семантика", "LMX_grammar": "Грамматика", "LMX_semantics_guide": "Руководство по семантике", "LMX_language_guide": "Руководство по языку"}
def book_link(where):
    links = []
    for m in re.finditer(r'(html/[\w./-]+?)\.en\.md:(\d+)', where):
        path, line = m.group(1), int(m.group(2))
        a = anchor_of(path + ".en.md", line)
        ru = path + ".ru.md"
        name = NAMES.get(Path(path).name, Path(path).name)
        if a and in_ru(ru, a):
            link = f"[{name}](../{ru}#{a})"
        elif a:
            link = f"[{name}](../{path}.en.md#{a})"
        else:
            link = f"[{name}](../{ru}) (якорь не найден, строка {line} английской редакции)"
        if link not in links:
            links.append(link)
    for m in re.finditer(r'(lmx-dev/redesign/astra/[\w.-]+\.md):(\d+)', where):
        link = f"[правила редизайна]({'../' + m.group(1)}), строка {m.group(2)}"
        if link not in links:
            links.append(link)
    for m in re.finditer(r'\b(AGENTS\.md|AGENT_RULES\.md|READ\.ME)\b', where):
        link = f"[{m.group(1)}](../{m.group(1)})"
        if link not in links:
            links.append(link)
    return links
def date_ru(d):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', d)
    return f"{int(m.group(3))} {MONTH.get(m.group(2), m.group(2))} {m.group(1)} года" if m else d
over = {}
for r in judged:
    try:
        over[int(r[0])] = (r[2], r[3] if len(r) > 3 else "")
    except ValueError:
        pass
items = collections.defaultdict(list); used = collections.Counter(); amap = []; owed = []; stats = collections.Counter()
def add(file, date, subject, rule, fate, where, src):
    stats[fate] += 1
    if fate not in ("IN-BOOK", "IN-RULES"):
        if fate in ("NOT-IN-BOOK", "PENDING", "DIFFERS", "?"):
            owed.append((src, file, date, subject, rule))
        return
    base = re.sub(r'^q/', 'q-', file); base = re.sub(r'\.md$', '', base); base = re.sub(r'^\d{4}-\d{2}-\d{2}-?', '', base) or re.sub(r'\.md$', '', file)
    base = re.sub(r'[^a-z0-9-]+', '-', base.lower()).strip('-') or "entry"
    used[base] += 1
    slug = base if used[base] == 1 else f"{base}-{used[base]}"
    links = book_link(where)
    items[subject if subject in dict(SECTIONS) else "work"].append((date, slug, rule.strip(), links, file, where))
    amap.append((file, slug, fate))
for i, r in enumerate(old, start=2):
    r = r + [""] * (7 - len(r))
    fate, where = r[5], r[6]
    if i in over:
        f2, w2 = over[i]
        if f2 == "NO-DECISION":
            stats["NO-DECISION"] += 1; continue
        if f2 in ("IN-BOOK", "IN-RULES"):
            fate, where = f2, w2
        elif f2 == "PENDING":
            fate = "PENDING"
    add(r[0], r[2], r[3], r[4], fate, where, f"OLD-3:{i}")
for i, r in enumerate(new, start=2):
    r = r + [""] * (7 - len(r))
    add(r[0], r[2], r[3], r[4], r[5], r[6], f"NEW:{i}")
out = ["# Решения автора о языке и ядре", "",
       "Черновик `fable_pc`, 26 декабря 2026 года. Собран по таблицам записей журнала; действующие решения стоят по темам. Правило, которое уже записано в книге, приведено заголовком, датой и ссылкой на место в книге.", ""]
n = 0
for k, (key, title) in enumerate(SECTIONS, start=1):
    out += [f"## {k}. {title}", ""]
    for date, slug, rule, links, file, where in sorted(items.get(key, []), key=lambda x: (x[0], x[1])):
        n += 1
        out += [f'<a id="{slug}"></a>', f"### {rule}", "", f"**С какого дня.** {date_ru(date)}.", "**В книге.** " + ("; ".join(links) if links else "место не разобрано: " + where[:160]) + ".", ""]
    if not items.get(key):
        out += ["Пунктов из разобранных таблиц пока нет.", ""]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "draft.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
with (OUT / "map.tsv").open("w", encoding="utf-8", newline="\n") as f:
    f.write("journal file\tanchor\tfate\n")
    for row in amap:
        f.write("\t".join(row) + "\n")
with (OUT / "owed.tsv").open("w", encoding="utf-8", newline="\n") as f:
    f.write("source\tfile\tdate\tsubject\trule\n")
    for row in owed:
        f.write("\t".join(row) + "\n")
print("items:", n, "| by fate:", dict(stats), "| owed rows:", len(owed))
print("per section:", {key: len(items.get(key, [])) for key, _ in SECTIONS})
bad = sum(1 for v in items.values() for it in v if not it[3] or any("якорь не найден" in l for l in it[3]))
print("items without a resolved book anchor:", bad)
