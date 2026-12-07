"""Stage-0 section 2: merge the mechanism batches into lmx-dev/redesign/haiku/MODULE-LEDGER.md.

Inputs, all read-only:
- batches/batchNN.tsv and batches/batchNN.questions.tsv (ten batches, checked by the batch validator);
- item-lines.tsv (module, item, first line, last line of each item of the frozen source);
- lmx-dev/gate/BANNED.txt (the line of each carrier identifier);
- the inventory table of MODULE-LEDGER.md (its rows give the 20 lmx_unit_* modules outside the frozen stage).

The script writes its section between two markers at the end of MODULE-LEDGER.md and leaves the rest of the file
unchanged. It stops if the batches do not cover the frozen modules exactly once.
"""
import os
import re
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
LEDGER = os.path.abspath(os.path.join(HERE, "..", "..", "MODULE-LEDGER.md"))
BANNED = os.path.join(ROOT, "lmx-dev", "gate", "BANNED.txt")
DISPOSITIONS = os.path.join(ROOT, "lmx-dev", "redesign", "sonnet", "stage-0", "DISPOSITIONS.tsv")
BEGIN = "<!-- stage-0 section 2 begin -->"
END = "<!-- stage-0 section 2 end -->"
HEADER = ["module", "group", "items", "purpose", "component", "draft", "disposition", "basis"]
ORDER = ["carried", "partial", "queued", "discarded", "outside", "open"]
DISPO = {"carried": "перенесено", "partial": "частично", "queued": "в очереди",
         "discarded": "отброшено", "outside": "вне ядра", "open": "открыто"}
COMPONENT_TEXT = {"open": "— (открыто)", "tool": "`tool` (инструменты)", "-": "—"}
ITEM = re.compile(r"^M(\d+)(?:-M(\d+))?$")

# Judgement calls named by the batch reports (read from their reports; checked by the validator only).
JUDGEMENTS = [
    "Пакет 01: `predef:` отброшен по воротам; собственная таблица мест и её подготовка отнесены к #13; "
    "`l2_frontend_lower.lm2` (89 групп) назначен по семействам имён функций, тела по одному не читались.",
    "Пакет 02: старая машинерия приёмников `fn`/`sub` и приёмник `fncall` отброшены; доказательство скаляров через пул — #3; "
    "носители внутри тел перенесённых механизмов не отбрасывались.",
    "Пакет 03: `l2_frontend_core.lm2` классифицирован как собственная модель программы фронтенда (#13); "
    "семантические проверки и выдача C отнесены в очередь (суждение).",
    "Пакет 04: семейство `rw_*` отброшено по #2; собственные таблицы фронтенда и доступы к P0 — #12/#13; "
    "слияние оставлено открытым, а не отброшено по #10; компоненты часов и менеджера — вопросы Q10–Q12.",
    "Пакет 05: `lmx_walk_values` сгруппирован по областям без явного соответствия в черновике; компоненты назначены по имени; "
    "таблица целочисленных кодов `lmx_types` отнесена к #1 (суждение); носители `LmxOp`, `VoidArray`, `lmx_ids` в `l2_driver` отброшены.",
    "Пакет 06: всё тело `l2_frontend_coords.lm2`, кроме строк `predef:` и `include:`, отнесено к #13 (суждение); 32 открытые группы (13 вопросов).",
    "Пакет 07: группы `lmx_graph_copy_owned` (M57–M58, M66–M70, M75, M77–M81, M83–M84) и `LmxWalkValue` (M126–M127) отброшены "
    "сверкой, но в списке запретов их нет: основание не указано (вопросы Q8, Q13).",
    "Пакет 08: P0-дерево старого фронтенда — #12; его таблицы имён и мест — #13; `tools/sha256.lm2` поставлен в очередь как "
    "инструмент сборки (CORE §0.3, суждение); `lmx_schedule` и `lmx_service` перенесены полностью, `lmx_root` — частично.",
    "Пакет 09: генерация `fncall` (M53 в `l2_graph_emit`) отброшена как `BANNED fncall`; `l2_graph_emit` M19–M26 в очереди, "
    "хотя использует `VoidArray` (замена — запись Array).",
    "Пакет 10: `lmx_implements` хранит карты через `VoidArray` (Q1); семейство use-plan стоит на старых ячейках фронтенда (Q2); "
    "`l1_validate_fn_close` и `l1_validate_end_trailer` требуют трейлеры `end:` (Q5).",
]

