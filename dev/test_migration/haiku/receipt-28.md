# Расписка Haiku: аудит партий 01, 02, 06, p3 по приёмке (SONNET-HAIKU-TESTMIG-20261129-28)

Проверено: 55 текстов (партия 01 — 15 файлов, 02 — 15, 06 — 23, p3 — 2). Скрипты и таблицы лежат в dev/test_migration/haiku
(audit_*.py, audit_*.tsv, controls/, update_cards28.py). Тексты партий не менялись. Коммитов нет.

## 1. Формалы — первые объявленные места области

Формалы взяты из базового заголовка `fn:`/`sub:` (`git show 2b3f59f0a`); при нескольких ветвях с одним именем
заголовки сопоставляются по порядку (win, затем default). Проверено 109 областей — нарушений 0.

Не сопоставлены 24 области; для них формалов в базе нет:
- структуры данных без тела: A, B (os_implements, os_implements_refused), State (os_walk_values, root_path_read_*),
  sub_call_state (sub_call_*), Integer и Extra (rr2_qualified_merge_*);
- entry-тексты `run_case` с телом `run()`: в базе `fn: run () int`, формалов нет (suite/entry_*, define_struct_tm).

## 2. Остатки и вызовы

- `fn:`/`sub:` в текстах партий: 0 (во всех 55 файлах).
- Вызовы необъявленных областей: 0 (области объявлены в том же тексте).
- Двойная квалификация: 1 найденный путь — `mix_case\os_mix\last` в копии партии 06 os_walk_values (строки 57 и 59).
  Это не вызов: чтение локального поля `last` по явному пути после вызова; правило 26 требует именно эту форму.
  В копии партии 01 такого пути нет. Решение за Соннетом (возможно, назвать этот случай отдельно).

## 3. Исполняемые тексты (run_texts.py)

- Прогоняются: 17 текстов (без блока os:, скалярной ссылки и define:); 18 прогонов с контролем.
- `.expected` для этих текстов нет: в tests/l2 их нет, в selfbuild/tests/{bits,cdoor,os,os_twins,suite} тоже.
  Ожидание взято из числа в tests/l2/suite.tsv или smoke*.tsv; для unit-близнецов строки нет, ожидание 7 — по правилу 34
  (это допущение).
- PASS (10): sub_call_unit (01, 06), hidden_input_unit (02, 06), recursion_unit (02, 06), entry_large 1011 (02, 06),
  entry_negative -12 (02, 06).
- FAIL (8):
  - bit_values (01, 06): ответ 4, ожидание 7. Беззнаковые значения и битовые операторы не исполняются
    (BITWISE-OPERATORS-NOT-CLASSIFIED, шапка bit_values.lm2). Код 4 не отделён от ошибки переделки.
  - root_path_read_unit (02): ответ 5, ожидание 7. Голое имя Structure `State` как фактический аргумент (разбор -22, -23).
  - unit_rr2_qualified_merge_root (01): ответ 3, ожидание 7. Не разобрано (класс B, S1).
  - unit_rr2_qualified_merge_immutable (02): ответ 3, ожидание 7. Не разобрано (класс B, S1).
  - bit_mixed_refused (01, 06) и контроль controls/bit_mixed_control.lm2: ответ 2 — см. п. 4.

Значения конечного графа с `.expected` не сравнивались: эталонов нет. Сравнение — только с числами реестра.

## 4. Отказные тексты, которые прогоняются, и их контроли

- bit_mixed_refused (01 и 06) — отказ 5:9 («mixed numeric types»). Прогон даёт ответ 2, не отказ CHECK
  (CHECK здесь не воспроизводится: translate закрыт). Контроль controls/bit_mixed_control.lm2 (оба операнда `unsigned`,
  ожидание 7) тоже даёт 2: интерпретатор не исполняет `&`. Контроль с выходом 0/PASS НЕ подтверждён.
- Остальные отказные тексты не прогоняются (блок os: или скалярная ссылка), контроль по этому правилу не требуется.
  Их отказ здесь не проверен: os_unknown_name_refused, os_branch_head_refused, os_branch_twice_refused,
  os_implements_refused, os_second_block_refused, os_unselected_invalid, os_duplicate_refused, bit_reference_refused,
  static_refused_name, static_refused_type.

## 5. Не прогоняются (38 текстов)

- блок os: — 29 текстов; блок os: и define: — 2; скалярная ссылка — 6; скалярная ссылка и define: — 1.
- В карточках (cards.tsv: 30 строк; cards-part3.tsv: 2 строки) записано: «прогон 28: не прогоняется (<причина>)»
  или «прогон 28: PASS/FAIL, ответ N (ожидание M); <причина>».

## 6. Карточки партии 06

В cards.tsv строк партии 06 нет. Пары копий описаны в pairs-06.md (56 упоминаний selfbuild/tests). Заметки о прогоне
06 записаны в audit_run.tsv, не в cards.tsv.

## 7. Что не сходится с приёмкой (для Соннета)

1. Контроль отказа bit_mixed_refused не проходит прогоном (ответ 2 из-за `&`). Отказ 5:9 не подтверждён.
2. FAIL с кодами 3 и 4 (bit_values 4; rr2 3) не отделены от ошибок переделки: по правилу коды 3 и 4 отвечают и на ошибки.
3. Ожидание unit-близнецов 7 не записано в реестре (допущение по правилу 34).
4. Двойная квалификация — чтение `mix_case\os_mix\last` в копии 06: нужна ваша оценка.
5. Карточек партии 06 в cards.tsv нет (есть в pairs-06.md).

## 8. SHA-256

Digest партий (сортированный список файлов; sha256 каждого файла):
- batches/01: 50b997350cc804f3530d936a277f969c289df98afe6bd007cc7d51179e50c27f (15 файлов)
- batches/02: 30796aa6855c08844944d03991afb2b2956705c56ce041f4e83dd27a1e552a16 (15 файлов)
- batches/06: cc7ca2375f6c1d1f7957eb5c94fa5fedfc4a0eb6c590f546440a43c41d0d3b64 (23 файла)
- batches/p3: 83eaa68df6c3ec0f28a23e2d60faff4329f14ccebd16b17317d0d29a6979ea02 (2 файла)

Файлы аудита:
- bcb9ad76ca2dc75d7591587c2afb2eb5bfe7624bbdccf967196b2e98636423d2  audit_scan.py
- 26fc343095f5cdda68b34d7f60c4609dbe86d2ba6a9aa9bd0a7890c0ebce441b  audit_formals.py
- e9223ab7f9cc477ef0299c38c0ba295648d98224dc9003ef337bc9112f397dd6  audit_classify.py
- c1cbee589b06e67209cc78ed83402c5d64c7b7d1a46f72cbfb173cb37c07b4a6  audit_classify.tsv
- 64446ae9c8237bd4a7f8ce0e591078895f1deefbf3b7280314818c2a2d8149db  audit_run.py
- 435367b1bb716a2c5fb6b993705308afbf2b55ace08b4468d544fd12ed8a9a5d  audit_run.tsv
- b2f6f63fa4f93141fc574b188e81efd9b53b41c591408522a20108dc42e3b3b4  controls/bit_mixed_control.lm2
- 9758fcc4f708b35ba2ecef8437a28b686c701e8ca05359ff566d49b068ff8b03  update_cards28.py
- 89885c4139c1a43b0e45a371fde7f4c7bc0129782b0a050e569ba9cf0f7dda91  cards.tsv
- 14d195eb2752e93772f0cb91e228d6ec093087a7cd7cedfa6751b5d2cedc4e2c  part3/cards-part3.tsv
