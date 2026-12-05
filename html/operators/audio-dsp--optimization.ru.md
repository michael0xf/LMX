# Поиск оптимума и генетические алгоритмы

Поиск оптимума и генетические алгоритмы — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-optimization"></a>
## Поиск оптимума и генетические алгоритмы

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L653) — Скопировать признаки хромосомы; остальные внутренние параметры должны совпадать.
- [`audio\dsp\chromosome_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L654) — Создать хромосому с разной разрядностью признаков.
- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L655) — Создать хромосому с одинаковой разрядностью всех признаков.
- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L656) — Создать хромосому копированием родителя.
- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L657) — Получить хромосому `_c` скрещиванием родителей `_p1` и `_p2` в позиции `_threshold`.
- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L658) — Удалить объект хромосомы.
- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L659) — Получить число признаков хромосомы.
- [`audio\dsp\chromosome_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L660) — Инициализировать хромосому целыми значениями.
- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L661) — Инициализировать хромосому случайным значением.
- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L662) — Инициализировать хромосому значениями с плавающей точкой.
- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L663) — Мутировать хромосому `_c` в позиции `_index`.
- [`audio\dsp\chromosome_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L664) — Вывести значения хромосомы в двоичном виде.
- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L665) — Вывести значения хромосомы в формате с плавающей точкой.
- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L666) — Обнулить признаки хромосомы.
- [`audio\dsp\chromosome_value`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L667)
- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L668)
- [`audio\dsp\gasearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1360) — Создать простой объект генетического поиска с внутренними параметрами.
- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1361) — Создать объект генетического поиска с заданными параметрами.
- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1362) — Удалить объект генетического поиска.
- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1363) — Выполнить одно поколение эволюционного поиска.
- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1364)
- [`audio\dsp\gasearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1365) — Вывести внутренние параметры поиска.
- [`audio\dsp\gasearch_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1366) — Выполнять поиск до предела итераций или достижения целевой полезности.
- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1367) — Задать частоту мутаций генетического поиска.
- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1368) — Задать размер популяции и отбора.
- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1408) — Создать объект градиентного поиска.
- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1409) — Удалить объект градиентного поиска.
- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1410) — Выполнять итерации поиска до выполнения условий остановки.
- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1411) — Вывести текущее состояние поиска.
- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1412) — Выполнить одну итерацию и вернуть текущую полезность.
- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1733) — Вычислить n-мерную мультимодальную целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1756) — Вычислить n-мерную целевую функцию Rosenbrock с минимумом при `_v = {1,1,1,…}`.
- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1760) — Вычислить n-мерную спиральную целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2276) — Создать простой объект квазиньютоновского поиска с внутренними параметрами.
- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2277) — Удалить объект квазиньютоновского поиска.
- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2278) — Выполнять итерации поиска до выполнения условий остановки.
- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2279) — Вывести текущее состояние поиска.
- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2280)
- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2281) — Выполнить одну итерацию и вернуть текущую полезность.
- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2326)
- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2327)
- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2328)
- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2329)
- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2330)
- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2331)
- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2332)
- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2333)
- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2334)
- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2335)
- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2336)
- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2337)
- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2338)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
