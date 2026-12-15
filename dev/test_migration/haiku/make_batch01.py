"""Haiku batch 01 for the test migration (tests/l2): cards, the batch texts, predef consumers and the receipt.

Rules: dev/test_migration/sonnet/RULES.md at f7eb8a152. Reads the base commit with `git show` and `git grep` only.
Writes inside dev/test_migration/haiku/. Nothing is built, run or committed.
Line edits are applied only when the old line matches exactly.
Usage: python -I -B make_batch01.py
"""
import csv
import hashlib
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
REVISION = "31e3e0679736da06f5ab4618144bca9a74326c21"
RULES = "4aa4dc814"
OUT = REPO / "dev/test_migration/haiku"
LIST_ROOT = "tests/l2"
LISTS = ("suite.tsv", "smoke.tsv", "smoke-kernel225.tsv", "census.tsv")


def git_bytes(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def show(path):
    return git_bytes("show", f"{BASE}:{path}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


# Line edits of the two texts (rule 10: sendMessage -> send; rule 11: `p: value` -> `p := value` for a place
# declared earlier in the same unit). Entry: line number, exact old line, exact new line.
EDITS = {
    "cdoor/c_call_one_actual_root.lm2": [
        # comment quotes of removed forms replaced by current ones (rule 15)
        (1, "# c_call_one_actual.lm2 at the root: `p: c.strdup(s)` and `q: c.malloc(4U)` written in the unit's own body are the C",
         "# c_call_one_actual.lm2 at the root: `p := c.strdup(s)` and `q := c.malloc(4U)` written in the unit's own body are the C"),
        (3, "# repro `s: c.malloc(4U)`). Exit 7.", "# repro `s := c.malloc(4U)`). Exit 7."),
        (6, '@: s char "abc"', '@char: s "abc"'),
        (7, "@: p char 0", "@char: p 0"),
        (8, "@: q char 0", "@char: q 0"),
        (10, "p: c.strdup(s)", "p := c.strdup(s)"),
        (12, "    code: 80", "    code := 80"),
        (14, "    code: 81", "    code := 81"),
        (15, "q: c.malloc(4U)", "q := c.malloc(4U)"),
        (17, "    code: 82", "    code := 82"),
        (19, "    q[0]: p[2]", "    q[0] := p[2]"),
        (20, "    q[1]: (cast: (char) 0)", "    q[1] := (cast: (char) 0)"),
        (22, "        code: 83", "        code := 83"),
        (26, 'sendMessage: exit(exit_code: code; stdout: ""; stderr: "")',
         'send: exit(exit_code: code; stdout: ""; stderr: "")'),
    ],
}

# Classes (RULES): A — text prepared; B0 — the area at the root of a file run as R0 code (rule 9, group B0);
# B — other class B; C — negative test, text only with the same refusal cause; E — not registered, not rewritten.
# Columns: path, class, reason (Russian), questions, proposed area name (identifier, no Frame or Area).
BATCH = [
    ("cdoor/c_call_one_actual_root.lm2", "A",
     "текст готов: sendMessage (26) → send; записи в объявленные места (10, 12, 14, 15, 17, 19, 20, 22) → :=; fn нет, структур нет",
     "Q2, Q3", "области нет"),
    ("rr2/unit_rr2_qualified_merge_root.lm2", "B",
     "ожидание S1 (Codex LMX-SONNET-DATA-CODE-CLARIFICATION-20261129-01): @: a … @: e в корне — объявления в CODE; текст черновик, имена и пины не закрепляются",
     "S1 (ожидание): Integer, Extra, a, b, c, d, e; итог 7", "Integer, Extra, a, b, c, d, e"),
    ("cdoor/c_call_one_actual.lm2", "A",
     "текст готов по правилу 9: область под const:, вход и колонка входа не меняются; записи (10–22) → := (правило 11); end: снят (правило 14); вызов области\\имя (правило 6)",
     "Q2", "c_strdup_case (под const:)"),
    ("bits/bit_values.lm2", "A",
     "текст готов по правилу 9: три области под const: по правилу 5 (bits и ints с разными входами; run — отдельно); r := (правило 11); вызовы области\\имя (правило 6); sendMessage → send (правило 10)",
     "Q2, Q3", "bits_unsigned_case, bits_int_case, bit_run_case (под const:)"),
    ("bits/bit_mixed_refused.lm2", "C",
     "причина отказа: битовые операнды двух типов, строка 5 `(a & b)`; вход run (2) в корне блокирует текст",
     "Q1", "bit_mixed_case"),
    ("bits/bit_reference_refused.lm2", "C",
     "причина отказа: битовая операция над ссылкой, строка 3 `(p & 1U)`; вход run (2) в корне блокирует текст",
     "Q1", "bit_reference_case"),
    ("os/os_unknown_name_refused.lm2", "C",
     "причина отказа: имя os_helper() не объявлено, строка 6 (строка списка: «unknown method»); блок os: в корне (3)",
     "Q1", "os_win_case"),
    ("os/os_branch_head_refused.lm2", "C",
     "причина отказа — из строки списка suite.tsv; блок os: в корне",
     "Q1", "os_branch_case"),
    ("os/os_walk_values.lm2", "A",
     "явный State после редакции 2026-11-29; числовые строки ветвей; fn внутри блока os: в корне; накопление состояния — явный путь (правило 16)",
     "Q5", "twice_case, mix_case (под const: в ветвях), State (под const:), run_case"),
    ("os/os_select_only.lm2", "A",
     "блок os: с fn; регистрация в smoke и tests.list",
     "Q1", "os_win_case, os_common_case (под const: в ветвях os:; вопрос — const: в ветви)"),
    ("lib/lib_a.lm2", "B",
     "библиотека `--library --construct lib_a_new`; чтение node\\count; экспорт машинного модуля (C ABI) — класс B",
     "Q4", "не назначено (Q4)"),
    ("lib/lib_owner.lm2", "B",
     "владелец ссылок: экземпляры библиотек связываются в владельца (строка links); экспорт машинного модуля",
     "Q4", "не назначено (Q4)"),
    ("native_closure_values.lm2", "B",
     "нативные замыкания: 13 fn; predef заголовков l2src; вход в корне",
     "Q1, Q6", "closure_values_case"),
    ("child/reserve_values.lm2", "B",
     "нативный конструктор дочернего потока: fn с указательными параметрами; predef заголовков l2src",
     "Q1, Q6", "child_binding_case"),
    ("mail/post_transport.lm2", "B",
     "нативный почтовый ящик: fn post_produce с сырыми аргументами; predef заголовков l2src",
     "Q1, Q6", "post_transport_case"),
    ("manager/running_values.lm2", "B",
     "нативные полосы: fn lane_body и lane_thread; predef заголовков l2src",
     "Q1, Q6", "running_lanes_case"),
    ("call/status_transport.lm2", "B",
     "нативный транспорт: fn; predef заголовков l2src",
     "Q1, Q6", "status_transport_case"),
    ("timing/values.lm2", "E",
     "не зарегистрирован; свидетель C-двери таймеров; fn main в корне",
     "Q6", "не назначено"),
    ("sha/sha256_million.lm2", "E",
     "не зарегистрирован; вне набора по умолчанию (строка 3 комментария); fn run в корне; медленный",
     "Q6", "не назначено"),
    ("os_twins/sub_call_unit.lm2", "A",
     "форма sub: и fn в паре близнецов; регистрация suite.tsv",
     "Q1, Q2", "sub_call_state, tick_case, count_case (под const:; накопление — явный путь, правило 16)"),
]

BATCH += [
    ("os/os_branch_twice_refused.lm2", "C",
     "причина отказа: второй `win:` в os-блоке, строка 7, колонка 5 (в тексте строка 9); класс C из партии 02",
     "Q1", "os_one_case (под const: в ветви)"),
    ("os/os_implements_refused.lm2", "C",
     "причина отказа: satisfies is false в аргументе функции, строка 21 колонка 30 (в тексте строка 27 колонка 23); A и B под const: (правило 22)",
     "Q1, Q10", "os_take_case (под const: в ветвях)"),
    ("os/os_item_refused.lm2", "B",
     "правило 28 (6adc2d133): объявления под const: в выбранной ветви идут обычным конвейером; os_item_refused — историческое ожидание",
     "правило 28, историческое ожидание", "os_one_case"),
    ("os/os_second_block_refused.lm2", "C",
     "причина отказа: второй os-блок, строка 12 колонка 1 (в тексте строка 16 колонка 1)",
     "Q1", "os_one_case, os_two_case"),
    ("os/os_unselected_invalid.lm2", "C",
     "запуск 7 из ветви win; невыбранная ветвь default переведена как структура (дубль os_one_case сохранён: не читается)",
     "Q1, Q10", "os_one_case"),
]

TYPE_RU = {"runs": "запуск", "refuses": "отказ", "links": "владелец", "twins": "близнец"}

# Notes of the card for the comment edits (rule 15): quotes of removed forms replaced by the current ones.
COMMENT_NOTES = {
    "cdoor/c_call_one_actual.lm2": "комментарии: цитаты снятой формы заменены (`p := c.strdup(s)`, `s := c.malloc(4U)`, `e := c.readdir(d)`), правило 15",
    "cdoor/c_call_one_actual_root.lm2": "комментарии: цитаты снятой формы заменены (`p := c.strdup(s)`, `q := c.malloc(4U)`, `s := c.malloc(4U)`), правило 15",
    "os_twins/sub_call_unit.lm2": "node\\hits заменён на sub_call_state\\hits (правило 21); смена места: корневое поле hits → sub_call_state (правило 25), наблюдение через count(); накопление — явный путь (правило 16); send, := (правила 10, 11)",
    "os/os_walk_values.lm2": "State: объявлен под const: (правило 22); ветви twice_case объявлены перед mix_case (порядок изменён, иначе ссылка вперёд); const: внутри ветви os: — ожидание до прогона (Q10)",
    "os/os_select_only.lm2": "const: внутри ветвей os: — ожидание до прогона (Q10)",
    "rr2/unit_rr2_qualified_merge_root.lm2": "Integer и Extra под const: (правило 22), end: снят (правило 14); a–e — явные ссылки @: на merge с квалификаторами на тех же операндах (правило 27); ожидание до прогона",
}


COMMENT_NOTES.update({
    "bits/bit_mixed_refused.lm2": "класс C, текст готов (make_c_texts.py); ожидание до прогона: подстрока «bit_mixed_refused.lm2:8:17: mixed numeric types (a conversion)» (было 5:9); вход в const:, правило 9",
    "bits/bit_reference_refused.lm2": "класс C, текст готов (make_c_texts.py); ожидание до прогона: подстрока «bit_reference_refused.lm2:7:13: a reference where a number is asked» (было 3:5); вход в const:, правило 9",
    "os/os_unknown_name_refused.lm2": "класс C, текст готов (make_c_texts.py); ожидание до прогона: подстрока «os_unknown_name_refused.lm2:9:29: unknown method» (было 6:21); const: в ветвях os: — Q10",
    "os/os_branch_head_refused.lm2": "класс C, текст готов (make_c_texts.py); ожидание до прогона: подстрока «os_branch_head_refused.lm2:9:5: an os branch is win or default» (было 7:5); const: в ветвях os: — Q10",
})


COMMENT_NOTES.update({
    "os/os_branch_twice_refused.lm2": "класс C, текст готов (make_c2_texts.py); ожидание до прогона: подстрока «os_branch_twice_refused.lm2:9:5: an os block has each branch once» (было 7:5); const: в ветвях — Q10",
        "os/os_implements_refused.lm2": "класс C, текст готов (make_c2_texts.py); ожидание до прогона: подстрока «os_implements_refused.lm2:27:23: satisfies is false in function argument» (было 21:30); A, B под const: (правило 22)",
    "os/os_item_refused.lm2": "класс B (правило 28, 6adc2d133): историческое ожидание «os_item_refused.lm2:4:9»; текст не пишется",
    "os/os_second_block_refused.lm2": "класс C, текст готов (make_c2_texts.py); ожидание до прогона: подстрока «os_second_block_refused.lm2:16:1: a second os block is not supported yet (the program reads one os block)» (было 12:1)",
    "os/os_unselected_invalid.lm2": "запуск 7 без изменений; невыбранная ветвь default переведена, дубль os_one_case не читается (Q10)",
    "native_closure_values.lm2": "класс B: нативный C-вход fn: main (int: argc; @@: argv char) — точка входа программы (вопрос Q15)",
    "child/reserve_values.lm2": "класс B: нативный C-вход fn: main (вопрос Q15)",
    "mail/post_transport.lm2": "класс B: нативный C-вход fn: main (вопрос Q15)",
    "manager/running_values.lm2": "класс B: нативный C-вход fn: main (вопрос Q15)",
    "call/status_transport.lm2": "класс B: нативный C-вход fn: main (вопрос Q15)",
})


BATCH += [  # libraries: class B by Q4 (C ABI, machine export), cards were missing for lib_b, lib_c, lib_m
    ("lib/lib_b.lm2", "B", "библиотека (C ABI): класс B по Q4", "Q4", "—"),
    ("lib/lib_c.lm2", "B", "библиотека (C ABI): класс B по Q4", "Q4", "—"),
    ("lib/lib_m.lm2", "B", "библиотека (машинный экспорт): класс B по Q4", "Q4", "—"),
]

BATCH2 = [  # partia 02 (SONNET-HAIKU-TESTMIG-20261129-10..13; rules 22, 25, 26, 28, 29 ce4d92b17)
    ("os/os_implements.lm2", "A", "правило 22: A и B в const:; ветви os с take_case", "Q10 (правило 28)", "take_case, A, B"),
    ("os/os_signatures_differ.lm2", "A", "разные сигнатуры в ветвях; throws в CODE (правило 4)", "Q10 (правило 28)", "size_case, pair_case, check_case"),
    ("os/os_throws.lm2", "A", "throws в ветвях; run_case с --- и catch", "Q10 (правило 28)", "check_case, run_case"),
    ("os_twins/sub_call_os.lm2", "A", "sub в ветви; состояние sub_call_state (правило 25)", "Q10 (правило 28)", "sub_call_state, tick_case, count_case"),
    ("os_twins/hidden_input_os.lm2", "A", "чтение корневого поля base в теле ветви", "Q10 (правило 28)", "get_case"),
    ("os_twins/hidden_input_unit.lm2", "A", "чтение корневого поля base в теле области", "нет", "get_case"),
    ("os_twins/recursion_os.lm2", "A", "рекурсия в ветви через fact_case (правило 6)", "Q10 (правило 28)", "fact_case"),
    ("os_twins/recursion_unit.lm2", "A", "рекурсия через fact_case (правило 6)", "нет", "fact_case"),
    ("os_twins/root_path_read_os.lm2", "A", "явный State, mix_case в ветвях (правило 26)", "Q10 (правило 28)", "State, mix_case"),
    ("os_twins/root_path_read_unit.lm2", "A", "явный State, mix_case (правило 26)", "нет", "State, mix_case"),
    ("suite/entry_large.lm2", "A", "run_case; вход без изменений", "нет", "run_case"),
    ("suite/entry_negative.lm2", "A", "run_case; вход без изменений", "нет", "run_case"),
    ("os/os_duplicate_refused.lm2", "B",
     "ожидание S1 (Codex LMX-SONNET-DATA-CODE-CLARIFICATION-20261129-01): выбор последнего объявления os_one_case не закрепляется; пины: os_one_case, os_one; ожидание 2 (win) до сверки",
     "S1 (ожидание): os_one_case, os_one, 2", "os_one_case (две области, пины до S1)"),
    ("os/os_bodies.lm2", "B", "вызов более раннего метода ветви в более позднее объявление той же ветви", "Q19, Q10 (правило 28)", "—"),
    ("os/os_callable_result.lm2", "B", "результат метода — callable (fn-заголовок в месте результата)", "Q17", "—"),
    ("os/os_requirements.lm2", "B", "формалы callable: inc: g и op(fn: ...)", "Q17", "—"),
    ("os_twins/callable_value_os.lm2", "B", "callable как значение: os_note: q; node-запись в корень", "Q17, Q18", "—"),
    ("os_twins/callable_value_unit.lm2", "B", "callable как значение в корне; node-запись", "Q17", "—"),
    ("os_twins/calls_unit_below_os.lm2", "B", "вызов метода, объявленного ниже (helper)", "Q18", "—"),
    ("os_twins/calls_unit_below_unit.lm2", "B", "вызов метода, объявленного ниже (helper)", "Q18", "—"),
    ("os_twins/forward_header_os.lm2", "B", "forward-заголовок выше определения", "Q18", "—"),
    ("os_twins/forward_header_unit.lm2", "B", "forward-заголовок выше определения", "Q18", "—"),
    ("os_twins/method_above_os.lm2", "B", "метод выше вызывает метод ниже", "Q18", "—"),
    ("os_twins/method_above_unit.lm2", "B", "метод выше вызывает метод ниже", "Q18", "—"),
    ("os_twins/named_call_below_os.lm2", "B", "именованная Structure вызывает метод ниже; node-запись в корень", "Q18", "—"),
    ("os_twins/named_call_below_unit.lm2", "B", "именованная Structure вызывает метод ниже; node-запись в корень", "Q18", "—"),
    ("os_twins/root_colon_above_os.lm2", "B", "вызов os_bump: 3 выше объявления", "Q18", "—"),
    ("os_twins/root_colon_above_unit.lm2", "B", "вызов os_bump: 3 выше объявления", "Q18", "—"),
    ("os_twins/root_vertical_above_os.lm2", "B", "вертикальный вызов выше объявления", "Q18", "—"),
    ("os_twins/root_vertical_above_unit.lm2", "B", "вертикальный вызов выше объявления", "Q18", "—"),
    ("rr2/unit_rr2_qualified_merge_callable.lm2", "B", "callable-поле Box и merge в методе", "Q17, Q22", "—"),
    ("rr2/unit_rr2_qualified_merge_immutable.lm2", "B",
     "ожидание S1: @: объявления в теле метода (CODE) не закрепляются; пины Integer, Extra, m_case, b, c, d, e и итог 7 до сверки",
     "S1 (ожидание): Integer, Extra, m_case, b, c, d, e", "Integer, Extra, m_case"),
    ("cdoor/define_struct_tm.lm2", "A", "типизированная ссылка @c.L2Tm: t (правило 33, ответ Q20); запись полей t\tm_year := 123; черновик r1 проверен Соннетом по check и run: исполнение не подтверждено (интерпретатор отвечает 3)", "Q20 закрыт правилом 33; исполнение не подтверждено", "run_case"),
    ("sha/sha256_vectors.lm2", "B", "внешний вызов sha256_bytes из другого модуля; формал @: data char", "Q21", "—"),
]
BATCH_NO = {entry[0]: "02" for entry in BATCH2}
ROUND02_TEXTS = [  # translated texts of batch 02 (make_b2_texts.py)
    "os/os_implements.lm2", "os/os_signatures_differ.lm2", "os/os_throws.lm2", "os_twins/sub_call_os.lm2",
    "os_twins/hidden_input_os.lm2", "os_twins/hidden_input_unit.lm2", "os_twins/recursion_os.lm2",
    "os_twins/recursion_unit.lm2", "os_twins/root_path_read_os.lm2", "os_twins/root_path_read_unit.lm2",
    "suite/entry_large.lm2", "suite/entry_negative.lm2", "os/os_duplicate_refused.lm2",
]
ROUND02_COPIES = [  # selfbuild copies with the same code as the batch 02 text
    "os/os_implements.lm2", "os/os_signatures_differ.lm2", "os/os_throws.lm2", "os_twins/sub_call_os.lm2",
    "os_twins/hidden_input_os.lm2", "os_twins/hidden_input_unit.lm2", "os_twins/recursion_os.lm2",
    "os_twins/recursion_unit.lm2", "suite/entry_large.lm2", "suite/entry_negative.lm2",
]


def registry():
    """Rows of the four lists: (list name, row type, source, column 3, column 4, column 5)."""
    rows = []
    for name in LISTS:
        try:
            text = show(f"{LIST_ROOT}/{name}").decode("utf-8")
        except subprocess.CalledProcessError:
            continue
        for line in text.splitlines():
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t") + ["", "", "", ""]
            rows.append((name, parts[0], parts[1], parts[2], parts[3], parts[4]))
    return rows


def registration_of(rel, rows):
    found = [f"{name}: строка «{kind}», колонка входа без имени (третья колонка — ожидаемый код)"
             for name, kind, source, *_ in rows if source == rel]
    return "; ".join(found) if found else "не зарегистрирован"


def expected_of(rel, rows):
    out = []
    for name, kind, source, col3, col4, col5 in rows:
        if source != rel:
            continue
        if kind == "refuses":
            out.append(f"{name}: отказ, подстрока «{col3}», режим {col4}")
        elif kind == "links":
            out.append(f"{name}: владелец, код {col3}, режим {col4}, библиотеки {col5}")
        else:
            out.append(f"{name}: {TYPE_RU.get(kind, kind)}, код {col3}, режим {col4}")
    return "; ".join(out) if out else "не зарегистрирован"


FORM_PATTERNS = {
    "fn": re.compile(r"^\s*fn:\s"),
    "sub": re.compile(r"^\s*sub:\s"),
    "sendMessage": re.compile(r"sendMessage"),
    "receiveMessage": re.compile(r"receiveMessage"),
    "fncall": re.compile(r"fncall"),
    "private": re.compile(r"^\s*private:"),
    "call": re.compile(r"(^|[^A-Za-z_.])call[ (]"),
    "data\\": re.compile(r"(^|[^A-Za-z_])data\\"),
}


def forms_of(text):
    out = []
    for name, pat in FORM_PATTERNS.items():
        hits = []
        for n, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue
            if pat.search(line):
                hits.append(n)
        if hits:
            out.append(f"{name} {','.join(str(h) for h in hits)}")
    return "; ".join(out) if out else "нет"


def apply_edits(path, data):
    lines = data.decode("utf-8").split("\n")
    applied = []
    for number, old, new in EDITS[path]:
        assert lines[number - 1] == old, (path, number, lines[number - 1])
        lines[number - 1] = new
        applied.append((number, old, new))
    return "\n".join(lines).encode("utf-8"), applied


def predef_consumers():
    rows = []
    for tree in ("dev/l2src_sandbox", "l2src"):
        text = git_bytes("grep", "-n", "-I", "-E", r'predef: *"l2src/tests/', BASE, "--", f"{tree}/*").decode("utf-8")
        for line in text.splitlines():
            _, _, rest = line.partition(":")
            file_path, _, rest2 = rest.partition(":")
            lineno, _, content = rest2.partition(":")
            rows.append((file_path, lineno, content.strip()))
    return rows


# -23 (Sonnet): the cause is written as "интерпретатор не исполняет: ..." (native is not checked).
# Each cause is the one of the first refusing prefix (rework/att/bisect.py), except where noted.
UNSUPPORTED_NOTE = {
    "bits/bit_values.lm2": "беззнаковые значения (формал unsigned и значение времени выполнения)",
    "cdoor/c_call_one_actual.lm2": "скалярные ссылки @Тип: имя значение",
    "cdoor/c_call_one_actual_root.lm2": "скалярная ссылка @char: s в строке 6 (префикс до неё проходит)",
    "cdoor/define_struct_tm.lm2": "define: в строке 7 (с struct и с int, с шапкой и без неё дают 3)",
    "os/os_select_only.lm2": "блок os: (ответ 3 и без вызова)",
    "os/os_walk_values.lm2": "блок os: (первый отказ префикса, строка 10)",
    "os/os_signatures_differ.lm2": "блок os: (первый отказ префикса, строка 6)",
    "os/os_throws.lm2": "блок os: (первый отказ префикса, строка 3)",
    "os/os_implements.lm2": "блок os: (первый отказ префикса, строка 12)",
    "os_twins/sub_call_os.lm2": "блок os: (первый отказ префикса, строка 7)",
    "os_twins/hidden_input_os.lm2": "блок os: (первый отказ префикса, строка 5)",
    "os_twins/recursion_os.lm2": "блок os: (первый отказ префикса, строка 4)",
    "os_twins/root_path_read_os.lm2": "блок os: (первый отказ префикса, строка 10)",
    "os_twins/root_path_read_unit.lm2": "голое имя Structure State как фактический аргумент вызова mix_case и os_mix (код 5; при целочисленном формале код 4)",
}

PASSED_RUN = {"os_twins/sub_call_unit.lm2", "os_twins/hidden_input_unit.lm2", "os_twins/recursion_unit.lm2",
              "suite/entry_large.lm2", "suite/entry_negative.lm2"}


def rework_note(path):
    """Rules 9 and 36 (509351e06): a const: area in R0 code (or in an os branch) is a declaration in DATA now."""
    if path in UNSUPPORTED_NOTE:
        return "; разбор да, исполнение не подтверждено; интерпретатор не исполняет: " + UNSUPPORTED_NOTE[path] + " (-23, receipt-rework-23.md)"
    for root in ("batches/01", "batches/02"):
        f = OUT / root / LIST_ROOT / path
        if f.exists():
            text = f.read_text(encoding="utf-8").split("\n")
            if any(l.startswith("@: ") for l in text) and not any(l.strip() == "const:" for l in text):
                if path in PASSED_RUN:
                    return "; переделано по правилам 9, 14 и 36: разбор да; интерпретатор прошёл (-20)"
                return "; переделано по правилам 9, 14 и 36: разбор да, исполнение не подтверждено"
    return ""


def position_notes():
    """New refusal positions after the DATA form (rework/positions.tsv)."""
    notes = {}
    f = HERE_REWORK / "positions.tsv"
    if f.exists():
        for row in f.read_text(encoding="utf-8").split("\n")[1:]:
            parts = row.split("	")
            if len(parts) >= 5:
                rel = parts[0].split("/tests/", 1)[1]
                notes["tests/" + rel] = f"{parts[3]}:{parts[4]}"
    return notes


HERE_REWORK = OUT.parent / "rework" if False else Path(__file__).resolve().parent / "rework"


def main():
    global POSITIONS
    POSITIONS = position_notes()
    rows = registry()
    cards = []
    counts = {}
    for path, cls, reason, questions, area in BATCH + BATCH2:
        rel = f"{LIST_ROOT}/{path}"
        data = show(rel)
        text = data.decode("utf-8")
        counts[cls] = counts.get(cls, 0) + 1
        writes = [n for n, _, new in EDITS.get(path, []) if ":=" in new]
        forms = forms_of(text)
        if writes:
            forms += f"; запись в объявленное место (правило 11) {','.join(str(n) for n in writes)}"
        if "tests/" + path in POSITIONS:
            forms += f"; позиция после переделки {POSITIONS['tests/' + path]} (ожидание до прогона)"
        if path in COMMENT_NOTES:
            forms += f"; {COMMENT_NOTES[path]}"
        cards.append({
            "path": rel,
            "base_sha256": sha(data),
            "registration": registration_of(path, rows),
            "expected": expected_of(path, rows),
            "forms": forms,
            "class": cls,
            "area_names": area,
            "question": questions + rework_note(path),
            "batch": BATCH_NO.get(path, "01"),
        })
    with (OUT / "cards.tsv").open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "base_sha256", "registration", "expected", "forms", "class",
                                                    "area_names", "question", "batch"], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(cards)

    batch_lines = []
    for path in EDITS:
        data = show(f"{LIST_ROOT}/{path}")
        out, applied = apply_edits(path, data)
        target = OUT / "batches/01" / LIST_ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(out)
        batch_lines.append((f"{LIST_ROOT}/{path}", sha(data), sha(out), len(applied)))

    # texts written by make_b0_texts.py (rule 9: area under const:), read back from the batch folder
    for path in ("cdoor/c_call_one_actual.lm2", "bits/bit_values.lm2", "os_twins/sub_call_unit.lm2",
                 "os/os_select_only.lm2", "os/os_walk_values.lm2", "rr2/unit_rr2_qualified_merge_root.lm2",
                 "bits/bit_mixed_refused.lm2", "bits/bit_reference_refused.lm2", "os/os_unknown_name_refused.lm2",
                 "os/os_branch_head_refused.lm2", "os/os_branch_twice_refused.lm2",
                 "os/os_implements_refused.lm2", "os/os_second_block_refused.lm2",
                 "os/os_unselected_invalid.lm2"):
        data = show(f"{LIST_ROOT}/{path}")
        written = (OUT / "batches/01" / LIST_ROOT / path).read_bytes()
        batch_lines.append((f"{LIST_ROOT}/{path}", sha(data), sha(written), "правка по правилу 9 (make_b0_texts.py)"))

    for path in ROUND02_TEXTS:
        data = show(f"{LIST_ROOT}/{path}")
        written = (OUT / "batches/02" / LIST_ROOT / path).read_bytes()
        batch_lines.append((f"{LIST_ROOT}/{path}", sha(data), sha(written), "партия 02 (make_b2_texts.py)"))

    consumers = predef_consumers()
    with (OUT / "predef-consumers.tsv").open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\ttext\n")
        for file_path, lineno, content in consumers:
            handle.write(f"{file_path}\t{lineno}\t{content}\n")

    receipt = [
        "# Расписка Haiku: пакет 01 переноса тестов (tests/l2)",
        "",
        "Request ID: SONNET-HAIKU-TESTMIG-20261129-01 и -02; правила: коммит " + RULES + ".",
        f"База: коммит {BASE}. Ревизия описи: {REVISION}.",
        "Прогонов, сборок и коммитов не было. Пишет только dev/test_migration/haiku/.",
        "",
        "## Карточки (cards.tsv)",
        "",
    ]
    for cls, label in (("A", "текст готов"), ("B0", "корневой вход, группа B0"), ("B", "класс B"),
                       ("C", "отрицательный тест"), ("E", "не зарегистрирован")):
        receipt.append(f"- класс {cls} ({label}): {counts.get(cls, 0)}")
    receipt += ["", "## Тексты партии (batches/01)", "", "| путь в репозитории | SHA-256 исходника (база) | SHA-256 текста | правок |",
                "| --- | --- | --- | ---: |"]
    for path, base_hash, out_hash, n in batch_lines:
        receipt.append(f"| {path} | {base_hash} | {out_hash} | {n} |")
    receipt += ["", "## Пары части 6 (batches/06/selfbuild/tests/, сведённые пары)", "",
                "| путь | SHA-256 текста |", "| --- | --- |"]
    for sb in ("bits/bit_values.lm2", "cdoor/c_call_one_actual.lm2", "os/os_select_only.lm2", "os_twins/sub_call_unit.lm2",
               "os/os_walk_values.lm2", "bits/bit_mixed_refused.lm2", "bits/bit_reference_refused.lm2",
               "os/os_unknown_name_refused.lm2", "os/os_branch_head_refused.lm2", "os/os_branch_twice_refused.lm2",
               "os/os_implements_refused.lm2",
               "os/os_second_block_refused.lm2", "os/os_unselected_invalid.lm2"):
        target = OUT / "batches/06/selfbuild/tests" / sb
        receipt.append(f"| selfbuild/tests/{sb} | {sha(target.read_bytes())} |")
    for sb in ROUND02_COPIES:
        target = OUT / "batches/06/selfbuild/tests" / sb
        receipt.append(f"| selfbuild/tests/{sb} | {sha(target.read_bytes())} |")
    receipt += ["", "## Файлы расписки", ""]
    for name in ("cards.tsv", "predef-consumers.tsv", "consumers.md", "questions.md", "make_batch01.py", "make_b0_texts.py",
                 "make_c_texts.py", "make_c2_texts.py", "make_b2_texts.py", "make_selfbuild_walk.py",
                 "walk_predef.py", "reach-predef.tsv", "reach-predef-summary.txt", "pairs06.py", "pairs-06.md"):
        path = OUT / name
        if path.exists():
            receipt.append(f"- {name}: {sha(path.read_bytes())}")
    receipt += ["", f"Строк predef в l2src/tests из деревьев: {len(consumers)} (файл predef-consumers.tsv)."]
    (OUT / "receipt-01.md").write_text("\n".join(receipt) + "\n", encoding="utf-8", newline="\n")
    print("cards", len(cards), counts, "batch files", len(batch_lines), "predef rows", len(consumers))


if __name__ == "__main__":
    main()
