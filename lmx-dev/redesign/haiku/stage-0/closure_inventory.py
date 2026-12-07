"""Section 6 of the stage-0 plan: the first-build closure inventory of lmx-dev/kernel-draft (target linux).

Only reads. Inputs:
- kernel-draft/bootstrap-check.json: the closure (inputs kernel and tests, entry, data model, target);
- the kernel and test sources of the closure;
- lmx-dev/bootstrap/model.py, select_os: the os: branch is the one named like the target, otherwise default;
  the other branches are dropped before anything else;
- lmx-dev/bootstrap/ctables.py, imported and read: the translator's C tables;
- lmx-dev/bootstrap/runtime.py, as text: names are counted there;
- CATALOGUE_SNAPSHOT: one read-only query of the lmx-dev catalogue, copied as returned.

Nothing is built, translated or run. Writes CLOSURE.md next to this file.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
DRAFT = os.path.join(ROOT, "lmx-dev", "kernel-draft")
BOOT = os.path.join(ROOT, "lmx-dev", "bootstrap")
TARGET = "linux"
DATA_MODEL = "lp64"

# Result of: SELECT name, COUNT(*) AS n FROM ref WHERE via = 'door' GROUP BY name ORDER BY name
# (lmx-dev query_catalogue, read-only) after catalogue_build by Opus: revision a0224843c7f9ad3415aaeb3e28f53d07fc5b96f6,
# 6 stale paths, all outside the closure. The catalogue records c.-names only as door calls: 60 rows, 49 names.
# The door set covers both os branches (win names such as CloseHandle are present).
CATALOGUE_SNAPSHOT = r'''[{"name":"c.CloseHandle","n":1},{"name":"c.CreateThread","n":1},{"name":"c.GetCurrentThreadId","n":1},{"name":"c.GetTickCount64","n":1},{"name":"c.Sleep","n":2},{"name":"c.WaitForSingleObject","n":1},{"name":"c.__atomic_exchange_n","n":1},{"name":"c.__atomic_load_n","n":5},{"name":"c.__atomic_store_n","n":4},{"name":"c._getcwd","n":1},{"name":"c.abort","n":1},{"name":"c.calloc","n":1},{"name":"c.clock_gettime","n":1},{"name":"c.closedir","n":1},{"name":"c.exit","n":1},{"name":"c.fclose","n":1},{"name":"c.fflush","n":1},{"name":"c.fopen","n":1},{"name":"c.fputs","n":2},{"name":"c.fread","n":1},{"name":"c.free","n":1},{"name":"c.fwrite","n":1},{"name":"c.getcwd","n":1},{"name":"c.getenv","n":1},{"name":"c.lmx_allocations","n":1},{"name":"c.lmx_callback_call","n":1},{"name":"c.lmx_callback_release","n":2},{"name":"c.lmx_count_allocation","n":1},{"name":"c.lmx_count_growth","n":1},{"name":"c.lmx_count_search","n":1},{"name":"c.lmx_growth","n":1},{"name":"c.lmx_searches","n":1},{"name":"c.malloc","n":1},{"name":"c.memcmp","n":1},{"name":"c.memcpy","n":1},{"name":"c.memmove","n":1},{"name":"c.memset","n":1},{"name":"c.nanosleep","n":1},{"name":"c.opendir","n":1},{"name":"c.printf","n":2},{"name":"c.pthread_create","n":1},{"name":"c.pthread_join","n":1},{"name":"c.pthread_self","n":1},{"name":"c.puts","n":1},{"name":"c.readdir","n":1},{"name":"c.rewind","n":1},{"name":"c.sched_yield","n":1},{"name":"c.strcmp","n":1},{"name":"c.strlen","n":1},{"name":"length","n":215},{"name":"parent","n":29},{"name":"sys\\c\\callback","n":3},{"name":"sys\\c\\zero","n":2},{"name":"sys\\changeParent","n":23}]'''

# Component of each closure file (CORE section 0.4 names; "open" = no such component in CORE 0.4).
# The basis column says how the file was placed: by its group names, by its purpose comment, or by the CORE text.
COMPONENT_OF = {
    "kernel/arena.lm2": ("arena", "группа Arena"),
    "kernel/arrays.lm2": ("records", "группа Arrays: хранение массивов"),
    "kernel/calls.lm2": ("binding", "группа Calls; по имени, назначение неясно"),
    "kernel/checkpoint.lm2": ("thread", "группа Checkpoint: сохранение Thread"),
    "kernel/child.lm2": ("thread", "группа Child: дети Thread; по имени"),
    "kernel/clock.lm2": ("thread", "группа Clock: часы потока; решение Opus, пункт 3"),
    "kernel/collection.lm2": ("thread", "группа Collection: сборка (CORE: thread, collection)"),
    "kernel/deliver.lm2": ("thread", "группа Deliver: почта (CORE: thread, mail)"),
    "kernel/execution_roots.lm2": ("thread", "группа ExecutionRoots: корни (CORE: thread, roots)"),
    "kernel/executor.lm2": ("thread", "группа Executor: R0 (CORE: thread)"),
    "kernel/executor_mail.lm2": ("thread", "группа ExecutorMail: почта R0 (CORE: thread, mail)"),
    "kernel/graph.lm2": ("graph", "группа Graph (CORE: graph)"),
    "kernel/graph_transfer.lm2": ("interpreter", "группа GraphTransfer: перенос графа (CORE: interpreter, copy, import)"),
    "kernel/layout.lm2": ("records", "физические виды записей (PORTING); sys\\c\\layout — cdoor"),
    "kernel/manager.lm2": ("thread", "группа Manager: менеджер потоков; решение Opus, пункт 3"),
    "kernel/manager_running.lm2": ("thread", "RunningManager: работа менеджера потоков ОС; решение Opus, пункт 3"),
    "kernel/memory.lm2": ("arena", "выделение фрагментов: calloc, malloc, free (CORE: arena, chunks)"),
    "kernel/message.lm2": ("thread", "группа Message: владелец арены (CORE: thread)"),
    "kernel/names.lm2": ("names", "группа Names (CORE: names)"),
    "kernel/orphan.lm2": ("thread", "группа Orphan: сироты закрытых Thread; по имени"),
    "kernel/ownership.lm2": ("arena", "группа Ownership: интервальный индекс владения (CORE: arena)"),
    "kernel/platform.lm2": ("thread", "обёртки платформы; группа ref — память, к arena (решение Opus, пункт 3)"),
    "kernel/post.lm2": ("thread", "группа Post: почта (work_plan §8a); по имени"),
    "kernel/process_deadline.lm2": ("thread", "ProcessDeadline: дедлайн ожидания потока; решение Opus, пункт 3"),
    "kernel/records.lm2": ("records", "группа Records (CORE: records)"),
    "kernel/reparent.lm2": ("thread", "группа Reparent: перенос Thread с потомками (PORTING: Reparent\\child_proposed)"),
    "kernel/retention.lm2": ("thread", "группа Retention: сборщик своей цепочки (PORTING; CORE: thread, collection)"),
    "kernel/running_lane.lm2": ("thread", "RunningLane: полоса потока ОС; решение Opus, пункт 3"),
    "kernel/running_work.lm2": ("thread", "RunningWork: работа потока ОС; решение Opus, пункт 3"),
    "kernel/runtime_records.lm2": ("records", "группа RuntimeRecords (CORE: records)"),
    "kernel/schedule.lm2": ("thread", "группа Schedule: расписание Thread; по имени"),
    "kernel/service.lm2": ("arena", "рост арены и нехватка памяти (по комментарию файла)"),
    "kernel/settle.lm2": ("thread", "закрытие Thread (по комментарию файла)"),
    "kernel/tables.lm2": ("names", "группа Tables: таблицы {адрес → имя} (CORE: names)"),
    "kernel/thread.lm2": ("thread", "группа Thread (CORE: thread)"),
    "kernel/thread_mail.lm2": ("thread", "группа ThreadMail: почта Thread (CORE: thread, mail)"),
    "kernel/thread_tls.lm2": ("thread", "tls: текущий Thread на поток ОС; sys\\c\\tls — cdoor"),
    "kernel/turn.lm2": ("thread", "группа Turn: граница хода (sys\\endturn; CORE: thread)"),
    "kernel/types.lm2": ("types", "группа Types (CORE: types)"),
    "tests/acceptance.lm2": ("все", "DraftAcceptance: приёмка первой сборки"),
    "tests/arrays.lm2": ("records", "ArrayCheck; по имени группы"),
    "tests/base.lm2": ("arena, types, records, names", "DraftChecks: базовые самопроверки (CORE §0.7, пункт 4)"),
    "tests/executor.lm2": ("thread", "ExecutorCheck; по имени группы"),
    "tests/executor_mail.lm2": ("thread", "ExecutorMailCheck; по имени группы"),
    "tests/graph_tables.lm2": ("names", "GraphTablesCheck; по имени группы"),
    "tests/mail.lm2": ("thread", "MailCheck; по имени группы"),
    "tests/memory.lm2": ("arena", "MemoryCheck; по имени группы"),
    "tests/names.lm2": ("names", "NamesCheck; по имени группы"),
    "tests/ownership.lm2": ("arena", "OwnershipCheck; по имени группы"),
    "tests/physical.lm2": ("arena", "PhysicalCheck; по имени группы"),
    "tests/places.lm2": ("binding", "PlacesCheck: логические места; по имени группы"),
    "tests/running.lm2": ("thread", "RunningCheck: проверка потоков ОС; решение Opus, пункт 3"),
    "tests/thread.lm2": ("thread", "ThreadCheck; по имени группы"),
}

# State of the lmx-dev catalogue after catalogue_build (revision a0224843c7f9ad3415aaeb3e28f53d07fc5b96f6):
# 6 stale paths, all outside the closure: 2 removed kernel-draft gate files and 4 lmx-dev/gate files.
CURRENT_STALE = 6

CORE_ORDER = ["arena", "types", "records", "names", "parser", "graph", "expression", "binding",
              "translator", "l1", "cdoor", "interpreter", "thread"]

# CORE 0.4 components with no file in the draft kernel and the stage that writes them (work_plan stages).
NO_FILE_STAGE = {"parser": "этап 2", "expression": "этап 3", "translator": "этап 3", "l1": "этап 3"}

STRING = re.compile(r'"(?:\\.|[^"\\])*"')
REF = re.compile(r"(?<![\w.\\])(@?)c\.([A-Za-z_]\w*)")
HEAD = re.compile(r"^(\w+):$")
TOP = re.compile(r"^(sys\\c\\\w+|\w+):\s*$")
SYS_C = re.compile(r"sys\\c\\\w+")
EXEC_FORMS = [
    ("test", re.compile(r"(?<![\w\\])test(?!\w)")),
    ("sys\\compile", re.compile(r"sys\\compile(?!\w)")),
    ("sys\\check, sys\\checkL3, sys\\translate", re.compile(r"sys\\(?:check|checkL3|translate)(?!\w)")),
]


def fail(message):
    print("ERROR:", message)
    sys.exit(1)


def indent_of(text):
    return len(text) - len(text.lstrip(" "))


def code_of(text):
    """The text without its comment and without string literals."""
    return STRING.sub('""', text).split("#", 1)[0]


def comment_of(text):
    stripped = STRING.sub('""', text)
    return stripped.split("#", 1)[1] if "#" in stripped else ""


def split_branches(block):
    """The branches of one os: block, as (name, [(no, text)]). The first content line fixes the branch level."""
    level = None
    branches = []
    for number, text in block:
        if not text.strip():
            if branches:
                branches[-1][1].append((number, text))
            continue
        here = indent_of(text)
        if level is None:
            level = here
        if here == level:
            match = HEAD.match(text.strip())
            if match is None:
                fail("line %d: an os: block holds branch heads only" % number)
            branches.append((match.group(1), []))
        elif here > level and branches:
            branches[-1][1].append((number, text))
        else:
            fail("line %d: bad indentation in an os: block" % number)
    return branches


def resolve(lines, dropped, counter):
    """The lines with each os: receiver replaced by its chosen branch (model.py select_os)."""
    kept = []
    i = 0
    while i < len(lines):
        number, text = lines[i]
        if text.strip() == "os:":
            head = indent_of(text)
            j = i + 1
            block = []
            while j < len(lines) and (not lines[j][1].strip() or indent_of(lines[j][1]) > head):
                block.append(lines[j])
                j += 1
            branches = split_branches(block)
            chosen = None
            for name, body in branches:
                if name == TARGET:
                    chosen = body
            if chosen is None:
                for name, body in branches:
                    if name == "default":
                        chosen = body
            counter.append(number)
            for name, body in branches:
                if body is not chosen:
                    dropped.append((name, body))
            if chosen is not None:
                kept.extend(resolve(chosen, dropped, counter))
            i = j
            continue
        kept.append((number, text))
        i += 1
    return kept


def c_refs(lines):
    found = []
    for number, text in lines:
        code = code_of(text)
        for match in REF.finditer(code):
            after = code[match.end():].lstrip()
            if after.startswith("("):
                kind = "call"
            elif match.group(1) == "@" or (after.startswith(":") and not after.startswith(":=")):
                kind = "type"
            elif code[:match.start()].rstrip().endswith("(") and re.search(r"(cast:|sizeof|zero)\s*\($", code[:match.start()].rstrip()):
                kind = "type"
            else:
                kind = "value"
            found.append((match.group(2), kind, number))
    return found


def load_tables():
    sys.path.insert(0, BOOT)
    import ctables  # the translator's C tables; read only
    runtime = open(os.path.join(BOOT, "runtime.py"), encoding="utf-8").read()
    return ctables, runtime


def table_of(name, kind, ctables, declared):
    if kind == "call":
        for table in ("C_ATOMIC", "C_RETURNS"):
            if name in getattr(ctables, table):
                return table
        return ""
    if kind == "type":
        return "FOREIGN_TYPES" if name in ctables.FOREIGN_TYPES else ""
    if name in ctables.C_CONSTANTS:
        return "C_CONSTANTS"
    if name in declared:
        return "sys\\c\\tls (черновик)"
    return ""


def declared_in_draft():
    text = open(os.path.join(DRAFT, "kernel", "thread_tls.lm2"), encoding="utf-8").read()
    return set(re.findall(r"@:\s*(\w+)", text))


def top_heads(raw):
    heads = []
    for text in raw:
        if not text.strip() or text[:1].isspace():
            continue
        match = TOP.match(text.strip())
        if match and match.group(1) not in ("include", "os"):
            heads.append(match.group(1))
    return heads


def main():
    manifest = json.load(open(os.path.join(DRAFT, "bootstrap-check.json"), encoding="utf-8"))
    if manifest.get("targetOs") != TARGET or manifest.get("data_model") != DATA_MODEL:
        fail("the closure target differs from this script: %r" % manifest)
    kernel = sorted("kernel/" + f for f in os.listdir(os.path.join(DRAFT, "kernel")) if f.endswith(".lm2"))
    tests = sorted("tests/" + f for f in os.listdir(os.path.join(DRAFT, "tests")) if f.endswith(".lm2"))
    files = kernel + tests
    if set(files) != set(COMPONENT_OF):
        fail("the component table differs from the closure: %r" % (set(files) ^ set(COMPONENT_OF)))
    ctables, runtime = load_tables()
    declared = declared_in_draft()
    snapshot = json.loads(CATALOGUE_SNAPSHOT)
    snap_c = {row["name"][2:]: row["n"] for row in snapshot if row["name"].startswith("c.")}
    snap_other = {row["name"]: row["n"] for row in snapshot if not row["name"].startswith("c.")}

    per_file = []
    linux_includes = set()
    dropped_calls = set()
    linux = {}            # name -> [(kind, file, line)]
    dropped_names = {}   # name -> set of dropped branch names
    os_blocks = 0
    exec_code = {label: [] for label, _ in EXEC_FORMS}
    exec_comment = {label: 0 for label, _ in EXEC_FORMS}
    for rel in files:
        raw = open(os.path.join(DRAFT, rel), encoding="utf-8").read().split("\n")
        if any("\t" in text for text in raw):
            fail("a tab in " + rel)
        lines = list(enumerate(raw, 1))
        dropped, counter = [], []
        kept = resolve(lines, dropped, counter)
        for _number, line in kept:
            included = re.search(r'include:\s*"(<[^"]+>)"', line)
            if included:
                linux_includes.add(included.group(1))
        os_blocks += len(counter)
        refs = c_refs(kept)
        for name, kind, number in refs:
            linux.setdefault(name, []).append((kind, rel, number))
        for branch, body in dropped:
            for name, kind, _number in c_refs(body):
                dropped_names.setdefault(name, set()).add(branch)
                if kind == "call":
                    dropped_calls.add(name)
        for number, text in kept:
            code = code_of(text)
            for label, pattern in EXEC_FORMS:
                if pattern.search(code):
                    exec_code[label].append("%s:%d" % (rel, number))
            for label, pattern in EXEC_FORMS[:1]:
                if pattern.search(comment_of(text)):
                    exec_comment[label] += 1
        per_file.append({
            "rel": rel,
            "heads": top_heads(raw),
            "component": COMPONENT_OF[rel][0],
            "basis": COMPONENT_OF[rel][1],
            "os_blocks": len(counter),
            "refs": len(refs),
            "types": sum(1 for _n, k, _l in refs if k == "type"),
            "sys_c": sum(1 for _n, text in kept for _ in SYS_C.findall(code_of(text))),
            "dropped": sorted({b for b, _body in dropped}),
        })

    linux_set = set(linux)
    kinds_of = {name: set(k for k, _f, _l in items) for name, items in linux.items()}
    win_only = sorted(n for n in dropped_names if n not in linux_set)
    only_linux = sorted(linux_set - set(snap_c))
    only_snapshot = sorted(set(snap_c) - linux_set)
    both = sorted(linux_set & set(snap_c))

    rows = []
    unmatched = []
    for name in sorted(linux):
        items = linux[name]
        kinds = sorted(set(k for k, _f, _l in items))
        hits = []
        for kind in kinds:
            hit = table_of(name, kind, ctables, declared)
            if hit and hit not in hits:
                hits.append(hit)
        if not hits:
            unmatched.append(name)
        places = []
        for _k, rel, number in items:
            place = "%s:%d" % (rel, number)
            if place not in places:
                places.append(place)
        runtime_count = len(re.findall(r"\b%s\b" % re.escape(name), runtime))
        rows.append((name, "/".join(kinds), len(items), places, "; ".join(hits) or "нет",
                     runtime_count, "есть (door)" if name in snap_c else "нет: значение или тип"))

    comp_files = {c: [] for c in CORE_ORDER + ["open"]}
    for entry in per_file:
        comp_files.setdefault(entry["component"], []).append(entry)

    out = []
    add = out.append
    add("# Опись замыкания первой сборки (раздел 6 плана этапа 0)")
    add("")
    add("Исполнитель: Haiku. Замыкание — [`lmx-dev/kernel-draft`](../../../kernel-draft/): входы `kernel` и `tests` из "
        "[`bootstrap-check.json`](../../../kernel-draft/bootstrap-check.json): точка входа `DraftChecks\\run`, модель данных "
        "`%s`, цель `%s`. Файлов: %d (ядро %d, тесты %d)." % (DATA_MODEL, TARGET, len(files), len(kernel), len(tests)))
    add("")
    add("Числа получены чтением исходников, таблиц переводчика и снимка каталога lmx-dev. Ни одной сборки, перевода или "
        "программы не выполнялось. Скрипт: [`closure_inventory.py`](closure_inventory.py).")
    add("")
    add("## 1. Компоненты CORE и файлы черновика")
    add("")
    add("| Компонент | Файлов ядра | Файлы ядра | Тесты | Состояние |")
    add("| --- | ---: | --- | --- | --- |")
    for comp in CORE_ORDER:
        kernel_here = [e for e in per_file if e["rel"].startswith("kernel/") and e["component"] == comp]
        tests_here = [e["rel"].split("/", 1)[1] for e in per_file if e["rel"].startswith("tests/")
                      and comp in [c.strip() for c in e["component"].split(",")]]
        names = ", ".join("`%s`" % e["rel"].split("/", 1)[1] for e in kernel_here) or "—"
        if comp == "arena":
            names += ", группа `ref` файла `platform.lm2` (выделение через `Memory\\`, строки 208–212, ветвь default)"
        tests_text = ", ".join("`%s`" % t for t in tests_here) or "—"
        if comp == "cdoor":
            sysc = [e["rel"] for e in per_file if e["rel"].startswith("kernel/") and e["sys_c"]]
            state = ("нет своего файла; приёмники `sys\\c` (C-объявления) в файлах: %s — этап 3"
                     % ", ".join("`%s`" % f for f in sysc))
        elif comp in NO_FILE_STAGE:
            state = "нет файла в черновике ядра; пишется на %s" % NO_FILE_STAGE[comp]
        elif comp == "binding":
            state = "по имени: `calls.lm2`; этап 3–4"
        elif comp == "thread":
            state = ("CORE §0.4: «Thread, the start of R0 under the stub, roots; then mail, sys\\endturn, saving of a Thread, "
                     "collection»; файлы среды выполнения потоков ОС отнесены сюда (решение Opus, пункт 3): `clock`, `manager`, "
                     "`manager_running`, `process_deadline`, `running_lane`, `running_work`, `platform` как слой обёрток, "
                     "тест `running.lm2`")
        else:
            state = "в черновике"
        add("| `%s` | %d | %s | %s | %s |" % (comp, len(kernel_here), names, tests_text, state))
    add("")
    add("CORE §0.4 описывает тринадцать компонентов. Компонент `clock`, `platform`, `manager` и `running` в CORE нет: их файлы "
        "отнесены к `thread` решением Opus (пункт 3); группа `ref` платформы — к `arena`. Тест `tests/acceptance.lm2` "
        "(DraftAcceptance) проверяет все компоненты и в таблице не показан.")
    add("")
    add("## 2. Файлы замыкания")
    add("")
    add("| Файл | Головы верхнего уровня | Компонент | Основание | Ссылок `c.` (linux) | `@c.` | `sys\\c` | Ветви `os:` |")
    add("| --- | --- | --- | --- | ---: | ---: | ---: | --- |")
    for entry in per_file:
        heads = ", ".join("`%s`" % h for h in entry["heads"]) or "—"
        add("| `%s` | %s | `%s` | %s | %d | %d | %d | %s |" % (
            entry["rel"], heads, entry["component"], entry["basis"], entry["refs"], entry["types"], entry["sys_c"],
            ("%d блок(а): ветки `%s` нет, выбрана `default`; отброшено: %s" % (entry["os_blocks"], TARGET, ", ".join(entry["dropped"]))
             if entry["os_blocks"] else "—")))
    add("")
    add("## 3. Ветвь `os:` и отброшенные ветви")
    add("")
    add("Выбор как в [`model.py`](../../../bootstrap/model.py) (`select_os`): ветка с именем цели, иначе `default`. Для цели "
        "`%s` в черновике ветки с этим именем нет, выбрана `default` во всех %d блоках `os:`. Отброшенные ветви `win` "
        "дают %d имён `c.`, которых нет в замыкании `%s`: %s. Их проверка — на Windows короткими сборками (правило "
        "AGENTS: полные самосборки только на WSL)." % (
            TARGET, os_blocks, len(win_only), TARGET, ", ".join("`c.%s`" % n for n in win_only) or "нет"))
    add("")
    linux_calls_pre = {n for n, items in linux.items() if any(k == "call" for k, _f, _l in items)}
    win_calls_pre = sorted(n for n in dropped_calls if n not in linux_calls_pre)
    add("Вызовы ветви win, которые есть в каталоге (после пересборки): %s." % (
        ", ".join("`c.%s`" % n for n in win_calls_pre if n in snap_c) or "нет"))
    add("")
    add("## 4. Внешние символы C")
    add("")
    add("Имён `c.` в замыкании %s: %d (вызовов %d; значений и типов %d). В таблицах переводчика [`ctables.py`](../../../bootstrap/ctables.py): "
        "%d; объявлены в черновике (`sys\\c\\tls`): %d; не описаны: %d. Переводчик отказывает в значении без описания "
        "(«C constant has no bootstrap ABI description», [`compiler.py`](../../../bootstrap/compiler.py), строки 944–946 и 966–968) "
        "и в вызове, которого нет в `C_ATOMIC` и `C_RETURNS` (строки 1085–1088)." % (
            TARGET, len(linux), sum(1 for r in rows if "call" in r[1]), sum(1 for r in rows if "call" not in r[1]),
            sum(1 for r in rows if r[4] not in ("нет", "sys\\c\\tls (черновик)") and not r[4].startswith("sys")),
            sum(1 for r in rows if "tls" in r[4]), len(unmatched)))
    add("")
    linux_calls = {n for n, items in linux.items() if any(k == "call" for k, _f, _l in items)}
    win_calls = {n for n in dropped_calls if n not in linux_calls}
    door = set(snap_c)
    catalogue_rows = sum(snap_c.values())
    closure_missing = sorted(linux_calls - door)
    door_extra = sorted(door - linux_calls - win_calls)
    win_in_door = sorted(win_calls & door)
    dir_names = [n for n in ("opendir", "readdir", "closedir") if n in linux_calls and n in door]
    values_types = sorted(n for n in linux_set if "call" not in kinds_of[n])
    if closure_missing:
        closure_text = "Вызовов в замыкании linux %d; нет в каталоге: %s." % (len(linux_calls), ", ".join(closure_missing))
    else:
        closure_text = "Вызовов в замыкании linux %d; все есть в каталоге." % len(linux_calls)
    add("**Сверка с каталогом lmx-dev.** Запрос `via = 'door'` после пересборки Opus, ревизия `a0224843c…`; устаревших путей %d, "
        "все вне замыкания. Каталог записывает `c.`-имена только как door-вызовы: %d имён, %d строк. %s "
        "Вызовы ветви win (нет в замыкании linux): %d — %s; в каталоге есть %d из %d. "
        "Есть в каталоге, но не в замыкании и не в ветви win: %s. "
        "`opendir`, `readdir`, `closedir` в замыкании и в каталоге: %s (введены коммитом `dfd7cee8f`). "
        "Значения и типы замыкания (%d, в том числе `time_t`, `timespec`, `NULL`, `stderr`) каталог как `c.`-имена не записывает, "
        "поэтому в сверке они не участвуют; их описание — разделы 4 и 4.1." % (
            CURRENT_STALE, len(door), catalogue_rows, closure_text,
            len(win_calls), ", ".join(sorted(win_calls)) or "нет", len(win_in_door), len(win_calls),
            ", ".join(door_extra) or "нет",
            "да" if len(dir_names) == 3 else "не все", len(values_types)))
    add("")
    add("| Символ | Вид | Ссылок | Места (до трёх) | Таблица переводчика | Упоминаний в `runtime.py` (текст) | Каталог lmx-dev |")
    add("| --- | --- | ---: | --- | --- | ---: | --- |")
    for name, kinds, count, places, hit, runtime_count, in_snapshot in rows:
        add("| `c.%s` | %s | %d | %s | %s | %d | %s |" % (
            name, kinds, count, "; ".join("`%s`" % p for p in places[:3]), hit, runtime_count, in_snapshot))
    add("")
    add("Не описаны таблицами переводчика (%d): %s." % (
        len(unmatched), ", ".join("`c.%s`" % n for n in unmatched) or "нет"))
    add("")
    add("Служебные формы языка из того же снимка (не имена C; CORE §0.5 — приёмники `sys\\c`): %s." % (
        ", ".join("`%s` (%d)" % (k, v) for k, v in snap_other.items())))
    add("")
    header_of = {"time_t": "<time.h>", "timespec": "<time.h>", "pthread_t": "<pthread.h>", "dirent": "<dirent.h>",
                 "LmxCallback": "нет: тип LMX, объявлен в обёртке Platform"}
    add("### 4.1 Внешние типы C замыкания")
    add("")
    add("Вид `type`: `@c.X`, объявление `c.X: …`, приведение `(cast: (c.X) …)`, `sizeof(c.X)` и аргумент `sys\\c\\zero(c.X)`. "
        "Заголовок — по стандарту C; «подключён» — есть ли `include:` с ним в ветви linux (строки `include:` в `kernel/platform.lm2` "
        "и его ветви `default`).")
    add("")
    add("| Тип | Места | Заголовок | Подключён в ветви linux | Таблица переводчика |")
    add("| --- | --- | --- | --- | --- |")
    for name, kinds, count, places, hit, runtime_count, in_snapshot in rows:
        if "type" not in kinds.split("/"):
            continue
        header = header_of.get(name, "—")
        if header.startswith("<"):
            included = "да" if header in linux_includes else "нет"
        else:
            included = "—"
        add("| `c.%s` | %s | %s | %s | %s |" % (name, "; ".join("`%s`" % p for p in places[:3]), header, included, hit))
    add("")
    type_places = [p for r in rows if r[0] in header_of for p in r[3]]
    if any(not p.startswith("kernel/platform.lm2") for p in type_places):
        fail("an external type of the list is used outside kernel/platform.lm2")
    add("Места внешних типов (%d вхождений; имена: %s) находятся только в `kernel/platform.lm2`: это обёртки платформы, "
        "ветвь default, группа Platform. Заголовок `<time.h>` подключён в ветви default (строка 12 файла) и в замыкании linux."
        % (len(type_places), ", ".join("`c.%s`" % r[0] for r in rows if r[0] in header_of)))
    add("")

    add("## 5. Список проверок первой сборки")
    add("")
    add("**Список пуст: 0 записей.** Основание:")
    add("")
    add("- [CORE §0.7, пункт 7](../../../../docs/spec/CORE.md#first-build): «The forms of the first build contain no `test` "
        "and no other form whose translation needs execution, so the list of such checks of the first closure is empty, "
        "and the recipe of the build tool records the empty list explicitly.»")
    add("- Исполнение по языку: [`sys\\compile`](../../../../html/LMX_semantics.en.md#explicit-compilation) «also runs build "
        "tests»; `sys\\check`, `sys\\checkL3` и `sys\\translate` приложение не запускают "
        "([`html/LMX_semantics.en.md`](../../../../html/LMX_semantics.en.md), строки 3455–3457).")
    add("- Проверка замыкания (в коде, без комментариев): `test` — %d; `sys\\compile` — %d; `sys\\check`, `sys\\checkL3`, "
        "`sys\\translate` — %d. В комментариях слово `test`: %d (`tests/executor.lm2:44` и др.) — к форме не относится." % (
            len(exec_code["test"]), len(exec_code["sys\\compile"]),
            len(exec_code["sys\\check, sys\\checkL3, sys\\translate"]), exec_comment["test"]))
    add("- Явная запись пустого списка: [`bootstrap.py:104`](../../../bootstrap/bootstrap.py) пишет `\"build_checks\": []` "
        "в манифест выдачи; [`check_kernel_draft.py:148`](../../../bootstrap/check_kernel_draft.py) отказывает в замыкании, "
        "чей манифест не содержит `build_checks: []`. `bootstrap-check.json` — вход (ключи %s), а не рецепт сборки." % (
            ", ".join("`%s`" % k for k in manifest)))
    add("")
    add("## 6. Служебные ограничения сверки")
    add("")
    add("- Сверка — по результату запроса к каталогу, пересобранному Opus (ревизия `a0224843c…`); при изменении черновика её надо повторить.")
    add("- Цифры «ссылок» — число вхождений в тексте замыкания; это не число вызовов в исполнении.")
    add("- Компонент файла один, кроме `tests/base.lm2` и `tests/acceptance.lm2` (проверка нескольких компонентов); соответствие — по группам и комментариям файлов.")
    add("")
    add("## 7. Открытые пункты")
    add("")
    add("1. **Пустой список проверок — закрыт** решением Opus (пункт 1): явная запись в `bootstrap.py:104` и "
        "`check_kernel_draft.py:148` (раздел 5).")
    if unmatched:
        add("2. **Символы без описания (%d):** %s — решение на этапе 3: описать в таблицах затравки или убрать из замыкания."
            % (len(unmatched), ", ".join("`c.%s`" % n for n in unmatched)))
    else:
        add("2. **Символы без описания: нет.** Все %d имён замыкания описаны таблицами переводчика или объявлены в черновике."
            % len(linux_set))
    add("3. **Файлы вне CORE §0.4 — решено** (Opus, пункт 3): `kernel/clock.lm2`, `manager.lm2`, `manager_running.lm2`, "
        "`platform.lm2`, `process_deadline.lm2`, `running_lane.lm2`, `running_work.lm2` и `tests/running.lm2` относятся к "
        "`thread`; группа `ref` платформы (память) — к `arena`.")
    add("4. **Типы C в замыкании (%d вхождений).** Объявления и приведения типов C — в файлах: %s. Они нужны приёмнику `cdoor` на этапе 3; по "
        "[таблице приёмки первого пункта](../first-item/ACCEPTANCE-LEDGER.md) H30 `@c.` остались в `platform.lm2`, тип "
        "`LmxCallback` объявляется в обёртке Platform." % (
            sum(e["types"] for e in per_file),
            ", ".join("`%s` (%d)" % (e["rel"], e["types"]) for e in per_file if e["types"]) or "нет"))
    add("5. **Каталог lmx-dev — пересобран** (Opus; ревизия `a0224843c…`): %d устаревших путей, все вне замыкания "
        "(`kernel-draft/kernel/gate.lm2`, `kernel-draft/tests/gate.lm2`, `lmx-dev/gate/`). Сверка в разделе 4 сделана по этой ревизии." % CURRENT_STALE)
    add("6. **Win-ветви (%d имён)** проверяются только на Windows короткими сборками; в первой сборке на linux они не "
        "участвуют." % len(win_only))
    add("")
    text = "\n".join(out) + "\n"
    path = os.path.join(HERE, "CLOSURE.md")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("closure files:", len(files), "| os blocks:", os_blocks, "| c names (linux):", len(linux_set),
          "| not in tables:", len(unmatched), "| win-only:", len(win_only))
    print("snapshot only:", only_snapshot, "| linux only:", only_linux)
    print("execution forms in code:", {k: len(v) for k, v in exec_code.items()}, "| comments:", exec_comment)
    return 0


if __name__ == "__main__":
    sys.exit(main())