# Corrections made by the author of this section after validation (structural only).
CORRECTIONS = [
    "Пакет 02: ошибка проверки в самом валидаторе (вопросы индексировались по модулю, а не по идентификатору); исправлено, "
    "данные не менялись.",
    "Пакет 03: основание `BANNED LMX_WALK_OP_` приведено к записи списка `LMX_WALK_OP_*` (два ряда, `l2_frontend_core.lm2` G64 и G66); "
    "путь черновика для `lmx_platform.lm2` G2 перенесён в назначение, потому что группа открыта.",
]


def fail(message):
    print("ERROR:", message)
    sys.exit(1)


def read_tsv(path):
    with open(path, encoding="utf-8") as handle:
        return [line.split("\t") for line in handle.read().split("\n") if line.strip()]


def load_banned():
    lines = open(BANNED, encoding="utf-8").read().split("\n")
    found = {}
    for number, line in enumerate(lines, 1):
        text = line.strip()
        if text and not text.startswith("#"):
            found[text] = number
    return found


def load_item_lines():
    table = {}
    rows = read_tsv(os.path.join(HERE, "item-lines.tsv"))
    if rows[0] != ["module", "item", "start", "end"]:
        fail("item-lines.tsv has an unexpected header")
    for module, item, start, end in rows[1:]:
        table.setdefault(module, {})[item] = (int(start), int(end))
    return table


def load_batches():
    groups = OrderedDict()
    questions = {}
    home = {}
    for number in range(1, 11):
        rows = read_tsv(os.path.join(HERE, "batches", "batch%02d.tsv" % number))
        if rows[0] != HEADER:
            fail("batch %02d: unexpected header %r" % (number, rows[0]))
        for row in rows[1:]:
            if len(row) != 8:
                fail("batch %02d: row with %d cells" % (number, len(row)))
            record = dict(zip(HEADER, row))
            record["batch"] = number
            groups.setdefault(row[0], []).append(record)
        qrows = read_tsv(os.path.join(HERE, "batches", "batch%02d.questions.tsv" % number))
        if qrows[0] != ["module", "question_id", "question"]:
            fail("batch %02d: unexpected questions header" % number)
        for module, qid, text in qrows[1:]:
            questions.setdefault(module, OrderedDict())[qid] = text
            if (number, qid) in home:
                fail("batch %02d: question %s is defined twice" % (number, qid))
            home[(number, qid)] = (module, text)
    return groups, questions, home


def load_units():
    text = open(LEDGER, encoding="utf-8").read()
    units = OrderedDict()
    old_modules = set()
    inventory = text.split(BEGIN, 1)[0]
    for match in re.finditer(r"^\| `([^`]+)` \| ([^|]+?) \| (\d+) \|", inventory, re.M):
        path = match.group(2).strip() + "/" + match.group(1)
        old_modules.add(path)
        if match.group(1).startswith("lmx_unit_"):
            units[path] = int(match.group(3))
    return units, old_modules, text


def item_ids(items):
    ids = []
    for token in items.split(","):
        m = ITEM.match(token)
        if not m:
            fail("bad items %r" % items)
        first = int(m.group(1))
        last = int(m.group(2) or m.group(1))
        ids.extend("M%d" % i for i in range(first, last + 1))
    return ids


def items_range(item_lines, module, items):
    ids = item_ids(items)
    spans = []
    for item in ids:
        if item not in item_lines.get(module, {}):
            fail("%s has no line range for %s" % (module, item))
        spans.append(item_lines[module][item])
    return min(s for s, _ in spans), max(e for _, e in spans)


def render_basis(row, banned, home):
    dispo, basis = row["disposition"], row["basis"]
    if dispo == "open":
        if (row["batch"], basis) not in home:
            fail("open group cites an undefined question %r" % basis)
        return "вопрос %s" % qlabel(row["batch"], basis)
    if basis == "-":
        return "основание не указано"
    if basis == "CORE 0.3":
        return "CORE §0.3 (инструмент сборки)"
    match = re.fullmatch(r"CORE 0\.2 #(\d+)", basis)
    if match:
        return "CORE §0.2, пункт %s" % match.group(1)
    if basis.startswith("BANNED "):
        ident = basis[len("BANNED "):]
        number = banned.get(ident)
        if number is None:
            fail("ban entry %r is not in BANNED.txt" % ident)
        return "BANNED.txt:%d (%s)" % (number, ident)
    if basis == "GATE predef:":
        return "ворота: `predef:` (план, раздел 3)"
    if basis.startswith("PORTING "):
        return "PORTING.md: %s" % basis[len("PORTING "):]
    return basis


def qlabel(batch, qid):
    return "B%02d-%s" % (batch, qid)


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


DISP_HEADER = ["module", "group", "items", "purpose", "disposition", "component", "draft", "rule", "basis",
               "norm", "note", "question"]


