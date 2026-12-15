# Токен `->` в P0 — sol-arrow-token-20261203

Только чтение и подготовка в этой папке. Общее дерево, Git и компилятор не менялись и не запускались.

## 1. Что подтверждено

- **Канон** (`docs/spec/LMX_grammar.en.md:804`, `docs/spec/LMX_grammar.ru.md:804`): «`->` is one token, not `-` followed by `>`». Порядок: входы сначала, последний TYPE — результат; `f :: int -> (int int)` и `f :: (int -> (int int))` описывают одну сигнатуру.
- **Текущий сканер** (`selfbuild/src/l2src/p0_scan.lm2`, функция `lm_p0_scan_registry_compact_atom_piece`, строки 6–50): двухбайтные токены `!= <= >= && || ++ -- [] << >> := :: .: **` есть, `->` (байты 45 и 62) — нет. Поэтому `-` и `>` выходят двумя атомами. Сверено по коду, на запуске не проверено.
- **Зеркала**:
  - `dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2` (общая s5) — та же ошибка, `->` отсутствует; отличается от selfbuild только блоком составных присваиваний.
  - `dev/l2src_sandbox/p0_scan.lm2` — старее: нет `:=`, `::`, `**`; **не правлю**.
  - `dev/pointer_forms/codex/p2912/integration-a4e/overlay/src/l2src/p0_scan.lm2` — интеграционная копия, отличается от selfbuild; **не правлю**.
- **Защита `c.p->q`**: до регистра сканер вызывает `lm_p0_starts_c_surface_atom` (`p0_scan.lm2`, строки ~197 и ~221), поэтому C-поверхность `c.p->q` остаётся одним атомом. Существующая проверка `tests/parser/current/t236_q07_c_arrow.lmx` (`atom "c.p->q"`) этой правкой не затрагивается.

## 2. Правка

Файл `arrow-token.patch` (unified diff, `-p1` от корня репозитория). Одна вставка перед строкой `>>`:

```
    # The signature arrow `->` (LMX_grammar, operators): one token, never `-` followed by `>`. ...
    if: text[start] = 45 && text[start + 1U] = 62
        best := 2U
```

- Затрагивает два файла: `selfbuild/src/l2src/p0_scan.lm2` и `dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2`.
- Копии с правкой: `p0_scan.selfbuild.lm2`, `p0_scan.s5.lm2` (в этой папке).
- Проверка без записи: `patch -p1 --dry-run -t -i build2/sol-arrow-haiku/arrow-token.patch` из корня — **exit 0**, обе вставки проходят.
- `--` стоит раньше в той же цепочке, `-->` не меняется (проверяется кейсом `arrow_double_minus`).

## 3. Точная проверка токенов

Кейсы — `cases/`. Ожидания в `candidate-expectations.json` (формат записей `tests/parser/current/expectations.json`, `path` указывает на `build2`, **не вливать без проверки**).

| Кейс | Вход | До правки | После правки |
| --- | --- | --- | --- |
| arrow_signature | `f :: int -> (int int)` | 6 полей: `f`, `::`, `int`, `-`, `>`, группа `(int int)` | 5 полей: `f`, `::`, `int`, `->`, группа |
| arrow_compact | `x->y` | 4: `x`, `-`, `>`, `y` | 3: `x`, `->`, `y` |
| arrow_spaced | `x - > y` | 4: `x`, `-`, `>`, `y` | без изменений |
| arrow_double_minus | `x-->y` | 4: `x`, `--`, `>`, `y` | без изменений |

Ожидания после правки выведены **по аналогии** с `tests/parser/current/double_colon_one_group.lmx` и `double_colon_two_right.lmx` (группа `(A B)` печатается как `structure fields=2` с отступом 4 пробела). Их надо подтвердить прогоном.

## 4. Как проверить (шаги для исполнителя, Sol)

1. Применить патч к дереву (после решения автора или по вашему поручению): `patch -p1 -i build2/sol-arrow-haiku/arrow-token.patch` из корня. До применения — только dry-run, как выше.
2. Прогнать P0-парсер на четырёх кейсах тем же средством, которым работает `tests/parser/current` (см. `tests/parser/README.ru.md`). Сверить вывод с колонкой «После правки» и с `candidate-expectations.json`.
3. Регрессия: все записи `tests/parser/current/expectations.json` должны совпасть. Особенно `t236_q07_c_arrow.lmx` (`c.p->q` — один атом) и `double_colon_*`.

## 5. Что правка не решает

- **Потребитель атома `->` не найден.** В L2-фронтенде строка `"->"` встречается только как текст C-вывода (`selfbuild/src/l2src/l1_backend_emit.lm2:110, 171, 265, 417, 635, 699`; `l1_backend_text.lm2:434, 783`). Атом `:=` потребляют `l2_graph_build.lm2`, `l2_graph_tool.lm2`, `lmx_graph.lm2`, `p0_parser.lm2`. После правки `f :: int -> (int int)` даст атом `->`, и читатель сигнатуры должен его принять. Это отдельная проверка, не лексическая; я её не делал.
- **Не правлено**: sandbox и overlay (см. раздел 1). Решение за владельцем копии.
- **Вывод «до правки» и ожидания «после» получены чтением кода и аналогией с тестами, на запуске не проверены.**

## Файлы

- `arrow-token.patch` — правка двух копий сканера.
- `p0_scan.selfbuild.lm2`, `p0_scan.s5.lm2` — копии с правкой.
- `cases/arrow_signature.lmx`, `cases/arrow_compact.lmx`, `cases/arrow_spaced.lmx`, `cases/arrow_double_minus.lmx` — входы.
- `candidate-expectations.json` — кандидатные ожидания.
- `INSTRUCTIONS.md` — этот файл.
