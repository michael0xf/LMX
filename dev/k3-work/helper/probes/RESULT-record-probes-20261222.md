# Пробы формы записи клетки (helper, 22 декабря 2026)

Три пробы на инструменте: общая приёмка (`tools/lmx_dev/acceptance_by_tool_wsl.sh`), по одному случаю за вызов, `--jobs 1`.
Дерево: BASE 81b224b20 и один тестовый файл из `dev/k3-work/helper/kernel-3/tests/record_probe_*.lm2`. Таблица:
`probes/record-probes.tsv`. Сценарий: `probes/run-probes.sh` (один случай за вызов, ожидание памяти перед каждым переводом).
Окна: по GO Haiku, три переводы подряд, без параллели с циклом coder.

| проба | форма записи | результат | GNU time драйвера, wall / user / sys, с | пик, KiB |
| --- | --- | --- | --- | ---: |
| `record_probe_array` | `facts :[1]CellFacts`, `seen :@CellFacts @facts[0]` (форма Опуса) | перевод и сборка прошли; FAIL exit 139 (сегментирование в рантайме) | 15.12 / 11.30 / 0.78 | 113 876 |
| `record_probe_zero_c` | `facts :c.KernelAssociationFields sys.c\zero(c.KernelAssociationFields)` (вариант (в) фабла) | PASS, exit 0 | 15.38 / 11.78 / 0.67 | 110 764 |
| `record_probe_zero_plain` | та же форма без `c.` | REFUSED, exit 15: «a form is not written yet: an operation whose operands only a conversion joins» | 11.43 / 9.43 / 0.40 | 97 988 |

Время — весь вызов драйвера для случая: перевод замыкания пробы, сборка TinyCC, запуск. Свободная память при старте каждого
окна 6369–6503 MiB.

## Что в C

- `record_probe_array`: массив не во фрейме. Сгенерировано `KernelLmx * facts = l_Arrays_structure_levels_axes_count_to_re_…(…)`
  и `KernelLmx * seen = &(((((KernelLmx *)(facts->storage))))[0])`: локальный массив — запись арены, `seen` — адрес внутрь её
  хранилища. Каждое обращение к полю — вызов по имени во время исполнения: `l_Records_owner_index_method_input_to_ref(seen, 0U,
  "Visit\\walk", "kind")`. Программа падает на первом таком обращении (exit 139). Причину не нашёл.
- `record_probe_zero_c`: `KernelAssociationFields facts = (KernelAssociationFields){0};` и
  `KernelAssociationFields * seen = &facts;`: нулевой локальный объект в кадре вызова, адрес передаётся методу, который его
  заполняет; рекурсия на три уровня, на каждом уровне свои значения, проверка после возврата глубинных вызовов.
- `record_probe_zero_plain`: отказ инструмента, C не пишется.

## Вывод

- Форма для записи клетки — нулевой локальный объект раскладки с префиксом `c.` (`sys.c\zero(c.<Layout>)`). Без `c.` инструмент
  пока не пишет (exit 15).
- Форма `[1]CellFacts` с адресом не годится: это арена-запись с поиском полей по имени во время исполнения, и программа падает.
- Открыто: место объявления новой раскладочной записи клетки (`layout.lm2` или `graph`) — решает fable_pc; причина падения
  массива не найдена.
