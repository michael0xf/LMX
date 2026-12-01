# Счётчик pwn05c: строки и исходы по норме

Opus, 30 ноября 2026. Счётчик — `dev/path_step/opus/counter5` (`98f75b577`, извлекатель `0565d3aeb`), над
опубликованной базой. Прогон: сборка 14:53–15:06, части 1–4 и самопроверки до 15:41, каждый шаг 0
(`build2/opus-s2/chain20.out`). Критерий выполнен: 167 + 166 + 166 + 166 = 665 строк побайтно равны базе, ни одна
строка без запуска инструмента; самопроверки — SUITE 17 rows, 0 failures. Строки — `pwn05c-lines.tsv`; формы
указателей по тексту программ — `pwn05c-at-forms.tsv` (`classify_at.py`).

Норма — дизайн шага пути, черновик 4 (`40de0e045`), и раздел 11 ревью Fable: имя поля для пути — объявленное имя у
листа и голова у Structure; шаг, нашедший Structure, возвращает её; путь ничего не исполняет. Порядок работ после
раздела 11: сначала общий писатель листа (`dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md`), затем кандидат шага пути.

| Строка счётчика | Источники | Исход по норме |
| --- | --- | --- |
| `PS-FN 1`, `PS-FN 3` | 26 строк набора и самопроверка `graph_private_binding` | без изменений: прежние `fn`/`sub` держат сегодняшнее имя (дизайн 3) |
| `PS-THROUGH private 0/1 1 group`, `… 2 group` | `construction_private_ref`, `private_binding`, `private_data_write`, `private_path_write`; самопроверка `graph_private_binding` | меняются: `private: (int: x 10)` — запись с одной безымянной группой; `S\x` такого поля не находит, путь — `S\private[0]\x` (ревью 2.4) |
| `PS-HEAD direct 1` | `computed_body_ambiguous_refused` | исход прежний: слово `direct` — голова двух записей вызова `direct:`; два вхождения — неоднозначно, 3 |
| `PS-DECL int 1 exec` | `own_initializer`, `received_field_read_refused`, `uninit_reference_visibility` | меняются: чтение по пути вычисляемого `int` (`Holder\p` при `int: p (touch)`) больше не исполняет его; такого поля нет, 3; путь к значению отсутствует |
| `PS-DECL double 2 ready` | `path_write_double_field` | после общего писателя `double: d …` — лист; запись по пути пишет значение в лист; наблюдаемое как сегодня |
| `PS-DECL @ …` | 22 строки (таблица ниже) | по форме значения указателя, см. ниже |
| `PW-UNINIT 3/8/9` | `sc_input_path_written_uninit`, `k3_reference_places`, `uninit_reference_visibility`, `checks_reference_path_int_takes_structure`; самопроверка `graph_mutation` | меняются: запись по пути в объявление без значения — отказ (места под значение нет; дизайн писателя, 5.6) |

## Указатели (`PS-DECL @`)

Правило автора (`290d294b6`): указатель на Structure держит адрес самой Structure. Поэтому `@: h Box`,
`@: p int @i`, `@: observed_h main\data\h` (значение — адрес: имя, путь, `@имя`) и `@: S (int: x 1)` (написанная
Structure) — листы-указатели: имя для пути — объявленное, исход прежний. Вычисляемое объявление указателя — вызов
или выражение (`@: R merge(A; B)`, `@: count_place int @(leaf\data\count)`, `@: pointer int Numbers[touch() - 6]`) —
Structure с головой `@`: путь по его объявленному имени такого поля не находит, значения по пути нет.

Строки, где путь шагает к вычисляемому указателю по его имени (по тексту программ):
- `merge_reference`: `main\data\R\a := 9` при `@: R merge(M; N; …)`;
- `merge_held`: `mytest(main\data\pack)`, `@: observed_pack main\data\pack` при `@: pack merge(…)`;
- `declare_merge`, `descriptor_merge`, `merge_nested_part`: `@: R merge(…)` в данных `main`, чтение
  `main\data\R` в корне (`observed_*`).

В них исход меняется: путь к результату `merge` по имени места — отказ 3; строки уходят в перевод тестов. Прочие
строки `PS-DECL @` (`admission_structure_snapshot`, `copy_held_state`, `declare_forms`, `k3_reference_places`,
`known_data_deferred`, `known_data_mutable_alias`, `place_reference_launch`, `reference_alias`,
`reference_int_work`, `reference_work`, `root_frame_snapshots`, `struct_index`, `typeof`,
`received_assignment_snapshots`, `received_structure_values`) шагают к указателям-адресам или к написанным
Structure: исход прежний. Без программы `.lm3`: `fn_return_forms`, `path_context_alias_chain`,
`path_write_native_level2` — их источники проверю до кандидата.

Открыто: пустая группа `@: held ()` (`received_assignment_snapshots`) — пустая написанная Structure, лист; так её
и считаю. Что делает построитель с указателем-адресом сегодня (запись вида 4 с отложенностью `@`), меняет дизайн
указателей; этот срез даёт им объявленное имя через признак "значение — адрес или написанная Structure".
