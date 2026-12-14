# Воспроизведение примеров ревью Astra

Приложение к [ревью от 7 декабря 2026 года](2026-12-07-astra-kernel-draft.md).
Исходники проверены на `5e2e19bf78e7f7fa4b7a48f4cf4ef92daf222137`;
в базе патча `adce52b67be64798a4ee6c22a072318f54cd3bd1` код не изменён.

Все приведённые результаты относятся к **анализу исходника и выдаче C**.
C-компилятор и полученная программа не запускаются. Команда ниже держит C
в памяти и не пишет результаты в дерево исходников.

## Одна команда для основных различающих проб

Запускать из корня репозитория в проверяемой ревизии. Команда показывает фазу
отказа и короткие свидетельства выдачи. `C_EMITTED` не означает, что форма верна:
для ошибочных actuals и арифметики именно такой допуск является дефектом.

```bash
python -B - <<'PY'
from pathlib import Path
import sys

sys.path.insert(0, "lmx-dev/bootstrap")

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")

ACTUALS = r"""Probe:
    arg:
        int: x
        return: int
        f:
            return: x
    top:
        return: size_t
        run:
            return: EXPRESSION
"""

POINTER = r"""Probe:
    @int: p 0
    return: size_t
    run:
        return: EXPRESSION
"""

CALLEE = r"""include: "<math.h>"
Probe:
    worker:
        int: x
        return: int
        work:
            return: x + 1
    caller:
        return: double
        run:
            return: EXPRESSION
"""

AXIS = r"""Probe:
    [4294967295U + 2U]int: a
    return: int
    run:
        return: 0
"""

LEXICAL = r"""Probe:
    int: x
    return: int
    f:
        return: x
    run:
        x := 7
        return: f()
"""


def translate(label, source, entry_path, *, axis=False, callback=False):
    phase = "analyze"
    try:
        program = analyze(
            [(label + ".lm2", source)],
            entry=entry_path,
            target_os="linux",
        )
        if axis:
            print(label, "extent", program.roots[0].fields["a"].type.extent)
        entry = resolve(program.roots[0], entry_path, program)
        phase = "validate_entry"
        validate_entry(program, entry)
        phase = "Backend.compile"
        output = Backend(program, ABI).compile(entry, [])
        print(label, "C_EMITTED")
        if axis:
            print("  wrong_extent_in_C", "4294967297" in output)
        for line in output.splitlines():
            text = line.strip()
            if (
                ("size_t v_" in text and "= sizeof(" in text)
                or ("= call_l_Probe_worker_work_" in text)
                or ("= sqrt(" in text)
                or ("= call_l_Probe_f_" in text)
            ):
                print(" ", text)
        if callback:
            print("  callbacks_enabled", "#define LMX_CALLBACKS 1" in output)
            print(
                "  canonical_mutex_in_C",
                "pthread_mutex_lock(&context->canonical->gate)" in output,
            )
    except BootstrapError as error:
        print(label, "REJECTED", phase, str(error))


for number, expression in enumerate((
    r"arg\f(1; 2)",
    r"c.sizeof(arg\f(1; 2))",
    r"arg\f(wrong := 1)",
    r"c.sizeof(arg\f(wrong := 1))",
), 1):
    translate(
        "actuals_" + str(number),
        ACTUALS.replace("EXPRESSION", expression),
        r"Probe\top\run",
    )

for number, expression in enumerate((
    "p + p", "c.sizeof(p + p)",
    "p + 1.5", "c.sizeof(p + 1.5)",
), 1):
    translate(
        "pointer_" + str(number),
        POINTER.replace("EXPRESSION", expression),
        r"Probe\run",
    )

translate("axis", AXIS, r"Probe\run", axis=True)

for number, expression in enumerate((
    r"worker\work(41)", r"(worker\work)(41)",
    "c.sqrt(81.0)", "(c.sqrt)(81.0)",
    r"(@worker\work)(41)",
), 1):
    translate(
        "callee_" + str(number),
        CALLEE.replace("EXPRESSION", expression),
        r"Probe\caller\run",
    )

translate("lexical", LEXICAL, r"Probe\run")

fixture = Path("lmx-dev/bootstrap/tests/fixtures/native_callback_sync.lm2")
translate(
    "callback", fixture.read_text(encoding="utf-8"),
    r"probe\run", callback=True,
)
PY
```

<a id="probe-1"></a>
## 1. Сопоставление actuals в невычисляемом операнде

Для шаблона `ACTUALS` меняется только выражение последнего `return:`.

| Метка | Выражение | Наблюдение на базе ревью |
| --- | --- | --- |
| `actuals_1` | `arg\f(1; 2)` | `validate_entry`: `too many actual arguments` |
| `actuals_2` | `c.sizeof(arg\f(1; 2))` | C выдан: `size_t v_2 = sizeof(int);` |
| `actuals_3` | `arg\f(wrong := 1)` | `validate_entry`: `unknown named argument 'wrong'` |
| `actuals_4` | `c.sizeof(arg\f(wrong := 1))` | C выдан: `size_t v_2 = sizeof(int);` |

После исправления неверный вызов отвергается в обоих контекстах. Проверка допуска
не должна превращаться в исполнение операнда `sizeof`.

Места: [flow.py](../bootstrap/flow.py), C-call ветка;
[compiler.py](../bootstrap/compiler.py), `Body.type_of(call)` и выдача `sizeof`;
[model.py](../bootstrap/model.py), общий `match_actuals`.

