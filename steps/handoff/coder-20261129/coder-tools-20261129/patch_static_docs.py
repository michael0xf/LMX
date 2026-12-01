"""Docs of the static phase: tools/lmx_dev/USAGE.md and README.md (the package's out/ copies).

    python patch_static_docs.py <package-root>
"""
import io
import sys
from pathlib import Path


def patch(path: Path, edits, guard):
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    if guard in text:
        raise SystemExit("already patched: " + path.name)
    for old, new in edits:
        if text.count(old) != 1:
            raise SystemExit("%s: anchor found %d times: %r" % (path.name, text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("patched", path.name)


SECTION = """## Фаза static: hosted L2 CHECK исходника

`check_file(file, phase="static")` проверяет исходник **без выхода**: hosted FE
принимает слово `--check-only` (последнее слово опций, сразу перед источником) и
проходит общий семантический анализ, которым начинается перевод: разбор P0,
`lm_compiler_check_body`, проверку имён, providers и библиотеки, правила
machine-модуля — той же процедурой, которой начинается выдача модуля. Backend COUNT
и выдача не выполняются: L1, заголовок и временный файл не создаются, C не
компилируется, ничего не исполняется.

Покрытие — **hosted L2 CHECK одного `.lm2` исходника в контексте программы**. Это не
нормативный `sys\\check`/`sys\\checkL3` языка (они требуют чистого графа и экспорта
проверщика ядра) и не GraphTool `check` (его прежний preflight). Вне фазы остаются:
контекст библиотеки (`--library` с `--construct` или `--machine`, `--provider`, parts)
— сервис его не передаёт, поэтому модуль, который сборка переводит с `--library`,
здесь проверяется как код программы; backend COUNT и выдача L1; C-компилятор;
исполнение.

Фаза включается **только явно**, для производителя, у которого есть это слово:

```json
"static": true,
"operations": {
  "check:static": {
    "description": "The common semantic analysis of one .lm2 source in program context, before the backend's COUNT and emission; not the normative sys\\\\check.",
    "argv": ["{fe}", "0", "entry", "0", "--", "--check-only", "{source}"],
    "cwd": "{stage}/src", "timeout": 300, "suffixes": [".lm2"],
    "achieved_phase": "hosted L2 CHECK", "hosted_exit_adapter": "hosted-check-v1"
  }
}
```

`"static": true` стоит и в самой связке. Принятый комплект W3 и всякая связка без
объявления отвечают `unavailable/notRun` до запуска процесса: у их FE слова нет.
Объявление входит в закреплённый хеш содержимого (`effectiveHash`), поэтому после
него нужен новый permit; связка ничего не наследует от `accepted`, а связка без
объявления хешируется как прежде. Из service принимаются только имя файла и имя
связки: argv, путь или команду клиент задать не может. `status` показывает
`static: true|false` каждой связки.

Адаптер `hosted-check-v1` и доказательства вердикта описаны в разделе «Логи, отмена
и достоверность результата». Реальные пробы лежат в `tests/probes/`: `valid.lm2`
(проходит), `static_refused_type.lm2` и `static_refused_name.lm2` (допустимы для P0,
отказаны CHECK), `static_marker.lm2` (программа, которая при запуске пишет файл-метку),
`outside_c_level.lm2` (проходит hosted CHECK, а C-компилятор отказывает: что вне
фазы), `static_machine.lm2` (machine-модуль для командной строки самого FE).

Командная строка самого FE принимает и контекст перевода:
`l2trans --library --machine NAME ... --check-only <source.lm2> [<part.lm2> ...]`
(так же `--construct NAME`, `--provider NAME ...`); порядок и проверки те же, что у
перевода. Слова, просящие выход, проекцию, обход или тестовую инструментацию
(`--header`, `--primitive-profile`, `--walk-methods`, `--snap-touch`), с ним
отвергаются. Так ведущий проверяет модуль в его настоящем режиме; сервис в этом срезе
передаёт только контекст программы.
"""


def main():
    dev = Path(sys.argv[1]) / "out/tools/lmx_dev"

    patch(dev / "USAGE.md", [
        (r'''- `check_file(file, phase="static")` сейчас возвращает `unavailable/notRun`:
  отдельного нормативного CLI `sys\check` нет. Не выдавай перевод за этот этап.
''', r'''- `check_file(file, phase="static", closure="")` — hosted L2 CHECK одного `.lm2`
  исходника в контексте программы: разбор P0 и общий семантический анализ FE
  до backend COUNT и выдачи (имена, типы, вызовы, providers). Backend COUNT и
  выдача не выполняются: без L1, без C, без исполнения. Это **не** нормативный
  `sys\check`/`sys\checkL3`; контекст библиотеки (`--library --machine`) фаза не
  передаёт. Работает только там, где выбранная связка сама объявила фазу
  (`"static": true` для FE со словом `--check-only`); иначе `unavailable/notRun`.
'''),
        (r'''& $lmxDevPython $lmxDevEntry check path/to/file.lm2 --phase syntax
''', r'''& $lmxDevPython $lmxDevEntry check path/to/file.lm2 --phase syntax
& $lmxDevPython $lmxDevEntry check path/to/file.lm2 --phase static --closure NAME
'''),
        (r'''Имена связок, их роли и допуск текущим permit показывает `service_status()` →
`closures`.''', r'''Имена связок, их роли, объявление `static` и допуск текущим permit показывает
`service_status()` → `closures`.'''),
    ], "hosted L2 CHECK")

    patch(dev / "README.md", [
        (r'''| `check_file(file, phase="static")` | `check file.lm2 --phase static` | Пока `unavailable`: отдельного нормативного CLI нет |
''', r'''| `check_file(file, phase="static", closure="")` | `check file.lm2 --phase static [--closure NAME]` | Hosted L2 CHECK `.lm2` исходника (FE `--check-only`); только в объявившей его связке |
'''),
        (r'''за `sys\check`. Ошибка компилятора возвращается как отказ, а недоступная фаза —
как `notRun`. `bootstrap quick` не используется под именем smoke.
''', r'''за `sys\check`. Ошибка компилятора возвращается как отказ, а недоступная фаза —
как `notRun`. `bootstrap quick` не используется под именем smoke. `static` — hosted
L2 CHECK исходника в контексте программы, не нормативный `sys\check` (раздел
«Фаза static»).
'''),
        (r'''- Шаблоны `check:syntax`/`check:translate`, адаптер `p0-v1`, lock, permit и каталоги
  запусков общие:''', r'''- Шаблоны `check:syntax`/`check:translate`/`check:static`, адаптеры, lock, permit и каталоги
  запусков общие:'''),
        (r'''- `bootstrap:smoke` и `bootstrap:selfHost` выполняются только на `accepted`;
  `check:static` остаётся `unavailable`.
''', r'''- `bootstrap:smoke` и `bootstrap:selfHost` выполняются только на `accepted`;
  `check:static` работает лишь в связке, которая объявила его сама (`"static": true`).
'''),
        (r'''Границы. Читаемое producer вне стадии (системные заголовки, внешние include) не
отслеживается. Собственные операции, smoke и сборочные producers для кандидата не
регистрируются. Реальный standalone static отсутствует; когда он появится, его
подключают новым ключом `check:*` в общей конфигурации со своим адаптером, а не argv
в связке. Уже запущенные''', r'''Границы. Читаемое producer вне стадии (системные заголовки, внешние include) не
отслеживается. Собственные операции, smoke и сборочные producers для кандидата не
регистрируются. Фаза `check:static` — общий шаблон с адаптером `hosted-check-v1`,
а не argv связки; она включается только объявлением самой связки (раздел «Фаза
static»). Уже запущенные'''),
        (r'''## Правила и границы индекса
''', SECTION + '''
## Правила и границы индекса
'''),
        (r'''На Windows child создаётся suspended, помещается в Job Object и только затем
''', r'''Адаптер `hosted-check-v1` (фаза `static`) различает процесс и логический выход так
же: процесс — выход драйвера, логический — ответ самого FE. `passed` требует
процесс 0, одну итоговую строку драйвера и чистый лог; `rejected` — процесс 1,
логический выход 1, единственную неуспешную проверку `[exit]` и расположенные ровно
на проверяемом файле диагностические строки (или отказ P0); в ответе такие строки
несут `phase: static`, строки P0 — `syntax`. Другой код, строка о другом файле, `internal:`, нехватка памяти, неразобранная строка или файл,
оставленный процессом, — `protocolError`/`crash`, а не отказ файла. Перед запуском
перечисляются деревья, где мог бы появиться файл (`{run}` и `stage/src` —
рекурсивно, каталог источника — один); один путь двумя написаниями — одно дерево.
Файл, который процесс добавил, изменил или удалил там, виден в `writtenFiles`.

На Windows child создаётся suspended, помещается в Job Object и только затем
'''),
        (r'''build2/lmx_dev/venv/Scripts/python.exe -m unittest tools.lmx_dev.tests.test_services tools.lmx_dev.tests.test_closures -v
''', r'''build2/lmx_dev/venv/Scripts/python.exe -m unittest tools.lmx_dev.tests.test_services tools.lmx_dev.tests.test_closures tools.lmx_dev.tests.test_static -v
'''),
        (r'''**Реальные пробы 2026-11-24, выполнены ведущим в единственном конвейере:**
''', r'''`test_static` на тех же fixture-процессах проверяет фазу `static`: недоступную фазу
старой конфигурации; отказ до процесса для связки без объявления (и для `accepted`
без него); отсутствие наследования объявления; булев вид объявления и его место в
хеше содержимого (связка без объявления хешируется как прежде; объявление при
открытом окне делает permit чужим); проход с командой FE `--check-only` и без
записи; отказ только при полном составе доказательств; восемь видов exit 1 без
доказательств (в том числе FE без слова, `internal:`, нехватка памяти, инвариант,
две ошибки драйвера, молчание, чтение источника); решение по одному логу; файл,
оставленный в трёх местах, удалённый файл и источник внутри стадии (её глубокая
охрана); выход 0 с неготовым логом; crash и чужой код; только
`.lm2`; закрытое окно и занятый lock; CLI с его кодом возврата; неизменный
`translate`; описание инструмента MCP. Реальные пробы `static` с FE, в котором есть
слово `--check-only`, — `tests/probes/static_*.lm2`; расписки ведущего: [не заполнено].

**Реальные пробы 2026-11-24, выполнены ведущим в единственном конвейере:**
'''),
    ], "## Фаза static")


if __name__ == "__main__":
    main()
