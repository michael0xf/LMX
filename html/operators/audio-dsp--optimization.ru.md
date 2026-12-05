# Поиск оптимума и генетические алгоритмы

Поиск оптимума и генетические алгоритмы — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Оптимизатор хранит текущего кандидата и параметры поиска. Задайте функцию оценки, выполните шаги или полный запуск, затем прочитайте найденные параметры. Генетический алгоритм дополнительно использует популяцию, отбор и мутации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-optimization"></a>
## Поиск оптимума и генетические алгоритмы


<a id="family-dsp-search1d"></a>
### Одномерный поиск

- `audio\dsp\optim_threshold_switch`
- `audio\dsp\optim_sort` — Отсортировать значения кандидатов по индексу.
- `audio\dsp\qs1dsearch_copy`
- `audio\dsp\qs1dsearch_create`
- `audio\dsp\qs1dsearch_destroy`
- `audio\dsp\qs1dsearch_execute`
- `audio\dsp\qs1dsearch_get_num_steps`
- `audio\dsp\qs1dsearch_get_opt_u`
- `audio\dsp\qs1dsearch_get_opt_v`
- `audio\dsp\qs1dsearch_init`
- `audio\dsp\qs1dsearch_init_bounds`
- `audio\dsp\qs1dsearch_init_direction`
- `audio\dsp\qs1dsearch_print`
- `audio\dsp\qs1dsearch_reset`
- `audio\dsp\qs1dsearch_step`


<a id="family-dsp-genetic"></a>
### Генетический поиск

- `audio\dsp\chromosome_copy` — Скопировать признаки хромосомы; остальные внутренние параметры должны совпадать.
- `audio\dsp\chromosome_create` — Создать хромосому с разной разрядностью признаков.
- `audio\dsp\chromosome_create_basic` — Создать хромосому с одинаковой разрядностью всех признаков.
- `audio\dsp\chromosome_create_clone` — Создать хромосому копированием родителя.
- `audio\dsp\chromosome_crossover` — Получить хромосому `_c` скрещиванием родителей `_p1` и `_p2` в позиции `_threshold`.
- `audio\dsp\chromosome_destroy` — Удалить объект хромосомы.
- `audio\dsp\chromosome_get_num_traits` — Получить число признаков хромосомы.
- `audio\dsp\chromosome_init` — Инициализировать хромосому целыми значениями.
- `audio\dsp\chromosome_init_random` — Инициализировать хромосому случайным значением.
- `audio\dsp\chromosome_initf` — Инициализировать хромосому значениями с плавающей точкой.
- `audio\dsp\chromosome_mutate` — Мутировать хромосому `_c` в позиции `_index`.
- `audio\dsp\chromosome_print` — Вывести значения хромосомы в двоичном виде.
- `audio\dsp\chromosome_printf` — Вывести значения хромосомы в формате с плавающей точкой.
- `audio\dsp\chromosome_reset` — Обнулить признаки хромосомы.
- `audio\dsp\chromosome_value`
- `audio\dsp\chromosome_valuef`
- `audio\dsp\gasearch_create` — Создать простой объект генетического поиска с внутренними параметрами.
- `audio\dsp\gasearch_create_advanced` — Создать объект генетического поиска с заданными параметрами.
- `audio\dsp\gasearch_destroy` — Удалить объект генетического поиска.
- `audio\dsp\gasearch_evolve` — Выполнить одно поколение эволюционного поиска.
- `audio\dsp\gasearch_getopt`
- `audio\dsp\gasearch_print` — Вывести внутренние параметры поиска.
- `audio\dsp\gasearch_run` — Выполнять поиск до предела итераций или достижения целевой полезности.
- `audio\dsp\gasearch_set_mutation_rate` — Задать частоту мутаций генетического поиска.
- `audio\dsp\gasearch_set_population_size` — Задать размер популяции и отбора.


<a id="family-dsp-gradient"></a>
### Поиск по градиенту

- `audio\dsp\gradsearch_create` — Создать объект градиентного поиска.
- `audio\dsp\gradsearch_destroy` — Удалить объект градиентного поиска.
- `audio\dsp\gradsearch_execute` — Выполнять итерации поиска до выполнения условий остановки.
- `audio\dsp\gradsearch_print` — Вывести текущее состояние поиска.
- `audio\dsp\gradsearch_step` — Выполнить одну итерацию и вернуть текущую полезность.
- `audio\dsp\qnsearch_create` — Создать простой объект квазиньютоновского поиска с внутренними параметрами.
- `audio\dsp\qnsearch_destroy` — Удалить объект квазиньютоновского поиска.
- `audio\dsp\qnsearch_execute` — Выполнять итерации поиска до выполнения условий остановки.
- `audio\dsp\qnsearch_print` — Вывести текущее состояние поиска.
- `audio\dsp\qnsearch_reset`
- `audio\dsp\qnsearch_step` — Выполнить одну итерацию и вернуть текущую полезность.


<a id="family-dsp-test-objectives"></a>
### Функции для оценки поиска

- `audio\dsp\liquid_multimodal` — Вычислить n-мерную мультимодальную целевую функцию с минимумом при `_v = {0,0,0,…}`.
- `audio\dsp\liquid_rosenbrock` — Вычислить n-мерную целевую функцию Rosenbrock с минимумом при `_v = {1,1,1,…}`.
- `audio\dsp\liquid_spiral` — Вычислить n-мерную спиральную целевую функцию с минимумом при `_v = {0,0,0,…}`.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
