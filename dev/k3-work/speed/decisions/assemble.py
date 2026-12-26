# the whole draft in section order: the S*.md files, finder's items, fable_pc's four moves, the map of WORK rows and the link map. Writes WHOLE.md
import re, pathlib, collections
d = pathlib.Path("dev/k3-work/speed/decisions")
F = pathlib.Path("dev/k3-work/finder/JOURNAL-DECISIONS-NEW.tsv").read_text(encoding="utf-8").split("\n")
exec((d / "finder_items.py").read_text(encoding="utf-8"))
items, order, foot = {}, collections.defaultdict(list), {"gone": [], "merged": [], "renamed": []}
for n in range(1, 15):
    text = (d / ("S%02d.md" % n)).read_text(encoding="utf-8")
    body = re.split(r"(?m)^\*\*(?:Не идут в документ|Слиты|Переименованы)", text)[0]
    for block in re.split(r"(?m)^(?=<a id=)", body)[1:]:
        a = re.match(r'<a id="([^"]+)"', block).group(1)
        items[a] = block.rstrip() + "\n"; order[n].append(a)
    foot["merged"] += re.findall(r"`([^`]+)` → `([^`]+)`", "".join(re.findall(r"(?m)^\*\*Слиты.*$", text)))
    foot["renamed"] += re.findall(r"`([^`]+)` → `([^`]+)`", "".join(re.findall(r"(?m)^\*\*Переименованы.*$", text)))
    part = re.search(r"(?ms)^\*\*Не идут в документ:\*\*\n\n(.*?)\n\n", text + "\n\n")
    if part: foot["gone"] += re.findall(r"(?m)^- `([^`]+)` — (.*)$", part.group(1))
def link(row):
    c = F[row - 1].split("\t")
    if c[5] != "IN-BOOK": return "Нет."
    m = re.search(r"(html/[\w./-]+?)\.en\.md:(\d+)", c[6])
    if not m: return "Нет."
    en = pathlib.Path(m.group(1) + ".en.md").read_text(encoding="utf-8").split("\n")
    ru = pathlib.Path(m.group(1) + ".ru.md").read_text(encoding="utf-8")
    for i in range(min(int(m.group(2)), len(en)) - 1, -1, -1):
        a = re.search(r'<a id="([^"]+)"', en[i])
        if a and ('id="%s"' % a.group(1)) in ru:
            return "[%s](../%s.ru.md#%s)." % ("Семантика" if "semantics" in m.group(1) else "Грамматика", m.group(1), a.group(1))
    return "Нет."
MONTH = {"12": "декабря", "11": "ноября"}
def day(rows):
    ds = sorted({F[r - 1].split("\t")[2] for r in rows})
    by = collections.defaultdict(list)
    for x in ds: by[x[5:7]].append(str(int(x[8:])))
    return " и ".join("%s %s" % (", ".join(v), MONTH[k]) for k, v in by.items()) + " 2026 года"
added = collections.defaultdict(list)
for sec, a, title, rule, rows in ITEMS:
    assert a not in items, a
    links = []
    for r in rows:
        x = link(r)
        if x != "Нет." and x not in links: links.append(x)
    block = '<a id="%s"></a>\n### %s\n\n' % (a, title) + ("**Правило.** %s\n" % rule if rule else "")
    items[a] = block + "**С какого дня.** %s.\n**В книге.** %s\n" % (day(rows), " ".join(links) if links else "Нет.")
    added[sec].append(a)
# two rules that the WORK rows hold and no document of rules does
items["mix-anchor-is-a-character-number"] = """<a id="mix-anchor-is-a-character-number"></a>
### Метка Mix внутри строки хранит номер символа; точную привязку даст только сервис в своём Thread

**Правило.** Якоря никогда не бывают строгими: `sys.toLmx` печатает каноническую форму независимо от них, а копия с метками делается отдельным шагом. Таблицу «адрес — якорь» ведёт отдельный L3 Thread.
**С какого дня.** 8 декабря 2026 года.
**В книге.** Нет.
"""
order[1].append("mix-anchor-is-a-character-number")
items["review-principles"] = """<a id="only-the-stub-is-special"></a>
### Единственный особый модуль — системная заглушка executor; в обычной работе она не участвует

**Правило.** Её задачи — загрузка и выход. Выданный C вызывает прямым путём; проверку `running` транслятор ставит в код с некоторой частотой, а не в каждый вызов.
**С какого дня.** 7 декабря 2026 года.
**В книге.** Нет.
"""
order[9].append("review-principles")
# fable_pc's moves
EXPR = [a for a in order[8] if a in ("path-assignment-writes-the-target", "assignment-evaluates-checks-then-stores", "every-group-is-an-array", "adjacent-value-starts-an-expression", "binary-operation-is-separated", "precedence-as-in-c", "c-expressions-are-a-subset", "grouping-forms-are-equivalent")]
assert len(EXPR) == 8, EXPR
EXPR += ["two-sided-user-forms-group-left", "equality-is-a-single-sign"]
for n in (1, 8, 12):
    order[n] = [a for a in order[n] if a not in EXPR]
