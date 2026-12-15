# Наблюдения по шагам 4 и 5 на a4e

Начальная база — Graph `ede4101d24da20913d8395feae94d222c8a90924b5b668846b0eac0157a5a3b0`,
`lmxtool` `1e704cd837af2c13b66029554ad59e1a5139947f5ce1ffc572d56a21fa0e30e0`. Выводы путей и контекст проб —
в [остатке шага 4](../../../dev/pointer_forms/codex/p2912/STEP4-FOLLOWUP.md) и [описи шага 5](../../../dev/pointer_forms/codex/p2912/STEP5-SITES.md).

Из корня репозитория:

```powershell
python -I -B dev/pointer_forms/codex/p2912/probes.py build2/opus-lw/stage-a4e/opus-a4e-graph02/graph_trans-prod.exe build2/probes-a4e-new
python -I -B dev/pointer_forms/codex/p2912/migrate_links.py build2/opus-lw/stage-a4e build2/migration-a4e-new
```

Для обеих команд берут новое выходное имя. Первая запускает каждую программу через `lmx-dev sandbox-build`
на свежем графе и сравнивает фазу, ответ и напечатанное значение. На известном расхождении она возвращает 1.
Вторая пишет исходники для проверенных вхождений и сверяет входные байты с описью.

- [probes-a4e.tsv](probes-a4e.tsv) содержит ожидания и результаты интерпретатора. У канонических примеров сырая и
  подготовленная версии различимы по полям `source_sha256` и `input_sha256`.
- [graph-rows.tsv](graph-rows.tsv) содержит выход настоящего `graph-check` по интерпретатору, native и forced.
  14 запусков выполнены исходным инструментом, три — инструментом с каноническими десятичными ответами.
  Использовалась стадия `cfb03` с побайтно равными `a4e` компонентами.
- [graph-check-cli.tsv](graph-check-cli.tsv) содержит 16 наблюдений разбора параметров компонента.
  Команда `lmxtool 0 entry 2 -- graph-check REPO STAGE BASE FE RT GRAPH OUT SRC GOLD CLASS 0 ANSWER`
  после допустимого `ANSWER` доходит до ошибки числа запусков. При недопустимом значении выдаётся ошибка ответа.
  Обе ветви подтверждают ожидаемый код 2 в драйвере. Выполнение настоящих строк проверено отдельно.
