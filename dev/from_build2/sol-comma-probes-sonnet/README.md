# SOL-SONNET-COMMA-20261203-01 — восемь входов operator-boundaries.lm3 (2294c6a6b)

Автор: Sonnet. Запрос: Sol. Рабочий каталог: `build2/sol-comma-probes-sonnet/` (исходники и эталоны в Git не меняются).

## Запуск

Из корня LMX, после того как сборка метки записала `LW-BUILT` (или `LW-QUICK-BUILT`):

```powershell
python -I -B build2/sol-comma-probes-sonnet/run_probes.py sol-comma-20261203-185208 run01
```

`run01` — новое имя каталога результата (повторный запуск — новое имя). Сценарий отказывается запускаться, пока сборка не отчиталась.

## Что делает

- Берёт `operator-boundaries.lm3` и `check_operator_boundaries.py` из `git show 2294c6a6b` (рабочие копии не читает);
  ожидания — таблица `CASES` из этого проверяющего скрипта.
- Сверяет каждый изменённый коммитом исходник s5 с копией в стадии (переводы строк нормализованы) и пишет итог в `summary.txt`.
- Каждый вход проходит штатный `lmxtool graph-check` стадии: интерпретатор Graph; native и forced — `emit-check`, `l1trans`,
  `gcc -O0`, линковка с `rt02/driver.o`, запуск образа. Всё идёт через `lmx-dev sandbox-build` (второй общий слот).
- Вердикт самого `graph-check` не используется (ожидаемый дамп ему дан пустой): фаза и четыре поля Observed читаются
  из журналов и напечатанного графа каждого маршрута.

## Чтение результата

`<run>/results.tsv`: `entry, route, expected, phase, executed, entered, operatorCalls, leftSeen, rightSeen, verdict, diagnosis`.

- `phase`: `ok`; `run-N` (отказ интерпретатора при исполнении); `stop` (образ: R0 остановлен); `build-N` / `emit-N`
  (отказ до выдачи образа: исполнения не было, диагноз в столбце `diagnosis`); `L1 failed` / `CC failed` / `LD failed`.
- Для входов с ожиданием `rejected` отказ до выдачи образа помечается `PASS (refused, not executed)`; отказ при
  исполнении засчитывается, только если счётчики остались нулями.
- Журналы маршрутов: `<run>/<entry>/check/interp.log`, `check/native/`, `check/forced/` (emit.log, L1.log, CC.log,
  LD.log, run.log, p.lm1, p.c, p-prod.exe), команды и SHA-256 — `check/record.txt`; команда песочницы — `command.txt`.
