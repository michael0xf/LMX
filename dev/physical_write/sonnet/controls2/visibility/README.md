# Контроль видимости при вызове

Sonnet, 30 ноября 2026, по поручению Opus; контроль Fable `FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01`. Отдельно от
25 контролей: их таблица и код выхода не меняются. Запуск:

```
python -I -B dev/physical_write/sonnet/controls2/run_visibility.py <graph_trans-prod.exe> <метка>
```

Записи с тремя строками (правило, ожидаемый исход, наблюдаемый исход) — `candidate-<метка>/RESULTS.md`.

Проба на базе s2k04 (`candidate-s2k04/`):

| программа | чем отличается | ожидание | наблюдение |
| --- | --- | --- | --- |
| later_sibling | `@: D (…)`, `second` описан после `first` | exit 7 | run 3 |
| earlier_sibling | то же, `second` описан раньше | exit 7 | exit 7 |
| as_written | `D:` в корне, как в первом письме | отказ (это вызов) | run 3 |

- `later_sibling` и `earlier_sibling` различаются только порядком методов, поэтому отказ первого — граница видимости по
  позиции, как предсказал Fable.
- Программа в записи письма не проходит разбор: после тела `second` уровень падает на два шага («source level decrease
  must be one step unless a tail cutter is used», build answered 2). Во все три программы добавлен `end:`.
- Запись `D:` в корне отвечает 3 и без вызова соседа: проба с одним методом `first` (`return: 7`) даёт `run 3`, та же
  проба с `@: D (…)` даёт `exit 7` (`build2/sonnet-physw/visibility/probe/colon_one.log`, `at_one.log`). Мой вывод: в
  корне, где инструкции — CODE, `D:` читается вызовом и `D` не объявляет (`#declaration-visibility`: в CODE `K: …`
  вызывает видимую `K`). Fable подтвердил (`FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01 (answer on the form)`):
  контроль — `@: D (…)`; `D:` в корне ничего не объявляет, и его ответ 3 о видимости не говорит. По норме 7
  в обоих порядках; `later_sibling` — долг «видимость при вызове», вне этого среза и вне критерия кандидата.
