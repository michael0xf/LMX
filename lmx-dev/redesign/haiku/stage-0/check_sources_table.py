"""Section 5 of the stage-0 plan: the check-source list of the new line.

Reads packages.json (the scan of refused forms per author package) and writes CHECK-SOURCES.md with, for each
package: programs, the refused forms found, whether it is written in current forms, the rule that removes it when
it is not, the expectation derived from the documents (not from a run), and the stage at which its programs are
translated by the instruction, with the basis.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "CHECK-SOURCES.md")

RULES = {
    "R1": ("0.8 row 1: a definition fn/sub, fncall, call with three arguments, data\\ step",
           "structural call and DATA (stage 3 translates the structural call; fn/sub are replaced by methods)"),
    "R2": ("0.8 row 2: a type constructor after its base (T[...]: or T@:)",
           "prefix type forms ([]T: a, @T: p), stage 2 parser acceptance"),
    "R3": ("0.8 row 3: the receiver private:", "lexical receiving by default (retired programs are not translated)"),
    "R4": ("0.8 row 4: a predef: header or a file .lm1 / .c / .h",
           "record of the C interface (cdoor, stage 3)"),
    "R5": ("CORE 0.2 and ban list: a carrier identifier (LmxOp, LMX_WALK_OP_*)",
           "walk over the common graph (stage 4 interpreter)"),
}

NAMED = {
    "primitive values (records)", "arrays and pointers", "arrays: storage and flat coordinates (records)",
    "parser acceptance set of the author (grammar, P0 and clean graph)", "prefix type forms (parser)", "P0 parser cases",
    "imported revision of the parser tests", "parser tests imported from the former line (P0 accepts, grammar)",
    "L1 expressions of the former line (translator, L1 to C)", "entry programs of the suite (first build entry)",
    "call and DATA revision", "DATA frames", "dynamic binding", "call semantics", "catch and throw on the common call model",
    "required actuals (explicit actual of each call)", "observations of the author's documents", "expression slices",
    "expression revision", "merge of qualified values (copy and merge)", "qualified pointers (pointer semantics)",
    "record of the C interface (cdoor)", "threads and time", "child Thread", "mail between Threads", "manager of Threads",
    "settle of a Message (collection)", "message cases", "library: SHA-256 vectors", "library",
    "catalogue wrappers (API)", "runtime server (API for agents)",
}
# Topics the work plan names in a stage text (stage 1 to 7); the others are placed by the package name.


def basis_of(topic):
    return "тема в плане" if topic in NAMED else "по имени пакета"


# (path prefix, stage, topic, status override or None). The first matching prefix decides.
TOPIC = [
    ("tests/doc_examples/retired", "none", "retired revision of the author's examples", "retired"),
    ("tests/spec_revision_examples/retired", "none", "retired revision of the spec examples", "retired"),
    ("tests/history/", "none", "history of an older revision", "history"),
    ("tests/parser/imported/01-old-worked/tests/p0_tree_contract", "none",
     "P0 tree as a second input of the translator: CORE 0.2 #12 removes it", "discarded"),
    ("tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract", "none",
     "P0 tree as a second input of the translator: CORE 0.2 #12 removes it", "discarded"),
    ("tests/parser/imported/03-l1/tests/p0_tree_contract", "none",
     "P0 tree as a second input of the translator: CORE 0.2 #12 removes it", "discarded"),
    ("tests/parser/imported/02-lingvamyxa/tests/l1", "3", "L1 expressions of the former line (translator, L1 to C)", None),
    ("tests/parser/imported/", "2", "parser tests imported from the former line (P0 accepts, grammar)", None),
    ("tests/parser/current/call_data_revision", "2 parse, 4 semantics", "call and DATA revision", None),
    ("tests/parser/current/data_frames", "2 parse, 4 semantics", "DATA frames", None),
    ("tests/parser/current/dynamic_binding", "2 parse, 4 semantics", "dynamic binding", None),
    ("tests/parser/current/prefix_revision", "2", "prefix type forms (parser)", None),
    ("tests/parser/current/imported_revision", "2 parse; 3 for predef", "imported revision of the parser tests", None),
    ("tests/parser/current", "2", "parser acceptance set of the author (grammar, P0 and clean graph)", None),
    ("tests/l2/current/native_pending/sha", "6", "library: SHA-256 vectors", None),
    ("tests/l2/current/native_pending/timing", "5", "threads and time", None),
    ("tests/l2/current/native_pending/call", "4", "call semantics", None),
    ("tests/l2/current/native_pending/child", "5", "child Thread", None),
    ("tests/l2/current/native_pending/lib", "6", "library", None),
    ("tests/l2/current/native_pending/mail", "5", "mail between Threads", None),
    ("tests/l2/current/native_pending/manager", "5", "manager of Threads", None),
    ("tests/l2/current/native_pending/settle", "5", "settle of a Message (collection)", None),
    ("tests/l2/current/native_pending", "4", "native pending call with walk operations (LmxOp)", None),
    ("tests/l2/current/os_twins", "3", "os: branches (only the explicit target's branch is translated)", None),
    ("tests/l2/current/os", "3", "os: branches", None),
    ("tests/l2/current/cdoor", "3", "record of the C interface (cdoor)", None),
    ("tests/l2/current/data_frames", "4", "DATA frames", None),
    ("tests/l2/current/bits", "1", "primitive values (records)", None),
    ("tests/l2/current/rr2", "4", "merge of qualified values (copy and merge)", None),
    ("tests/l2/current/suite", "3", "entry programs of the suite (first build entry)", None),
    ("tests/l2/current/lib", "4", "qualified pointers (pointer semantics)", None),
    ("tests/l2/current", "4", "L2 tests of the current revision", None),
    ("tests/l2/history", "none", "history of an older revision", "history"),
    ("tests/doc_examples/src", "4 semantics, 2 parse", "observations of the author's documents", None),
    ("tests/spec_revision_examples/src", "4", "revision examples of the specification", None),
    ("tests/catch_groups", "4", "catch and throw on the common call model", None),
    ("tests/required_actual", "4", "required actuals (explicit actual of each call)", None),
    ("tests/array_pointer_revision", "1 storage, 4 pointers", "arrays and pointers", None),
    ("tests/lmx_link_revision", "4", "links, splices and names", None),
    ("tests/draft_examples/src/core_catalog", "7", "catalogue wrappers (API)", None),
    ("tests/draft_examples/src/runtime_server", "7", "runtime server (API for agents)", None),
    ("tests/draft_examples/src/com.mtk.map/examples", "5", "message cases", None),
    ("tests/draft_examples/src/com.mtk.map/p0", "2", "P0 parser cases", None),
    ("tests/draft_examples/src", "4", "draft examples", None),
    ("docs/spec/examples/array_storage", "1", "arrays: storage and flat coordinates (records)", None),
    ("docs/spec/examples/array_expressions", "6", "array expressions and tensor-like operations", None),
    ("docs/spec/examples/assignment_forms", "4", "assignment forms", None),
    ("docs/spec/examples/data_frames", "4", "DATA frames", None),
    ("docs/spec/examples/dynamic_binding", "4", "dynamic binding", None),
    ("docs/spec/examples/expression_slices", "6", "expression slices", None),
    ("docs/spec/examples/lmx_expression_revision", "6", "expression revision", None),
    ("docs/spec/examples/operator_depth", "6", "operator depth", None),
    ("docs/spec/examples", "4", "catch example at the root of the examples", None),
]


def topic_of(path):
    for prefix, stage, topic, status in TOPIC:
        if path.startswith(prefix):
            return stage, topic, status
    return "?", "unclassified", None


def row(entry):
    path = entry["package"]
    stage, topic, status_override = topic_of(path)
    hits = {k: v for k, v in entry["hits"].items() if not k.startswith("R6")}
    refused = []
    for key in sorted(hits):
        code = key.split(" ")[0]
        if code in RULES:
            refused.append(key)
    if status_override:
        status = status_override
    elif "negative" in path:
        status = "negative example (expected refusal)"
    elif refused:
        status = "not current"
    else:
        status = "current"
    if status == "current":
        rule = "-"
        expected = "accepted by the grammar of the current forms (no form of CORE 0.8 is used)"
    elif status in ("retired", "history"):
        rule = "not in the check set: %s" % topic
        expected = "not checked; kept as history"
    elif status == "discarded":
        rule = "CORE 0.2 #12 (the P0 tree as a second input is removed)"
        expected = "not carried: the clean graph replaces the P0 tree check (stage 2)"
    elif status.startswith("negative"):
        rule = "negative example: the README of its folder names the expected refusal"
        expected = "refusal recorded in the README of the example folder (expected refusal, NOT_RUN)"
    else:
        codes = sorted(set(k.split(" ")[0] for k in refused))
        rule = "; ".join(RULES[c][0] for c in codes)
        expected = "; ".join(RULES[c][1] for c in codes)
        status = "not current (%d of %d programs)" % (entry["refused_programs"], entry["programs"])
    scan = ", ".join("%s %d" % (k, v) for k, v in sorted(hits.items())) or "none"
    if path.startswith("docs/spec/examples") and path.endswith("/negative"):
        status = "negative example (expected refusal)"
    fixes = []
    codes = set(k.split(" ")[0] for k in refused)
    if "R2" in codes:
        fixes.append("2 (prefix form)")
    if "R1" in codes:
        fixes.append("3 (structural call)")
    if "R4" in codes:
        fixes.append("3 (cdoor record for predef:)")
    if "R5" in codes:
        fixes.append("4 (walk of the graph)")
    if status in ("retired", "history", "discarded"):
        stage_text = stage
    elif fixes:
        stage_text = "; ".join(fixes + ["%s (%s; %s)" % (stage, topic, basis_of(topic))])
    else:
        stage_text = "%s (%s; %s)" % (stage, topic, basis_of(topic))
    return [path, str(entry["programs"]), scan, status, rule, expected, stage_text, topic]


def main():
    data = json.load(open(os.path.join(HERE, "CHECK-SOURCES-SCAN.json"), encoding="utf-8"))
    rows = [row(entry) for entry in data]
    counts = {}
    for r in rows:
        key = r[3].split(" (")[0]
        counts[key] = counts.get(key, 0) + 1
    lines = []
    lines.append("# Список проверочных исходников новой линии (раздел 5 плана этапа 0)")
    lines.append("")
    lines.append("Исполнитель: Haiku. Источник: пакеты автора в [`tests/`](../../../../tests/) и примеры")
    lines.append("[`docs/spec/examples/`](../../../../docs/spec/examples/). Программы — `.lm2`, `.lmx`, `.lm3`, `.lm1`.")
    lines.append("")
    lines.append("**Как получены столбцы.** «Отвергаемые формы» — построчное сканирование каждой программы по шести строкам")
    lines.append("[§0.8 формы, которые отвергает ворота](../../../../docs/spec/L2_L3_CODING_INSTRUCTION.md#form-gate) и по")
    lines.append("списку носителей [`BANNED.txt`](../../../../lmx-dev/gate/BANNED.txt) (комментарии и строки пропущены;")
    lines.append("сканер `check_sources_scan.py` (в этой папке), результат `CHECK-SOURCES-SCAN.json`). Строка 6 §0.8")
    lines.append("(фиксированный предел) в программах автора не отвергаемая форма: массив с литеральной протяжённостью")
    lines.append("(`[2][2][2]int: arr`) — действующая префиксная форма; предел таблицы ядра проверяет ворота только в `src/`.")
    lines.append("Ограничение сканера: строка 2 §0.8 проверяется частично (тип после основы и `T[...]:`); "
                 "«отдельное слово типа между именем и значением» и «приведение к такому типу» не сканируются. "
                 "Строка 6 учитывается только как сведение; в программах автора фиксированная протяжённость массива — "
                 "действующая форма.")
    lines.append("Ожидания выводятся из правил документов, а не из прогона: программа не запускалась. Этап — тот, на")
    lines.append("котором по [плану работ](../../../../work_plan.md#stages) появляется её тема; для тем, которые план")
    lines.append("не называет прямо, этап назначен по имени пакета и отмечен как «по имени пакета».")
    lines.append("")
    lines.append("## Итог")
    lines.append("")
    lines.append("| Статус | Пакетов |")
    lines.append("| --- | ---: |")
    for key in sorted(counts):
        lines.append("| %s | %d |" % (key, counts[key]))
    lines.append("| всего | %d |" % len(rows))
    lines.append("")
    lines.append("Программ всего: %d." % sum(int(r[1]) for r in rows))
    lines.append("")
    lines.append("## Пакеты")
    lines.append("")
    lines.append("| Пакет | Программ | Отвергаемые формы (сканирование) | Статус | Правило, снимающее форму | Ожидание по правилам | Этап | Тема |")
    lines.append("| --- | ---: | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        cells = [c.replace("|", "\\|") for c in r]
        lines.append("| `%s` | %s | %s | %s | %s | %s | %s | %s |" % (cells[0], cells[1], cells[2], cells[3], cells[4], cells[5], cells[6], cells[7]))
    lines.append("")
    text = "\n".join(lines) + "\n"
    with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("rows:", len(rows), "| statuses:", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
