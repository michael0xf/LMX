# Поиск оптимума и генетические алгоритмы

Поиск оптимума и генетические алгоритмы — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Оптимизатор хранит текущего кандидата и параметры поиска. Задайте функцию оценки, выполните шаги или полный запуск, затем прочитайте найденные параметры. Генетический алгоритм дополнительно использует популяцию, отбор и мутации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-optimization"></a>
## Поиск оптимума и генетические алгоритмы


<a id="family-dsp-search1d"></a>
### Одномерный поиск

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_u`, `_userdata`, `_direction`, `_minimize` | Функция оценки, её данные и направление поиска: минимум или максимум. |
| `_v0`, `_vn`, `_vp`, `_v_init`, `_step` | Начальная точка/границы и шаг одномерного поиска. |
| `_v`, `_rank`, `_len`, `_descending` | Массив значений, выходной порядок индексов, число элементов и направление сортировки. |
| `_u0`, `_u1` | Значения оценок, между которыми выбирает пороговая функция. |

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L47729)
- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L47728) — Отсортировать значения кандидатов по индексу.
- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L47913)
- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47914)
- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47915)
- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47916)
- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L47917)
- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L47918)
- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L47919)
- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L47920)
- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L47921)
- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L47922)
- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47923)
- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L47924)
- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47925)


<a id="family-dsp-genetic"></a>
### Генетический поиск

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_c`, `_parent`, `_child`, `_p1`, `_p2` | Хромосома и родители/результат копирования, скрещивания или мутации. |
| `_bits_per_trait`, `_num_traits`, `_index`, `_v` | Разрядность признаков, их число, индекс признака и присваиваемое ему значение. |
| `_utility`, `_userdata`, `_minmax` | Функция оценки, пользовательские данные и выбор минимума/максимума. |
| `_population_size`, `_mutation_rate` | Размер популяции и вероятность мутации. |
| `_max_iterations`, `_target_utility`, `_utility_opt` | Лимит итераций, целевая оценка и место для найденной оценки. |

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L46265) — Скопировать признаки хромосомы; остальные внутренние параметры должны совпадать.
- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L46266) — Создать хромосому с разной разрядностью признаков.
- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L46267) — Создать хромосому с одинаковой разрядностью всех признаков.
- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L46268) — Создать хромосому копированием родителя.
- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L46269) — Получить хромосому `_c` скрещиванием родителей `_p1` и `_p2` в позиции `_threshold`.
- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46270) — Удалить объект хромосомы.
- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L46271) — Получить число признаков хромосомы.
- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L46272) — Инициализировать хромосому целыми значениями.
- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L46273) — Инициализировать хромосому случайным значением.
- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L46274) — Инициализировать хромосому значениями с плавающей точкой.
- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L46275) — Мутировать хромосому `_c` в позиции `_index`.
- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L46276) — Вывести значения хромосомы в двоичном виде.
- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L46277) — Вывести значения хромосомы в формате с плавающей точкой.
- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L46278) — Обнулить признаки хромосомы.
- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L46279)
- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L46280)
- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L46968) — Создать простой объект генетического поиска с внутренними параметрами.
- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L46969) — Создать объект генетического поиска с заданными параметрами.
- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46970) — Удалить объект генетического поиска.
- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L46971) — Выполнить одно поколение эволюционного поиска.
- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L46972)
- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L46973) — Вывести внутренние параметры поиска.
- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L46974) — Выполнять поиск до предела итераций или достижения целевой полезности.
- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L46975) — Задать частоту мутаций генетического поиска.
- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L46976) — Задать размер популяции и отбора.


<a id="family-dsp-gradient"></a>
### Поиск по градиенту

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_num_parameters` | Изменяемый вектор параметров поиска и его длина. |
| `_u`, `_utility`, `_userdata`, `_direction` | Функция оценки, её данные и направление поиска. |
| `_g` | Вектор вычисленного градиента. |
| `_max_iterations`, `_target_utility` | Условия остановки: число итераций и целевая оценка. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47015) — Создать объект градиентного поиска.
- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47016) — Удалить объект градиентного поиска.
- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47017) — Выполнять итерации поиска до выполнения условий остановки.
- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47018) — Вывести текущее состояние поиска.
- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47019) — Выполнить одну итерацию и вернуть текущую полезность.
- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47863) — Создать простой объект квазиньютоновского поиска с внутренними параметрами.
- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47864) — Удалить объект квазиньютоновского поиска.
- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47865) — Выполнять итерации поиска до выполнения условий остановки.
- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47866) — Вывести текущее состояние поиска.
- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L47867)
- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47868) — Выполнить одну итерацию и вернуть текущую полезность.


<a id="family-dsp-test-objectives"></a>
### Функции для оценки поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `_v`, `_n` | Вектор из `_n` параметров тестовой функции оценки. |
| `_userdata` | Данные, передаваемые функции оценки вызывающим алгоритмом. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L47330) — Вычислить n-мерную мультимодальную целевую функцию с минимумом при `_v = {0,0,0,…}`.
- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L47353) — Вычислить n-мерную целевую функцию Rosenbrock с минимумом при `_v = {1,1,1,…}`.
- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L47357) — Вычислить n-мерную спиральную целевую функцию с минимумом при `_v = {0,0,0,…}`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