<a id="probe-2"></a>
## 2. Арифметика указателей в том же контексте

| Метка | Выражение | Наблюдение на базе ревью |
| --- | --- | --- |
| `pointer_1` | `p + p` | `Backend.compile`: `pointer arithmetic requires an integer offset or a pointer difference` |
| `pointer_2` | `c.sizeof(p + p)` | C выдан: `size_t v_1 = sizeof(ptrdiff_t);` |
| `pointer_3` | `p + 1.5` | Тот же отказ `Backend.compile` |
| `pointer_4` | `c.sizeof(p + 1.5)` | C выдан: `size_t v_1 = sizeof(int *);` |

`analyze` и `validate_entry` проходят во всех четырёх вариантах. Общий анализ
должен отвергать недопустимые операнды до выбора способа выдачи C.

Места: [semantic.binary_result](../bootstrap/semantic.py),
[compiler.py](../bootstrap/compiler.py), `Body.type_of(binary)` и
`Body.expression(binary)`.

<a id="probe-3"></a>
## 3. Unsigned-выражение в размере TYPE

Проба `axis` принимает `[4294967295U + 2U]int`, печатает:

```text
axis extent (4294967297,)
axis C_EMITTED
  wrong_extent_in_C True
```

Для `lp64` оба операнда имеют тип `uint`, 32 бита, поэтому результат до
контекстного преобразования размера должен быть **1**. Это ожидаемый результат
по типу и ABI; нативное исполнение здесь не выполнялось.

Проверка основной ошибки не требует выделять массив или собирать неверный C.
Достаточно сравнить типизированную арифметику обычного выражения с `Type.extent`
и выданным размером. Место: [model._fold](../bootstrap/model.py).

<a id="probe-4"></a>
## 4. Статическая цель и обычная группировка

| Метка | Выражение | Наблюдение на базе ревью |
| --- | --- | --- |
| `callee_1` | `worker\work(41)` | C выдан; прямой `call_l_Probe_worker_work_...` |
| `callee_2` | `(worker\work)(41)` | `Backend.compile`: `call target requires a named method signature` |
| `callee_3` | `c.sqrt(81.0)` | C выдан; прямой `sqrt` |
| `callee_4` | `(c.sqrt)(81.0)` | `Backend.compile`: `C constant has no bootstrap ABI description` |
| `callee_5` | `(@worker\work)(41)` | `validate_entry`: `expression does not identify a bootstrap place` |

В `callee_1` фактический `41` сначала вычисляется и записывается в общий DATA;
последующий вызов wrapper может иметь нулевой `has_x`. Это означает отсутствие
повторной записи, а не потерю аргумента. Wrapper прямо вызывает `body_<method>`.

`callee_5` не доходит до C. Рабочий вызов через объявленную типизированную ссылку
следует отличать от этой формы:

```lm2
Probe:
    worker:
        int: x
        return: int
        work:
            return: x + 1
    Work :: worker
    caller:
        return: int
        run:
            @Work: target @worker\work
            return: target(42)
```

Такой вариант в аудите прошёл pipeline и использовал `native_<signature>` —
поиск машинного entry по адресу Structure. Обычный негруппированный статический
путь такого поиска не требует. После исправления скобки не меняют допуск
известной цели. Место: [compiler.expr_path](../bootstrap/compiler.py) и общий
семантический результат цели.

<a id="probe-5"></a>
## 5. Действующая ветка canonical mutex в C

Проба `callback` берёт существующий
[native_callback_sync.lm2](../bootstrap/tests/fixtures/native_callback_sync.lm2)
и выдаёт C для `probe\run`. Наблюдение:

```text
callback C_EMITTED
  callbacks_enabled True
  canonical_mutex_in_C True
```

Одного поиска подстроки mutex недостаточно для доказательства её активности:
вместе с ней проверен `#define LMX_CALLBACKS 1` и прочитан живой путь
`c.lmx_callback_call → lm_callback_run → lm_gate_enter`.
[runtime.py](../bootstrap/runtime.py) также берёт этот gate в выделениях и
создании/уничтожении контекста. Gate не является монитором inbox и не удерживается
непрерывно на всём протяжении callback body.

Исполнение kernel пользуется этим механизмом через
[Calls](../kernel-draft/kernel/calls.lm2). Сам fixture проверяет callback-runtime;
он не заменяет проверку жизненного цикла всех L3 Thread.

## Положительная проверка лексического DATA

Вариант `lexical` объявляет неинициализированный `int: x`, затем в `run` выполняет
`x := 7` и вызывает `f()` без actual. Анализ и C-выдача проходят, вызов прямой,
общий DATA сохраняется. Это подтверждает, что здесь исходное отсутствие
инициализации не отменяет лексическое связывание.

## Существующий адресный набор

Команда, выполненная в ревью:

```bash
PYTHONPATH=lmx-dev/bootstrap/tests:lmx-dev/bootstrap \
python -B -m unittest \
  test_general_form test_semantic test_pointer_levels test_call_refs -v
```

Результат: **43 PASS**. C-компилятор не вызывался. Различающие отрицательные формы
в этом приложении показывают, что успешный существующий набор ещё не покрывает
расхождения общего анализа.

Для закрытия замечаний нужны регрессии с нормативным ожидаемым результатом.
Текущие ошибочные `C_EMITTED` в таблицах — наблюдения ревью, а не новые тестовые
ожидания языка.
