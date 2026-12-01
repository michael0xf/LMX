# Вопросы части 2 (tests/parser), Haiku

Запрос Соннета -14, -15. Таблица свидетельств: [evidence-parser.tsv](evidence-parser.tsv), сборка: [build_part2.py](build_part2.py).
Карточки: [cards-part2.tsv](cards-part2.tsv), сборка: [build_part2_cards.py](build_part2_cards.py). `cards.tsv` не меняется.
Прогонов не было. Эталоны деревьев не менялись.

## Состав (проверено по base 2b3f59f0a)

- `current`: 55 исходников: 52 с заголовками fn/sub (аудит `current_p0_fn_sub_sources` — 52; `expectations.json` — по одной записи на каждый) и 3 `receiveMessage_*` без заголовков (добавлены по -25).
- `imported`: 50 исходников fn/sub, владелец haiku (файлы `files.tsv`).
- `previous-l1`: 23 строки владельца haiku (goldens `.stdout`, `divergences.json`, `.gitattributes`).
- Итого 128 (current 55, imported 50, previous-l1 23). В запросе -14 названо 105 (current 55 + imported 50); 125 было до -25.

## Вопросы

- Q-P2-1. Закрыто ответом Соннета -25: три лишних — `receiveMessage_colon_paren.lmx`, `receiveMessage_paren.lmx`, `receiveMessage_vertical.lmx` (прежняя форма сообщения, без fn/sub). Карточки добавлены в `cards-part2.tsv` (класс D, причина: `expectations.json` — exit 0 и точное P0-дерево старого имени `receiveMessage`). `build_part2.py` добавляет их по имени.
- Q-P2-2. `imported` (50) и `previous-l1` (23): читает ли их действующая команда. Свидетельство:
  `tools/run_parser.py` при профиле `historical` (по умолчанию) берёт 131 случай манифеста `tests/l1/legacy_p0_manifest.txt`
  (стадия 03-l1) через индекс `provenance/parser-tests.json`; профиль `previous-l1` берёт `divergences.json` (23 имени,
  22 строки владельца haiku названы в `stdout_file`); профиль `current` берёт `expectations.json`.
  Из 50 fn/sub `imported` манифестом названы 23, 27 не читаются ни одной командой. Из `previous-l1` — 22 читаются,
  1 не читается (`.gitattributes`).
  Вопрос: роль профилей `historical` и `previous-l1` — живой gate или история. Наименьший пример: `python tools/run_parser.py
  --parser PATH --profile historical` выбирает 131 случай. Варианты: (а) классы E, профиль остаётся живым gate;
  (б) классы E с заменой профиля. Рекомендация: (а) до решения Codex.
- Q-P2-3. Роль класса D (53 текущих карточки: 50 исходников fn/sub и 3 `receiveMessage_*`): категории аудита `legacy_wrapper_parse_tree_positive` (30) и
  `legacy_internal_type_lowering_positive` (20). Рекомендация: для обеих — «история» (дерево старой формы fn/sub сохраняется
  как контроль); замена возможна только после решения Codex о современной форме. Текст не готовится.
- Q-P2-4. Класс C (2 исходника): `tests/parser/current/depth_dotted_fn_head_refused.lmx` (`fn: a.b (x)`, диагностика `6@1:6`)
  и `tests/parser/current/t236_e04_array_in_function.lmx` (`fn: f`, категория `intentional_negative_parser_or_lowering`).
  Причина отказа сохраняется в карточке; текст не готовится, потому что переписывание в современную форму изменило бы
  причину (правило C). Вопроса по существу нет; нужна проверка Соннетом, что причина `6@1:6` и второй отказ названы верно.
- Q-P2-5. Во всех карточках части 2 текст не готовится (классы C, D, E). Эталоны деревьев (`tests/parser/*/goldens`,
  `expectations.json`) не менялись.
