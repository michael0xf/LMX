# Этап 3: требования к переводчику (REQUIREMENTS)

**Статус.** Опись требований без решений, 8 декабря 2026, по поручению Opus (часть 2 подготовки этапа 3, после `PORT-INVENTORY.md`). Состояние: HEAD `6914d8453`. Каждое требование — дословная цитата из источника с номерами строк; цитаты берутся из файлов в HEAD скриптом, без переписывания. Ссылки внутри цитат даны как в источнике. Решений о проекте здесь нет: открытые пункты собраны в разделе 4, сопоставление с приёмкой — в разделах 2, 3 и 5.

## 1. Источники и метод

- Якоря и их строки (проверены при сборке): `work_plan.md` `stage-3` — 533; `work_plan.md` `one-graph-plan` — 3922; `work_plan.md` `final-check` — 3978; `work_plan.md` `three-general-rules-20261129` — 802; `work_plan.md` `call-semantics-first-20261129` — 818; `work_plan.md` `m14` — 7496; `work_plan.md` `explicit-compilation-plan` — 7895; `work_plan.md` `stage8` — 8744; `docs/spec/CORE.md` `first-build` — 244; `docs/spec/CORE.md` `base-contracts` — 50; `docs/spec/kernel-implementation.en.md` `runtime-backend` — 1158.
- Нумерация «M» в `work_plan.md` (пункты M1–M15, заголовки) — нумерация плана. Нумерация M1–M11 в `design/stage-3-translator/INVENTORY.md` (раздел 2) — другая. В разделе 3 ссылки «план M» относятся к плану, остальные «M» — к INVENTORY, и это отмечено.
- Строки «Ключевые слова» раздела 3 — автоматическое совпадение по тексту цитаты; это не вывод о проекте.

## 2. Приёмочные пункты этапа 3 (дословно)

**`work_plan.md`:550**