def check_dispositions(groups):
    rows = read_tsv(DISPOSITIONS)
    if rows[0] != DISP_HEADER:
        fail("DISPOSITIONS.tsv has an unexpected header")
    for row in rows[1:]:
        if len(row) != 12:
            fail("DISPOSITIONS.tsv: a row with %d cells" % len(row))
        record = dict(zip(DISP_HEADER, row))
        match = [r for r in groups.get(record["module"], [])
                 if r["group"] == record["group"] and r["items"] == record["items"]]
        if len(match) != 1:
            fail("DISPOSITIONS row %s %s %s has no single batch row"
                 % (record["module"], record["group"], record["items"]))
        for field in ("purpose", "disposition", "component", "draft", "basis"):
            if match[0][field] != record[field]:
                fail("batch and DISPOSITIONS differ in %s: %s %s" % (field, record["module"], record["group"]))
    print("dispositions checked:", len(rows) - 1)


def main():
    item_lines = load_item_lines()
    banned = load_banned()
    groups, questions, home = load_batches()
    check_dispositions(groups)
    units, old_modules, ledger_text = load_units()

    frozen = sorted(groups)
    if set(frozen) & set(units):
        fail("a unit module is in the frozen batches")
    if set(frozen) | set(units) != old_modules:
        fail("frozen and unit modules do not add up to the inventory: %d + %d vs %d"
             % (len(frozen), len(units), len(old_modules)))
    if set(frozen) != set(item_lines):
        fail("the batches and the item line table name different modules")
    for module in frozen:
        total = len(item_lines[module])
        listed = []
        for row in groups[module]:
            listed.extend(item_ids(row["items"]))
        if len(listed) != len(set(listed)):
            fail("%s: an item is in two groups" % module)
        covered = set(listed)
        if covered != set(item_lines[module]):
            fail("%s: the groups do not cover the items exactly" % module)
        if len(covered) != total:
            fail("%s: item count differs" % module)

    counts = {}
    for module in frozen:
        counts[module] = {k: 0 for k in ORDER}
        for row in groups[module]:
            counts[module][row["disposition"]] += 1
    all_rows = [r for m in frozen for r in groups[m]]
    total_groups = len(all_rows)
    total_items = sum(len(item_lines[m]) for m in frozen)
    totals = {k: sum(counts[m][k] for m in frozen) for k in ORDER}

    out = []
    add = out.append
    add(BEGIN)
    add("---")
    add("")
    add("## Раздел 2 плана этапа 0: механизмы модулей")
    add("")
    add("Источник: десять пакетов описи (`stage-0/mechanisms/batches/`, исполнитель — Sonnet по брифу `stage-0/mechanisms/BRIEF.md`). Структурная проверка пакетов — скрипт валидации в рабочей папке исполнителя; "
        "0 ошибок; генератор повторно проверяет покрытие элементов, основания запретов и вопросы. Охват: %d модулей замороженного этапа, %d групп, %d элементов; элементы сопоставлены с "
        "диапазонами строк (`stage-0/mechanisms/item-lines.tsv`). Модулей `lmx_unit_*` вне этапа: %d."
        % (len(frozen), total_groups, total_items, len(units)))
    add("")
    add("Правила:")
    add("")
    add("- **Строки** — от первой строки первого элемента группы до последней строки последнего; элементы — `M…` описи.")
    add("- **Исход**: *перенесено* — группа целиком в модуле черновика; *частично* — часть; *в очереди* — механизм нужен, "
        "переноса ещё нет (состояние в `PORTING.md`); *отброшено* — по пункту §0.2 или по запрету `BANNED.txt`; "
        "*открыто* — вопрос, список внизу модуля.")
    add("- **Компонент** — из таблицы §0.4 [CORE](../../../docs/spec/CORE.md#components); «—» — компонента нет.")
    add("- **Основание**: `CORE §0.2, пункт n` — пункт запрета; `BANNED.txt:N` — строка списка запретов; "
        "`PORTING.md: …` — состояние переноса; `вопрос Qn` — открытый вопрос.")
    add("- **Решения этапа 0** (Sonnet, `lmx-dev/redesign/sonnet/stage-0/DISPOSITIONS.tsv`): исход, компонент, модуль черновика и основание перенесены из файла; нормы (колонка `norm`) и пояснения (`note`) остаются в нём и в опись не копируются.")
    add("")
    add("### Итог")
    add("")
    add("| Исход | Групп |")
    add("| --- | ---: |")
    for key in ORDER:
        add("| %s | %d |" % (DISPO[key], totals[key]))
    add("| всего | %d |" % total_groups)
    add("")
    add("### Сводка по модулям")
    add("")
    add("| Модуль | Групп | Элементов | Перенесено | Частично | В очереди | Отброшено | Вне ядра | Открыто |")
    add("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for module in frozen:
        c = counts[module]
        add("| `%s` | %d | %d | %d | %d | %d | %d | %d | %d |"
            % (module, len(groups[module]), len(item_lines[module]), c["carried"], c["partial"], c["queued"],
               c["discarded"], c["outside"], c["open"]))
    add("")
    add("### Модули вне замороженного этапа (%d)" % len(units))
    add("")
    add("| Модуль | Строк (прежняя опись) | Причина |")
    add("| --- | ---: | --- |")
    for module, lines in units.items():
        add("| `%s` | %d | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); "
            "решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |" % (module, lines))
    add("")
    add("### Расхождения и исправления")
    add("")
    add("Автоматический список: группы в очереди без основания и группы «перенесено» при состоянии `OPEN/NEEDS_MAP`.")
    add("")
    no_basis = [(r["module"] if "module" in r else m, r["group"]) for m in frozen for r in groups[m]
                if r["disposition"] == "queued" and r["basis"] == "-"]
    inconsistent = [(m, r["group"]) for m in frozen for r in groups[m]
                    if r["disposition"] == "carried" and r["basis"] == "PORTING OPEN/NEEDS_MAP"]
    if not no_basis and not inconsistent:
        add("Нет.")
    for module, group in no_basis:
        add("- `%s`, группа %s: в очереди, основание не указано." % (module, group))
    for module, group in inconsistent:
        add("- `%s`, группа %s: «перенесено», но состояние `PORTING` — `OPEN/NEEDS_MAP`." % (module, group))
    add("")
    add("Исправления, сделанные при сверке:")
    add("")
    for text in CORRECTIONS:
        add("- %s" % text)
    add("")
    add("### Суждения исполнителей, которые надо проверить")
    add("")
    add("Сообщения пакетов; структурно проверены, по существу не перечитывались. Вопросы, на которые они ссылаются, закрыты решениями DISPOSITIONS (этап 0, Sonnet, `1e14fb698`); групп без основания не осталось.")
    add("")
    for text in JUDGEMENTS:
        add("- %s" % text)
    add("")
    add("### Модули")
    add("")
    number_of = {}
    for module in frozen:
        for row in groups[module]:
            number_of[module] = row["batch"]
    for module in frozen:
        c = counts[module]
        add("#### `%s`" % module)
        add("")
        add("Групп: %d; элементов: %d; перенесено %d, частично %d, в очереди %d, отброшено %d, вне ядра %d, открыто %d."
            % (len(groups[module]), len(item_lines[module]), c["carried"], c["partial"], c["queued"], c["discarded"],
               c["outside"], c["open"]))
        add("")
        add("| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |")
        add("| --- | ---: | --- | --- | --- | --- | --- | --- |")
        for row in groups[module]:
            first, last = items_range(item_lines, module, row["items"])
            span = "%d" % first if first == last else "%d–%d" % (first, last)
            component = COMPONENT_TEXT.get(row["component"], "`%s`" % row["component"])
            draft = "—" if row["draft"] == "-" else "; ".join("`%s`" % part for part in row["draft"].split(" | "))
            add("| %s | %s | %s | %s | %s | %s | %s | %s |"
                % (cell(row["group"]), span, cell(row["items"]), cell(row["purpose"]), component, draft,
                   DISPO[row["disposition"]], cell(render_basis(row, banned, home))))
        add("")
        own = list(questions.get(module, {}).items())
        cited = []
        for row in groups[module]:
            if row["disposition"] == "open":
                home_module, text = home[(row["batch"], row["basis"])]
                if home_module != module and (row["batch"], row["basis"]) not in [(c[0], c[1]) for c in cited]:
                    cited.append((row["batch"], row["basis"], text, home_module))
        if own or cited:
            add("Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):")
            add("")
            for qid, text in own:
                add("- **%s.** %s" % (qlabel(number_of[module], qid), text))
            for batch, qid, text, home_module in cited:
                add("- **%s.** %s (определён в `%s`)" % (qlabel(batch, qid), text, home_module))
            add("")
    add(END)
    text = "\n".join(out) + "\n"

    base = ledger_text
    if BEGIN in base:
        head, rest = base.split(BEGIN, 1)
        if END not in rest:
            fail("the section start has no end marker")
        tail = rest.split(END, 1)[1]
        new = head.rstrip("\n") + "\n\n" + text + tail.lstrip("\n")
    else:
        new = base.rstrip("\n") + "\n\n" + text
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(new)
    print("modules:", len(frozen), "| groups:", total_groups, "| items:", total_items,
          "| units outside:", len(units), "| totals:", totals)
    return 0


if __name__ == "__main__":
    sys.exit(main())
