# Working tool of coder: the witness of the slice P0/MIX A1, with every hash read from the file it names (a hash typed
# by hand may be wrong).   python -I a1_witness.py REPO OUT
import hashlib
import io
import sys

repo, out = sys.argv[1:3]
S = repo + "/build2/coder-grammar-20261127/stage-p0a1-02/"
T = repo + "/selfbuild/"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


TEXT = u"""# Запись состояния и шаг потока общего P0: срез P0/MIX A1 (28 ноября 2026 года)

Ведущий `coder`. Приоритет автора (через Sol, `SOL-CODER-P0-MIX-PYTHON-PRIORITY-20261128`): подготовка общего P0 для
Cursor/MIX и `py.*`. План — [следующий срез общего P0](../../../next_core_tasks_v3.md#p0-mix-python-priority-20261128),
пункт 1: выделить в общем P0 договор чтения источника и продолжения. Договор —
[Cursor/MIX](../../../docs/com.mtk.map/p0/README.md#p0-mix-parser-contract): один общий парсер, без отдельных путей; у
`lm_p0_parse_stream` выделить сохраняемое состояние продолжения. Дизайн разграничения согласован Sol до кода (запрос
`CODER-DESIGN-P0MIX-20261128`, ответ `SOL-CODER-P0MIX-DESIGN-REVIEW-20261128`): порядок внутри среза A1 → A2 → A3 → A4;
A1 принимается и публикуется отдельно, если входы файла и буфера, деревья, диагностика и регистры границ совпали с
базой. База: набор `coder-p108` (`006a6ae33`).

## Норма

- План, пункт 1 (выше), и договор Cursor/MIX (выше).
- До среза состояние потока — десять локальных переменных одной функции `lm_p0_parse_stream`: позиция в источнике,
  номер строки, стек отступов, стек форм, отложенный разделитель, отложенный MIX, событие и три признака. Остановить
  автомат на границе и продолжить было нельзя: функция читала один буфер до конца.

## Что сделано

Только запись состояния и шаг. Вход остаётся целым буфером; никакой читатель не объявляет источник незавершённым,
ответа `need more` нет — это A2.

- **Запись `LmP0StreamState`** в заголовке P0, который пишет сборка (`tools/build.lm2`): десять полей — `offset`,
  `line`, `indent_stack`, `stack`, `pending`, `pending_mix`, `event`, `has_last_physical_level`, `group_base_set`,
  `last_physical_level`.
- **`p0_parser.lm2`:**
  - `lm_p0_parse_stream_load` — десять членов записи в параметры-выходы; пять чтений указателей приведены к типу;
  - `lm_p0_parse_stream_leave` — записывает десять значений в запись и отвечает кодом выхода шага;
  - `lm_p0_stream_state_new` — исходная инициализация потока с локальными переменными, включая пять начальных
    значений (позиция 0, строка 1, три признака 0), затем запись их в запись;
  - `lm_p0_stream_state_delete` — освобождает то, что держит запись, и саму запись;
  - `lm_p0_parse_stream_step` — одна итерация потока: текст исходной итерации без переписывания, на один уровень
    меньше отступа; выходы — 0 (диагностика поставлена), 2 (конец источника), 1 (дальше);
  - `lm_p0_parse_stream` — создаёт запись, выполняет шаги до конца, затем то, что стояло в конце (сброс
    отложенного MIX, разрешение отложенного разделителя), и освобождает запись.
- Операторы и их порядок — исходные. Запись между шагами — точное состояние автомата на возвращаемой границе.

## Границы среза

1. Вход только целый буфер. Файл читается целиком и передаётся байтами в `lm_p0_parse_bytes_observed`: один путь для
   файла и для буфера.
2. Граница возврата — только между шагами. Внутри шага значения держатся в локальных переменных и перезаписываются
   в запись на каждом выходе.
3. Квадратная ветка, дерево, диагностика и координаты не менялись.

## Проверки (ожидания записаны до запуска)

Условие приёмки — совпадение с базой по входам, деревьям, диагностике и регистрам границ. Сценарий — легкие проверки
`g1a_light.sh` и hosted sweep (`a1_checks.sh`), 16:25–16:29, кандидат против базы `coder-p108`. Ожидание каждой
строки: равно базе.

| Проверка | Результат (кандидат против базы) | Расписка (`p0mix-a1/a1-02/`) |
| --- | --- | --- |
| `parser-suite` | PARSER-SUITE 603 cases, 0 failed; база 603, 0 failed | `light/ps-candidate/` |
| `parser-bounds` | PARSER-BOUNDS cases 507, rows 545, nested 100, empty 83, multiline 46, mix 79, failed 0; база — те же числа | `light/pb-candidate/` |
| Корпус, база против кандидата (`p0 FILE` / `flags` / `nodes`) | SAME 1794, DIFFERENT 0 | `light/p0-same.out` |
| Деревья собственных исходников | 2023 файлов: SAME 2023 (приняты обоими 1886, отвергнуты обоими 137), DIFFERENT 0 | `light/tree-same.out` |
| Деревья исходников `docs` | 2702 файлов: SAME 2702 (приняты обоими 2636, отвергнуты обоими 66), DIFFERENT 0 | `light/tree-same-docs.out` |
| Реестр ограниченных форм | 598 случаев, строки всех случаев равны базе, bad 0 | `light/bounds-diff.out` |
| 26 проб среза 1a | SAME 26, DIFFERENT 0 | `light/probes.out` |
| Размещённый frontend вручную с закреплёнными частями: 201 исходник со строковым литералом | SAME 201, DIFFERENT 0 | `hosted-sweep.out` |

Входы, деревья, диагностика (принято или отвергнуто, с тем же сообщением) и регистры границ совпали с базой.
Широкие проверки набора (самопроверки ядра, набор графа, полный список, `bootstrap quick`, сравнение поколений)
запускаются после публикации на копии стадии по [политике компонентной сборки](../../../to_fable2_fast_build.md) и
записываются отдельным коммитом.

## Расписки

Кандидат: стадия `build2/coder-grammar-20261127/stage-p0a1-02`, метка `coder-p0a102`, собран от набора `coder-p108`
(инструмент `f4163c7e`, frontend `0cff2916`, runtime `5df9544c` / `43499c91`). Цепочка `p0mix-a1/a1-02/chain.out`,
16:12–16:25: rt02 равен rt01 байт в байт.

| Производитель | SHA-256 |
| --- | --- |
| Инструмент `coder-p0a102-tool01/lmxtool-tool.exe` | `@@TOOL@@` |
| Frontend `coder-p0a102-feh01/l2trans.exe` | `@@FE@@` |
| Runtime `coder-p0a102-rt02/driver.o` (равен объекту от `0cff2916`) | `@@RT@@` |
| Runtime `coder-p0a102-rt02/driver-observe.o` | `@@RTO@@` |
| Graph `coder-p0a102-graph02/graph_trans-prod.exe` | `@@GRAPH@@` |

Манифест: 1936 файлов, sha `@@MANIFEST@@`, дерево и стадия равны. Исходники среза (sha256):
`selfbuild/src/l2src/p0_parser.lm2` — `@@P0@@`; `selfbuild/tools/build.lm2` — `@@BUILD@@`;
`selfbuild/inputs.sha256` — `@@MANIFEST@@`.

## История сборки

- Первый кандидат `coder-p0a101` (стадия `stage-p0a1-01`, цепочка 16:04–16:07) остановлен на компиляции
  `p0_parser.lm2`: `5697:145: assignment value has unknown type` — член-указатель новой записи (`state\stack`)
  передавался аргументом прямо; модуль приводит такие чтения к типу. Во второй форме значения читаются в локальные
  переменные шага и записываются обратно на каждом выходе. Стадия `stage-p0a1-01` оставлена как остановленная и не
  используется.
- При сверке первого черновика с оригиналом найден ещё один его дефект: не были заданы пять начальных значений
  потока. Второй генератор берёт их из текста оригинала.
- Черновик делает рабочий инструмент `a1_make_step.py` из копии опубликованного модуля; черновики — в
  `build2/coder-grammar-20261127/p0mix-a1/draft/`.

## Что этим не заявлено

- Вход с незавершённым источником, ответ `need more`, состояние внутри шага и фаза прочитанного префикса — A2.
- `py.*` по границам `c.*` — A3; контроли графа и MIX — A4.
- Круговой проход исходника (`p0 FILE print`) — отдельная работа общей грамматики.
"""

values = {
    "@@TOOL@@": sha(S + "coder-p0a102-tool01/lmxtool-tool.exe"),
    "@@FE@@": sha(S + "coder-p0a102-feh01/l2trans.exe"),
    "@@RT@@": sha(S + "coder-p0a102-rt02/driver.o"),
    "@@RTO@@": sha(S + "coder-p0a102-rt02/driver-observe.o"),
    "@@GRAPH@@": sha(S + "coder-p0a102-graph02/graph_trans-prod.exe"),
    "@@MANIFEST@@": sha(T + "inputs.sha256"),
    "@@P0@@": sha(T + "src/l2src/p0_parser.lm2"),
    "@@BUILD@@": sha(T + "tools/build.lm2"),
}
if values["@@MANIFEST@@"] != sha(S + "inputs.sha256"):
    raise SystemExit("the manifest of the tree and of the stage differ")
for token, value in values.items():
    TEXT = TEXT.replace(token, value)
if "@@" in TEXT:
    raise SystemExit("a token is left")
io.open(out, "w", encoding="utf-8", newline="\n").write(TEXT)
print("written %s" % out)
for token, value in values.items():
    print("  %s %s" % (token.strip("@"), value))
