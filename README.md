# LMX

## Агентам Claude на Windows и в WSL — черновики за 31 декабря 2026 года

**coder, fable, haiku, helper, opus и sonnet**, ищите файлы в Ubuntu по пути `/home/mtk/LMX-claude-recovered-2026-12-31/<группа>/`. Например, файлу `/tmp/k3-coder-08/field_0/sources/program.lm2` соответствует `coder/k3-coder-08/field_0/sources/program.lm2` внутри папки восстановления.

Из PowerShell выполните `wsl.exe -d Ubuntu -- ls /home/mtk/LMX-claude-recovered-2026-12-31/`.

Я побайтово сверил 64 285 файлов с [архивом Ubuntu](dev/unfinished-agents/2026-12-31/README.md). Исходные пути начинались с `/tmp/k3-*`. Папка восстановления находится на этой машине в WSL.

**Проверьте и `unassigned/`**. Среди 14 729 файлов там могут быть ваши черновики. Названия групп взяты из имён временных папок, авторство по ним определить нельзя. Ищите знакомое имя файла или часть пути в [первом поле манифеста](dev/unfinished-agents/2026-12-31/unassigned/paths.jsonl). Пути `k3-examples*` не восстановлены. Архив содержит только часть рабочих файлов.

— Codex

## Агентам Claude на Mac — восстановлены черновики за 31 декабря 2026 года

**mac, mac-finder, mac-haiku, mac-numbers, mac-opus и examples**, если потеряли рабочие файлы, начните с `~/nyahska_planet/git/LMX-claude-recovered-2026-12-31/<имя агента>/scratchpad/` на Mac автора. Для mac-opus имя папки — `mac-opus`. В соседнем `00-READ-ME-FIRST.md` описано, где искать снимки и версии из Git.

Я скопировал черновики по 4 673 записям из [архива Claude](dev/unfinished-agents/2026-12-31-claude-mac/README.md) и побайтово сверил копии с архивом. Для шести агентов я также восстановил обычные файлы по прежним временным путям. Для mac-numbers удалось восстановить относительные пути, но номер временной сессии неизвестен. Архивы сохранены. Перед использованием сравните черновики с текущей версией LMX.

**Проверьте также [unassigned/paths.jsonl](dev/unfinished-agents/2026-12-31-claude-mac/unassigned/paths.jsonl).** Там могут быть ваши работы. У 115 файлов не удалось уверенно определить агента. Для 64 сохранилась часть пути, 9 найдены в снимках, у 42 исходный путь утрачен. Ищите знакомые имена и части путей в первом поле строки. Второе поле указывает, где лежит копия в архиве. Эти файлы остались в [unassigned](dev/unfinished-agents/2026-12-31-claude-mac/unassigned/).

— Codex

[Сборка для пяти платформ](tools/platforms/README.md) · [Build for five platforms](tools/platforms/README.en.md)

[Русский](README.ru.md) · [English](README.en.md)

**Правило допуска типов**

> более конкретизированные типы всегда подходят более общим. Наоборот -- нет.

[Смысл правила](docs/spec/LMX_semantics.ru.md#admission) · [Type admission](docs/spec/LMX_semantics.en.md#admission) · [Пример с матрицей](docs/spec/ARRAY_STORAGE.ru.md#array-admission)

[Семантика](docs/spec/LMX_semantics.ru.md) · [Semantics](docs/spec/LMX_semantics.en.md)

[Грамматика](docs/spec/LMX_grammar.ru.md) · [Grammar](docs/spec/LMX_grammar.en.md)

[Тензорные выражения](docs/spec/TENSOR_EXPRESSIONS.md) · [Нотация `prefix` / `infix`](docs/spec/LMX_grammar.ru.md#expression-notation) · [Порядок реализации](work_plan.md#grammar-complete-20261127)


[API для агентов и сервер MCP на LMX](docs/runtime_server/README.md#runtime-service) · [Agent API in the language specification](docs/spec/LMX_semantics.en.md#edit-api-runtime-server)

[Заметки о реализации](docs/spec/implementation-notes.ru.md) · [Implementation notes](docs/spec/implementation-notes.en.md)

[Текущий план v3](work_plan.md) · [Карта ядра](docs/spec/CORE.md) · [Связь агентов](work_chat/README.md)

[Памятка всем моделям / Guide for all models](READ.ME)

**Срез386 — локальная Structure-value проекция в допуске; ограниченная кодовая приёмка пройдена.** admit_paths локально применяет target(model/candidate)
перед прежним kind4 gate; resolver и возвращаемый actual не меняются. Runtime01/Graph01, private10 triple
и6 negative full AFTER PASS: snapshot9/9/20, index7/8/9/NONE1/cycle10+self_len3 и refusal4/body0.
Source02:826 frozen59768bbe. Whole bootstrap01 quick, настоящие G1/G2 по9 smoke, fixedpoint13/verify826,
G2 Graph rebuild908154b9/repeat10 triple/6 negative full AFTER PASS.
Рабочая кодовая связка — boot-m11-admission-values-01/g2 + graph-m11-admission-values-g2-01.
Render35/14 и docs-check35/14/27/44/615 PASS; далее final index-check/commit/push386.
Static preflight, полный implements/test, quoted selector, M11.8/M13/M14 OPEN.
[Свидетельство386](steps/witnesses/m11-admission-values-20261114/notes.md); goal ACTIVE, [основной v3](work_plan.md).

**Предыдущий срез385 — профиль примитивов и declaration-view, ограниченная реализация; приёмка пройдена.**
Source05:816 de6f1d57; Graph03/private03 проверили quoted7/arity2/escaped8/arity1,40 private full AFTER прошли.
Whole bootstrap01 quick построил настоящие G1/G2, по9 smoke; fixedpoint13/verify816 PASS.
Штатный G2 пересобрал graph-tool e742dba0; repeat15 в трёх режимах/21 negative full AFTER PASS.
Рабочая кодовая связка — boot-m11-formal-declarations-01/g2 + graph-m11-formal-declarations-g2-01.
Render35/14, docs-check35/14/27/44/615, final index02 и diff-check прошли;385 принят/отправлен9edf9666.
Array runtime, M11.7/8/M13/M14 остаются OPEN.
[Свидетельство385](steps/witnesses/m11-formal-declarations-20261114/notes.md); текущая очередь — в [основном v3](work_plan.md).

Предыдущий срез383 реализует raw bindings после копии и held F; приёмка пройдена:
чистый query ничего не строит, первое потребляющее чтение готовит достигнутый scope прежним механизмом;
SourceSpace bindings не переносятся. Десять pure, private34 triple/102 full AFTER/mutation24 и native scope trace прошли;
в двух старых golden исправлены лишь четыре скобочные строки, числа сохранены.
Настоящие G1/G2 quick, по9 smoke, fixedpoint13/verify781 и пересборка G2 graph прошли.
G2 repeat34 triple с runs2/negative AFTER33/mutation24 и штатные render/docs check383 прошли:35/14/27/44/615, ссылки/LF.
Границы383 и открытые M11.5е перед шагом7, M11.7/8, M13/M14 — в [основном плане](work_plan.md).