> Приёмка — [первая сборка](docs/spec/CORE.md#first-build).

**A1.**

**`work_plan.md`:552**

> - Ворота форм — ноль.

**A2.**

**`work_plan.md`:553–555**

> - Поколения 2 и 3 равны побайтно на WSL Ubuntu, в двух разных каталогах сборки. Первая самосборка проверяется прямо
>   на WSL, и все последующие полные самосборки идут только там; на Windows — только самые короткие проверочные сборки
>   ([правило](AGENT_RULES.md#full-builds-on-wsl)).

**A3.**

**`work_plan.md`:556**

> - Пять условий конечной проверки выполнены по фактам.

**A4.**

**`work_plan.md`:557**

> - Самопроверки этапов 1 и 2 проходят на поколении 2.

**A5.**

**`work_plan.md`:558**

> - Проверка семантики вызовов собственного кода проходит на поколениях 1 и 2.

**A6.**

**`work_plan.md`:559–560**

> - Ни одна проверка сборки не пропущена. Список проверок первого замыкания пуст и записан в рецепте. Исходнику,
>   которому нужна исполняемая проверка, переводчик отказывает; на это есть отрицательный контроль.

**A7.**

**`work_plan.md`:561–562**

> - Seed из поколения 2 восстановлен в чистом клоне без `build2/`, затравки и продуктов прежней линии, и
>   самосборка из него повторена.

## 3. Требования и их цитаты

### R0. Этап 3: описание и связанные требования

Источник: `work_plan.md`, якорь `stage-3`.

**`work_plan.md`:534**

> ### Этап 3. Переводчик и первая сборка

**`work_plan.md`:536–548**

> Компоненты `expression`, `binding`, `translator`, `l1`, `cdoor` и инструмент сборки. Компиляция — отдельное действие
> `sys\compile(@S)`: компилируется дерево вызовов от `S` с требованиями их данных, а не все исходники; переводчик с
> первого дня стоит за этим оператором исполнителем цепочки AOT (L1 и C), и SLJIT потом встаёт за тот же оператор
> ([автор, 8 декабря](../../docs/DECISIONS.md#fromlmx-builds-compile-is-separate);
> [договор ядра](docs/spec/kernel-implementation.en.md#runtime-backend)). Инструмент первой сборки зовёт
> `sys\compile` для входа программы. Программа первой сборки
> запускается по норме: R0 — корень L3 Thread под заглушкой-родителем, без DATA; один Thread и одно Message,
> владелец арены ([договор 9](docs/spec/CORE.md#base-contracts)). Переводчик читает тот же
> чистый граф и на этом этапе переводит формы первой сборки; остальные формы добавляются на этапах 4–6 без
> переделки сделанного. Требования прежнего плана: [граф один](#one-graph-plan) и его
> [конечная проверка](#final-check), [три общих правила](#three-general-rules-20261129),
> [структурный вызов](#call-semantics-first-20261129), [единые кадры вызова и native, M14](#m14),
> [явная компиляция](#explicit-compilation-plan), [самосборка](#stage8).

- **Приёмочные пункты, которые это проверяют:** A1–A7 (раздел 2): приёмка этапа 3 — «Приёмка — первая сборка» (work_plan.md:550).
- **Основание:** Раздел перечисляет требования прежнего плана (строки 545–548) и ссылается на первую сборку (CORE 0.7).
- **Имена в цитате (обратные кавычки):** `expression`, `binding`, `translator`, `l1`, `cdoor`, `sys\compile(@S)`, `S`, `sys\compile`.
- **Файлы в цитате:** `docs/DECISIONS.md#fromlmx-builds-compile-is-separate`, `docs/spec/kernel-implementation.en.md`, `docs/spec/CORE.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** M14.
- **Открытые пункты в цитате:** нет.

### R1. Граф один

Источник: `work_plan.md`, якорь `one-graph-plan`.

**`work_plan.md`:3923**

> ## Приоритетное уточнение 2026-11-17: граф один — второго графа у исполнителей нет

**`work_plan.md`:3925–3927**

> Приказ автора ([журнал](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-17.md#one-graph)): «Убирайте вообще рабочий граф. Сказал же граф не дублируется. Транслятор
> делает си функции которые принимаю узел чистого графа, а не какого-то другого. Интерпретатор обходит чистый граф…
> При старте обхода namespace пуст».

- **Приёмочные пункты, которые это проверяют:** A3 (по смыслу): пункт 2 пяти условий «граф один — чистый» (work_plan.md:3984); CORE 0.7 пункт 3 содержит «one clean graph».
- **Основание:** Приказ автора 2026-11-17 цитируется дословно (строки 3925–3927).
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** `//gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-17.md`.
- **Старый механизм по ключевым словам:** INVENTORY M2 (второй граф, P0-дерево) — по ключевому слову.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R2. Конечная проверка плана: пять условий

Источник: `work_plan.md`, якорь `final-check`.

**`work_plan.md`:3979–3993**

> **Конечная проверка плана** (автор 2026-11-18, [журнал](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-18.md#final-state)). В конце плана
> проверяется пять условий:
>
> 1. разбор один: ни построитель, ни транслятор, ни прежний frontend своих разборов выражений или записей не
>    держат;
> 2. граф один — чистый;
> 3. узел Lmx — то же, что массив void-указателей: его `parent` и `length` логически вычисляются из
>    lmx-исходника; capacity лежит в таблице арены по адресу;
> 4. работающая программа — чистый граф и бинарник с нативными методами, и больше ничего. Поля native в узле
>    нет: из заголовка оно удалено, и компилятор ничего не добавляет в компилируемую Structure. Указатели на
>    нативные функции лежат в дескрипторе. Дескриптор находит таблица арены `{адрес Structure → дескриптор
>    нативной реализации}` того же вида, что таблица имён (уточнение автора 2026-11-30; прежнее правило о
>    поле-ссылке у исполняемых Structure снято);
> 5. указатель на чистый граф лежит в корневом методе R0 — в Си это локальная переменная, когда исполнение
>    начинается с нативного кода; интерпретатор тоже начинается со своего нативного кода, так что схема одна.

- **Приёмочные пункты, которые это проверяют:** A3: «Пять условий конечной проверки выполнены по фактам» (work_plan.md:556). CORE 0.7 пункт 3 повторяет пять условий.
- **Основание:** Строки 3979–3993 — текст плана с пятью условиями, включая строку 5 (указатель на граф в R0).
- **Имена в цитате (обратные кавычки):** `parent`, `length`, `{адрес Structure → дескриптор
   нативной реализации}`.
- **Файлы в цитате:** `//gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-18.md`.
- **Старый механизм по ключевым словам:** прежний frontend (`l2_frontend_*`, см. PORT-INVENTORY) — по ключевому слову.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R3. Три общих правила (DATA, namespace, записи)

Источник: `work_plan.md`, якорь `three-general-rules-20261129`.

**`work_plan.md`:803**

> ## Три общих правила

**`work_plan.md`:805–807**

> 1. DATA вызова — `parent` вызываемой цели. `args` заполняет её входы.
> 2. Namespace вводит имена по правилам объявлений и учитывает их модификаторы при выполнении. До входа в CODE обходчик проходит всю DATA владельца. Объявления в самом CODE становятся видимыми по мере исполнения. [Видимость](docs/spec/LMX_semantics.ru.md#declaration-visibility).
> 3. Записей три. `x := v` — запись переменной кадра: в граф она не публикуется. `S\x := v` — запись в чистый граф: значение получает поле. `S[n] := v` — физическая запись по правилам массива: в ячейку, как есть. Модификаторы действуют при исполнении: запись в граф их не проверяет. Транслятор проверяет допуск присваивания по `satisfies`. Запись меняет только значение. У массива сохраняется тип элемента, у объявленного поля — его тип. [Договор присваивания](docs/spec/LMX_semantics.ru.md#receiver-replacement).

- **Приёмочные пункты, которые это проверяют:** A5 (по смыслу): семантика вызовов. Правило 3 (три формы записи `x := v`, `S\x := v`, `S[n] := v`) не назван ни одним приёмочным пунктом.
- **Основание:** CORE 0.7 пункт 6 относится к вызовам собственного кода; правила 1 и 2 — DATA вызова и namespace.
- **Имена в цитате (обратные кавычки):** `parent`, `args`, `x := v`, `S\x := v`, `S[n] := v`, `satisfies`.
- **Файлы в цитате:** `docs/spec/LMX_semantics.ru.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R4. Структурный вызов: от разбора до исполнения

Источник: `work_plan.md`, якорь `call-semantics-first-20261129`.

**`work_plan.md`:819**

> ## После исправления разбора строк — разбор структурных вызовов и DATA из parent

**`work_plan.md`:821–826**

> После исправления разбора строк довести структурный вызов от разбора до
> исполнения на примерах спецификации. Сюда входят 21.7 и часть 21.21,
> относящаяся к структурным вызовам. Здесь сделать общий построитель,
> группировку аргументов и минимальный запуск для обязательных контролей.
> Следующий шаг сразу после приёмки — [вся семантика вызовов и связывания](#call-binding-complete-20261129).
> Массовый перевод тестов и исходников следует за ним.

- **Приёмочные пункты, которые это проверяют:** A5 (по смыслу): «Проверка семантики вызовов собственного кода проходит на поколениях 1 и 2» (work_plan.md:558).
- **Основание:** Текст раздела (821–826) задаёт приёмку на примерах спецификации; приёмочного пункта с этим текстом в этапе 3 нет.
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** нет.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R5. M14: единые кадры вызова, native и явные инструменты графа (OPEN)

Источник: `work_plan.md`, якорь `m14`.

**`work_plan.md`:7498–7503**

> ### M14 — Единые кадры вызова, native и явные инструменты графа (2026-11-15)
>
> **OPEN; постановка 2026-11-13 заменена.** Действующая [норма кадров](docs/spec/LMX_semantics.ru.md#call-frame-20261115)
> и [реплики автора](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-15.md) имеют приоритет над прежними пунктами M2/M6/M9/M10/M11/M13,
> N4/N4-U, K10/K11 и историческими отчётами этого плана. Приёмка старого механизма не означает приёмку нового.
> M14 остаётся частью единственного основного плана, отдельную очередь runtime не создавать.

- **Приёмочные пункты, которые это проверяют:** A3 (условие 4: программа — граф и нативные методы, work_plan.md:3987) и A5 (по смыслу: кадры вызова). Раздел M14 помечен OPEN.
- **Основание:** Строка 7501 ссылается на пункты плана M2/M6/M9/M10/M11/M13 (нумерация плана, не INVENTORY).
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** `docs/spec/LMX_semantics.ru.md`, `//gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-15.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** M14, M2, M6, M9, M10, M11, M13.
- **Открытые пункты в цитате:** 1 строк(и): **OPEN; постановка 2026-11-13 заменена.** Действующая [норма кадров](docs/spec/LMX_semantics.ru.md#call-frame-20261115).

### R6. Явная компиляция: sys.compile и цепочка

Цитаты в этом разделе и R11 сохранены с исходным написанием. По решению DOT действующие вызовы пишутся
`sys.compile`, `sys.translate` и `sys.fromLmx`; это изменение записи не является свидетельством их реализации.

Источник: `work_plan.md`, якорь `explicit-compilation-plan`.

**`work_plan.md`:7896**

> #### Явная компиляция и удаление отслеживания правок — OPEN

**`work_plan.md`:7946–7949**

> 9. **Компиляция — вся цепочка.** sys\compile(@S) явно запускает построение/проверку чистого графа →
>    L1 → C → машинную компиляцию и регистрацию полученных входов. Использовать общие builder, диагностики и translator; внешний compiler/linker — путь сборки, а во время исполнения машинную компиляцию планируется передать отдельному модулю SLJIT ([27.3](#backends-20261123)). Ошибки вернуть; не устанавливать
>    неуспешный результат. S не исполнять, вычисляемые инициализаторы не запускать. sys\translate
>    остаётся выводом L1 и errors. Компиляция не запускается от присваивания или от endturn.

- **Приёмочные пункты, которые это проверяют:** A6 (по смыслу): «Ни одна проверка сборки не пропущена» (work_plan.md:559). CORE 0.7 пункт 7 называет фазу компиляции.
- **Основание:** Раздел помечен OPEN (7896); пункт 9 — «Компиляция — вся цепочка» (7946–7949). Имя `sys\compile` в приёмочных пунктах не названо.
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** нет.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** 1 строк(и): #### Явная компиляция и удаление отслеживания правок — OPEN.

### R7. Самосборка L3 со вставками L2 (более поздняя стадия)

Источник: `work_plan.md`, якорь `stage8`.

**`work_plan.md`:8745–8751**

> ## 8. Самосборка L3 со вставками L2; L1 только промежуточный
>
> Начинать с необходимой работающей основы §3, не ожидая её исчерпывающего тестового покрытия. Однократный платформенный bootstrap разрешён;
> обычный цикл целиком принадлежит поддерживаемым L3/L2-источникам.
> Фактические нынешние входы и пробелы замыкания перечисляет
> [исходная инвентаризация](steps/closure-map.md); она ещё не является
> пофайловым manifest допуска G0 и не закрывает ни один этап самосборки.

- **Приёмочные пункты, которые это проверяют:** A2 («Поколения 2 и 3 равны побайтно», work_plan.md:553) и A7 («Seed из поколения 2 восстановлен…», work_plan.md:561).
- **Основание:** Шаги S8.* раздела не названы ни в одном приёмочном пункте этапа 3.
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** `steps/closure-map.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R8. Первая сборка: условия принятия (CORE 0.7)

Источник: `docs/spec/CORE.md`, якорь `first-build`.

**`docs/spec/CORE.md`:245**

> ### 0.7 The first build and its gates

**`docs/spec/CORE.md`:247**

> The first build is accepted when all of the following hold.

**`docs/spec/CORE.md`:249–279**

> 1. **The form gate is zero.** No file of `src/` contains a form or a carrier of
>    [the gate list](L2_L3_CODING_INSTRUCTION.md#form-gate).
> 2. **Generations 2 and 3 are equal byte for byte** on WSL Ubuntu, in two different build directories. The first
>    self-build is checked there directly, and every later full self-build runs only there; Windows makes only the
>    shortest check builds ([rule](../../AGENT_RULES.md#full-builds-on-wsl)).
> 3. **The five conditions of the final check hold by facts:** one parse, one clean graph, the flat node with the
>    reserve in an arena table, a running program that is the graph and native methods only, the graph pointer in
>    a local of R0.
> 4. **The base self-checks pass:** the layout and alignment of a value record, `uninit` of a scalar and of a
>    pointer as a TypeRef alone, the instance descriptor of an Array declared without an initializer, records of
>    different types interleaved in one chunk, stable addresses when the arena grows, one TypeRef for equal
>    normalized requirements, rows of the name table, the reserve of a dynamic Array in its table.
> 5. **The tests are written in the current forms only**, and every expected result is derived from a rule of the
>    documents, never fitted to a run. The observations of the former kernel are not a criterion.
> 6. **The call semantics of the kernel's own code is checked on generation 1 and on generation 2.** A translator
>    that makes a fresh DATA for every call can still reproduce itself, so the equality of generations does not
>    show this. Short programs whose result differs between the shared DATA frame and any other model are run:
>    an actual that fills a lexically bound place which a sibling called without an actual then reads, while the
>    value in the graph does not change; a place without a value in the source that is filled in the active frame and read by a call without an
>    actual; a change of the shared DATA that a return does not restore; another independent call as a new
>    activation; recursion with the input kept in a local; a reference that keeps the actual parent of the body;
>    the place of a frame against the place of the graph; an actual evaluated once
>    ([first cases](../../lmx-dev/redesign/fable/bootstrap-probe/REPORT.md)).
> 7. **No check of a build is passed over.** Compilation has a phase after the L1/C generation and before machine
>    compilation that interprets the accepted graph and runs the checks the build requires
>    ([explicit compilation](../../html/LMX_semantics.en.md#explicit-compilation)). The forms of the first build
>    contain no `test` and no other form whose translation needs execution, so the list of such checks of the
>    first closure is empty, and the recipe of the build tool records the empty list explicitly. The first
>    translator refuses a source that needs an executed check; it never skips the check and never hands it to
>    the former runtime. The phase itself enters the build chain with the interpreter.
> 8. **The seed restores on a clean clone** ([§0.6](#generations)).

- **Приёмочные пункты, которые это проверяют:** A1–A7 по пунктам (раздел 5). Пункт 5 CORE 0.7 не назван ни одним приёмочным пунктом этапа 3.
- **Основание:** Работа «Приёмка — первая сборка» (work_plan.md:550) ссылается на этот раздел.
- **Имена в цитате (обратные кавычки):** `src/`, `uninit`, `test`.
- **Файлы в цитате:** `L2_L3_CODING_INSTRUCTION.md`, `../../AGENT_RULES.md`, `../../lmx-dev/redesign/fable/bootstrap-probe/REPORT.md`, `../../html/LMX_semantics.en.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R9. Договор 9: владелец памяти и корень

Источник: `docs/spec/CORE.md`, якорь `base-contracts`.

**`docs/spec/CORE.md`:51**

> ### 0.1 Base contracts that hold from the first build

**`docs/spec/CORE.md`:53–54**

> | # | Contract | Defined in |
> | --- | --- | --- |

**`docs/spec/CORE.md`:63**

> | 9 | **One owner of memory and one root.** One logical arena belongs to a Message. R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments, and the pointer to the graph is its local. The first build has this owner and this root in their smallest form; mail, scheduling, saving of a Thread and collection extend them and replace nothing. | §7 · [program entry](../../html/LMX_semantics.en.md#root-entry) · [arena](kernel-implementation.en.md#arena) |

- **Приёмочные пункты, которые это проверяют:** Нет по имени. По смыслу ближайший — A4 (CORE 0.7 пункт 4: «stable addresses when the arena grows»).
- **Основание:** Работа этапа 3 ссылается на договор 9 (work_plan.md:543).
- **Имена в цитате (обратные кавычки):** нет.
- **Файлы в цитате:** `../../html/LMX_semantics.en.md`, `kernel-implementation.en.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R10. Исполнение: AOT и SLJIT

Источник: `docs/spec/kernel-implementation.en.md`, якорь `runtime-backend`.

**`docs/spec/kernel-implementation.en.md`:1159**

> AOT and run-time paths. The chain above (clean graph, L1/C, interpreted tests, machine compilation) is the ahead-of-time (AOT) path. At run time the planned runtime backend is the separate SLJIT module, not the translator (a plan: the module is not built yet). It takes the graph being accepted through the common graph and its own lowering in this order: clean graph, preparation of the backend, interpreted tests, machine compilation and registration, acceptance of the changes at `endturn`. This path requires neither C text nor an external C compiler, so the AOT chain is not the only path to a native entry. L1/C paths appear in the native descriptor only if the path produces such artifacts, and `sys\translate(@S)` keeps its explicit contract.

- **Приёмочные пункты, которые это проверяют:** Нет. Приёмочные пункты этапа 3 не называют SLJIT.
- **Основание:** work_plan.md:538 упоминает SLJIT как последующий оператор того же вызова.
- **Имена в цитате (обратные кавычки):** `endturn`, `sys\translate(@S)`.
- **Файлы в цитате:** нет.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

### R11. Запись блога 2026-12-08: построение и компиляция

Источник: `docs/DECISIONS.md#fromlmx-builds-compile-is-separate`, якорь нет якоря (файл целиком).

**`docs/DECISIONS.md#fromlmx-builds-compile-is-separate`:1**

> # 8 декабря 2026: построитель — это `sys\fromLmx`, компиляция — `sys\compile`, один путь для транслятора и SLJIT

**`docs/DECISIONS.md#fromlmx-builds-compile-is-separate`:3–5**

> Контекст: перенос парсера, этап 2 ([PORT](../design/stage-2-parser/PORT.md)). Автор поправил вывод Opus, что смысл
> объявления «судит следующий этап»: за разбором идёт построитель чистого графа, он сам решает, значение это или дерево,
> а компиляция идёт только по явному вызову ([запись того же дня](2026-12-08-record-when-it-compiles.md)). Следом:

**`docs/DECISIONS.md#fromlmx-builds-compile-is-separate`:7–9**

> > Построитель чистого графа это "fromLmx" оператор и логично его уже вводить. А компиляция это что типа sys\compile
> > (поищите) и это другое действие и логично его тоже уже сразу делать , чтобы транслятор и sljit потом шли по одному
> > пути

**`docs/DECISIONS.md#fromlmx-builds-compile-is-separate`:11–15**

> Итог для плана: разбор и построение чистого графа — оператор `sys\fromLmx(text)` (семантика 15.3.4); проверки этапа 2
> зовут его. Компиляция — отдельное действие `sys\compile(@S)`: компилируется дерево вызовов от `S` с требованиями их
> данных, а не все исходники ([договор ядра](../docs/spec/kernel-implementation.en.md#runtime-backend)). Переводчик
> этапа 3 с первого дня стоит за этим оператором как исполнитель цепочки AOT (L1 и C); SLJIT потом встаёт за тот же
> оператор своим понижением, и путь до него у обоих общий.

- **Приёмочные пункты, которые это проверяют:** Нет по имени.
- **Основание:** work_plan.md:539 ссылается на эту запись как на основание этапа 3.
- **Имена в цитате (обратные кавычки):** `sys\fromLmx`, `sys\compile`, `sys\fromLmx(text)`, `sys\compile(@S)`, `S`.
- **Файлы в цитате:** `../design/stage-2-parser/PORT.md`, `2026-12-08-record-when-it-compiles.md`, `../docs/spec/kernel-implementation.en.md`.
- **Старый механизм по ключевым словам:** нет.
- **Номера пунктов плана M в цитате:** нет.
- **Открытые пункты в цитате:** нет.

## 4. Открытые пункты, которые документы оставляют проектировщику

**пункты «Документы и заголовок» и «Native-дескрипторы и таблицы call» этого плана, оба открыты** — `work_plan.md`:4003–4004:

>   Норма — `parent/length/storage`, указателя native нет, capacity лежит в таблице арены: пункты «Документы и
>   заголовок» и «Native-дескрипторы и таблицы call» этого плана, оба открыты.

**Открыто: скрытое под `private` имя отличимо от необъявленного** — `work_plan.md`:4130–4131:

> [Свидетельство](steps/witnesses/one-graph-entry-scan-removed-20261118/notes.md). Открыто: скрытое под
> `private` имя отличимо от необъявленного — ссылка под `private` в коде, прочитанная вызываемым, отвечает 4,

**OPEN; постановка 2026-11-13 заменена (раздел M14)** — `work_plan.md`:7500:

> **OPEN; постановка 2026-11-13 заменена.** Действующая [норма кадров](docs/spec/LMX_semantics.ru.md#call-frame-20261115)

**раздел «Явная компиляция и удаление отслеживания правок» помечен OPEN** — `work_plan.md`:7896:

> #### Явная компиляция и удаление отслеживания правок — OPEN

**связанный шаг 404 помечен OPEN** — `work_plan.md`:7907–7908:

>    **Связанный шаг404 (OPEN).** Entry и compiled signature выбираются одной парой до binding actuals
>    и выделения result dest. ABI скомпилированного входа не перечитывается из изменяемого code.

**остальные составные формалы, структурные результаты и статические требования к DATA остаются открыты** — `work_plan.md`:7932:

>    Остальные составные формалы, структурные результаты и статические требования к DATA остаются открыты.

**пункт OPEN до кода и приёмки** — `work_plan.md`:7972:

>    совместимой обёртки; цепочка выбирается по реальным производителям. Пункт OPEN до кода и приёмки.

**Статус SLJIT** — `docs/spec/kernel-implementation.en.md`:1159: фрагмент «(a plan: the module is not built yet)» (строка целиком в R10).

## 5. Пункты первой сборки (CORE 0.7) и приёмочные пункты этапа 3

| Пункт CORE 0.7 | Строка | Заглавие пункта (дословно) | Приёмочный пункт этапа 3 |
|---:|---:|---|---|
| 1 | 249 | The form gate is zero. | A1 |
| 2 | 251 | Generations 2 and 3 are equal byte for byte | A2 |
| 3 | 254 | The five conditions of the final check hold by facts: | A3 |
| 4 | 257 | The base self-checks pass: | A4 |
| 5 | 261 | The tests are written in the current forms only | нет |
| 6 | 263 | The call semantics of the kernel's own code is checked on generation 1 and on generation 2. | A5 |
| 7 | 272 | No check of a build is passed over. | A6 |
| 8 | 279 | The seed restores on a clean clone | A7 |

## 6. Что не названо в приёмке этапа 3

- Пункт 5 CORE 0.7 («тесты записаны в текущих формах; ожидаемые результаты выведены из правил») не назван ни одним приёмочным пунктом этапа 3.
- Договор 9 (R9), SLJIT (R10) и запись блога (R11) не названы ни одним приёмочным пунктом по имени.
- Пункты плана M2/M6/M9/M10/M11/M13 (цитируются в R5) — нумерация плана; совпадение номеров с INVENTORY не означает совпадения механизмов.