order[12].remove("conversion-table"); order[4].append("conversion-table")
# the doors stand once, in the native section, with both anchors
items["doors-to-other-languages"] = '<a id="doors-and-dotted-atoms"></a>\n' + items["doors-to-other-languages"].rstrip() + "\nТочка внутри имени не делает его путём: `c.sqrt` — один атом. О шаге через точку в пакет — [отдельный пункт](#dot-is-the-first-step-into-a-package).\n"
order[3].remove("doors-and-dotted-atoms"); del items["doors-and-dotted-atoms"]
items["no-order-beyond-c"] = items["no-order-beyond-c"].rstrip() + "\nО группировке и присваивании — [раздел «Выражения и присваивание»](#expressions).\n"
exec((d / "mends.py").read_text(encoding="utf-8"))
heads = [("Запись и парсер", 1, "grammar"), ("Выражения и присваивание", None, "expressions"), ("Граф и его построитель", 2, "graph"), ("Имена", 3, "names"),
         ("Типы и преобразования", 4, "types"), ("Указатели и Model", 5, "pointers"), ("Управление: циклы, переходы, метки, `until` и `else`, `retry`, `yield`", 6, "control"),
         ("Вызовы и ресиверы", 7, "calls"), ("Кадр и граф; `copy`, `merge`, `import`, `include`", 8, "composition"), ("Акторы, Thread, Message", 9, "actors"),
         ("Нативный L2, интерпретатор, компиляция", 10, "native"), ("Проверки: `test`, `satisfies`, `required`", 11, "checks"), ("Числа", 12, "numbers"),
         ("Операции `sys`", 13, "sys"), ("Правила работы, которые остаются правилами", 14, "work")]
out = ["# Решения автора о языке и ядре", "", "Первый полный черновик: разделы по темам. Правило, записанное в книге, приведено заголовком, датой и ссылкой на место в книге.", ""]
for i, (name, n, key) in enumerate(heads, 1):
    out += ['<a id="%s"></a>' % key if key == "expressions" else "", "## %d. %s" % (i, name), ""]
    ids = EXPR if key == "expressions" else order[n]
    for a in ids + added.get(key, []):
        out += [items[a]]
    if key == "names":
        out += ["О дверях `c.*` и `py.*` — [пункт в разделе о нативном L2](#doors-to-other-languages).", ""]
# WORK rows of both tables: where the rule stands
work = []
for path in ("dev/k3-work/mac-finder/JOURNAL-DECISIONS-OLD-3.tsv", "dev/k3-work/finder/JOURNAL-DECISIONS-NEW.tsv"):
    for line in pathlib.Path(path).read_text(encoding="utf-8").split("\n")[1:]:
        c = line.split("\t")
        if len(c) > 6 and c[5] == "WORK":
            m = re.search(r"(AGENTS\.md|AGENT_RULES\.md|READ\.ME)", c[6])
            work.append((c[0], c[4], m.group(1) if m else None, c[6]))
amap = ["# Карта ссылок", "", "## Строки о правилах работы (WORK)", "", "| запись | куда |", "| --- | --- |"]
left = []
for f, rule, doc, where in work:
    to = doc or ("пункт `mix-anchor-is-a-character-number`" if "mix-anchors" in f else "пункты `only-the-stub-is-special`, `mail-is-the-only-synchronisation`" if "review-principles" in f else "без цели: поручение или план своего дня")
    if f in ("2026-12-19-structure-assignment-is-group-assignment.md", "q/coder-self-answers-20261205.md") and doc: continue
    amap.append("| `%s` | %s |" % (f, to))
    if not doc: left.append((f, rule, where[:160]))
exec((d / "journal_links.py").read_text(encoding="utf-8"))
amap += ["", "## Записи журнала, на которые ссылаются живые документы", "", "| запись (`LMX_blog/…`) | куда |", "| --- | --- |"]
amap += ["| `%s` | %s |" % (e, "; ".join("`%s`" % x if x.startswith(("docs/", "html/", "AGENT")) else x for x in to)) for e, to in J]
amap += ["", "## Слитые записи и пункты", ""] + ["- `%s` → `%s`" % x for x in foot["merged"]]
amap += ["", "## Переименованные якоря", ""] + ["- `%s` → `%s`" % x for x in foot["renamed"]]
amap += ["", "## Строки finder, правило которых уже в пункте", ""] + ["- строка %d (`%s`) → `%s`" % (r, F[r - 1].split("\t")[0], a) for r, a in sorted(MAP.items())]
amap += ["", "## Без цели", ""] + ["- `%s` — %s" % x for x in foot["gone"]] + ["- строка %d — %s" % x for x in sorted(NO_TARGET.items())]
amap += ["", "## Записи q/ и девять последних строк speed", "", "- файлы `LMX_blog/q/` → `dev/k3-work/finder/Q-FILES-20261226.tsv`", "- строки 123, 127, 129, 150, 151, 152, 162, 169, 177 → `dev/k3-work/finder/speed-found-part5.tsv`: 123, 127, 162 — в книге; 129, 150, 169 — книга позже, пункта нет; 152 — не слова автора; 151, 177 — без пункта (названия отменённых видов оператора; `end:` покрыт пунктом `parser-does-not-wait-for-block-ends`)"]
amap += ["", "## Пункты, чья ссылка ведёт в верный раздел, но имя якоря о правиле не говорит", "", "`round-short-and-block-forms-are-interchangeable` (assignment-inside-expression), `number-of-axes-is-bounded` (lmx-link)"]
(d / "WHOLE.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
(d / "LINKMAP.md").write_text("\n".join(amap) + "\n", encoding="utf-8", newline="\n")
ids = re.findall(r'<a id="([^"]+)"', "\n".join(out))
dup = [a for a, c in collections.Counter(ids).items() if c > 1]
refs = set(re.findall(r"\]\(#([^)]+)\)", "\n".join(out)))
print("items", len(ids), "duplicate anchors", dup, "dead references", sorted(refs - set(ids)), "work", len(work), "without a rule file", len(left))
for x in left: print("  W", x[0][:40], "|", x[1][:90], "|", x[2][:80])
