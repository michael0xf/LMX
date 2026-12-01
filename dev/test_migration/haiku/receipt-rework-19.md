# Расписка Haiku: переделка по 509351e06 и a48921a72 (SONNET-HAIKU-TESTMIG-20261129-19)

Прогонов и сборок не было. Запись только в dev/test_migration/haiku/.

## Проверка разбора

- `python -I -B dev/test_migration/sonnet/check_texts.py` по batches/01, 02, 06, p3, r1: **parsed 58 of 58**.
  Журнал: build2/test_migration/check-15/check.tsv. Разбор не принимает и не исполняет текст.
- Прежние отказы «source level decrease must be one step» устранены: дочерние тела — колонные блоки `имя:` с закрытием
  `end: имя`, внешний блок объявления — `@: Имя (` … `)`. Пробы: `end:` после `)` и внутри скобок для внешнего блока
  не разбираются (e7, e9, e10 в rework/exp, не в партиях); `end: run` внутри `@: Имя (` разбирается.
- Пустые строки внутри незакрытой формы убраны (root_path_read_os).
- Все `const:` над областью в коде R0 и в ветвях `os:` заменены на `@: Имя (` (правила 9 и 36).
- Пути `data\x` в текстах партий отсутствуют (правило 3 и правило 19 п. «Обращение data\…»).
- Ранних коротких вызовов до объявления в текстах класса A нет; в классе B оставлены взаимные ссылки и вперёд
  (`calls_unit_below`, `forward_header`, `method_above`, `root_colon_above`, `root_vertical_above`, `named_call_below`):
  видимость — Astra и Fable, вопросы Q18/Q19.
- Уточнение автора (видимости нет, инициализация одноразовая при построении чистого графа, запись прямыми переходами и
  `node\field :=`) учтено: тексты класса A пишут поля только через явный путь `:=`.

## Позиции отказов (класс C)

rework/positions.tsv: bit_mixed 7:13; bit_reference 6:9; os_unknown_name 8:25; os_branch_head 10:5;
os_branch_twice 10:5; os_implements 29:23; os_second_block 18:1. Пробы p3: static_refused_name 8:25;
static_refused_type 7:9 (проба на одну строку длиннее тела партии, поэтому 7:9 против 6:9 у партии).

## Карточки

- cards.tsv: A 19, B 33, C 8, E 2, всего 62; LF.
- define_struct_tm: класс A, исполнение не подтверждено (интерпретатор отвечает 3, native не проверен).
- entry_large, entry_negative: черновики r1, проверены Соннетом: 1011 и -12.
- Классы B с переделкой по S1 (rr2 корень, rr2 immutable, os_duplicate_refused) переведены механически, класс B.
