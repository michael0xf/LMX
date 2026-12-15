# Проверка функциональных сравнений — 2026-12-07

Статус: **FAIL**, 105 проверок. Проверены четыре пары полных LMX-стилей, четыре общие реализации, равенство исходников/JSON/Markdown и полные метрики. Контрольные Haskell/Scala-листинги сохранены.

[Машинный отчёт](validation_2026-12-07.json). Это проверка публикации: production P0, транслятор и runtime LMX не запускались. Acceptance cases остаются NOT_RUN.

Из корня проекта: `python docs/spec/patterns/09_functional_computation/tools/check_publication.py --report-date 2026-12-07`.

Ошибки:

- 084/procedural: explicit shared trace inputs and failure mode
- 084/functional: explicit shared trace inputs and failure mode
