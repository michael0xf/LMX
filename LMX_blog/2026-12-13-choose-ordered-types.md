# 13 декабря 2026 года. Выбор ветви по последовательности полных типов

Дословная техническая выдержка автора из обсуждения в чате Astra.

```text
struct\choose(type(a))\choose(type(b))\field
struct\choose(type(a) type(b))\field
struct\choose(type(a b))\field # type(a b) возвращает (t1 t2)
```

[Правило выбора](../docs/spec/LMX_semantics.ru.md#choose-type-branch) · [Разбор трёх форм](../lmx-dev/redesign/OCCURRENCES.ru.md#choose-type) · [Приёмка](../work_plan.md#choose-type-20261213)
