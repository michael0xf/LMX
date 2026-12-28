# Поиск оптимума и генетические алгоритмы

Поиск оптимума и генетические алгоритмы — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Оптимизатор хранит текущего кандидата и параметры поиска. Задайте функцию оценки, выполните шаги или полный запуск, затем прочитайте найденные параметры. Генетический алгоритм дополнительно использует популяцию, отбор и мутации.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14067)

  MODULE : оптимизация

  **Результат:** (_u0 > _u1) если (_minimize == 1) (_u0 < _u1) иначе

  **Форма вызова [`optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14067):**

  ```lm2
  audio.dsp\liquid_dsp\optim_threshold_switch(input__u0 input__u1 input__minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  переключатель порога оптимизации

  переключатель порога оптимизации

  </details>

  **Реализация C:** [optim.common.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-41)

  Источник: [optim.common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-33) · [liquid.h:10103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10103) · [LMX adapter: audio.lm2:14057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14057)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e98ba5f6e6ed4a).

  <a id="reading-method-capi_f5e98ba5f6e6ed4a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19271)

  сортировать значения кандидатов по index

  **Форма вызова [`optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19271):**

  ```lm2
  audio.dsp\liquid_dsp\optim_sort(input__v input__rank input__len input__descending)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сортировать значения по index

  </details>

  **Реализация C:** [optim.common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-53)

  Источник: [optim.common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-48) · [liquid.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10119) · [LMX adapter: audio.lm2:19260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19260)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef1decf81b95cb33).

  <a id="reading-method-capi_ef1decf81b95cb33"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28350)

  **Форма вызова [`qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28350):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_copy(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-62)

  Источник: [liquid.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10223) · [LMX adapter: audio.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c249b688db89f04c).

  <a id="reading-method-capi_c249b688db89f04c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16657)

  создать object поиска method квазиньютона

  **Форма вызова [`qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16657):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_create(input__u input__userdata input__direction)
  ```

  **Реализация C:** [qs1dsearch.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-43)

  Источник: [qs1dsearch.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-42) · [liquid.h:10218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10218) · [LMX adapter: audio.lm2:16646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16646)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4fe267c3f3eb04ec).

  <a id="reading-method-capi_4fe267c3f3eb04ec"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28373)

  **Форма вызова [`qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28373):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_destroy(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-68)

  Источник: [liquid.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10222) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b75fc930a7858480).

  <a id="reading-method-capi_b75fc930a7858480"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28378)

  **Форма вызова [`qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28378):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_execute(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-240)

  Источник: [liquid.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10230) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_36d8471482c332e2).

  <a id="reading-method-capi_36d8471482c332e2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28402)

  **Форма вызова [`qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28402):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_num_steps(input__q)
  ```

  <a id="worked-capi_ce2b1f1072463abb"></a>
  **Пример на LMX · `qs1dsearch_get_num_steps`**

  Сравним результат `qs1dsearch_get_num_steps` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qs1dsearch_get_num_steps(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [qs1dsearch.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-245)

  Источник: [liquid.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10231) · [LMX adapter: audio.lm2:28397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28397)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce2b1f1072463abb).

  <a id="reading-method-capi_ce2b1f1072463abb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28359)

  **Форма вызова [`qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28359):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_opt_u(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-255)

  Источник: [liquid.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10233) · [LMX adapter: audio.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28354)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6ea4fdc0dfed443).

  <a id="reading-method-capi_e6ea4fdc0dfed443"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28364)

  **Форма вызова [`qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28364):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_opt_v(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-250)

  Источник: [liquid.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10232) · [LMX adapter: audio.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28354)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bea141e2ee8acb4).

  <a id="reading-method-capi_5bea141e2ee8acb4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18206)

  выполнить первоначальный поиск

  **Форма вызова [`qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18206):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init(input__q input__v0)
  ```

  **Реализация C:** [qs1dsearch.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-97)

  Источник: [qs1dsearch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-96) · [liquid.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10226) · [LMX adapter: audio.lm2:18198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18198)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a61d5e36111e1d2).

  <a id="reading-method-capi_7a61d5e36111e1d2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18232)

  **Форма вызова [`qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18232):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init_bounds(input__q input__vn input__vp)
  ```

  **Реализация C:** [qs1dsearch.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-174)

  Источник: [liquid.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10228) · [LMX adapter: audio.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18224)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_094aa5efabebdfbc).

  <a id="reading-method-capi_094aa5efabebdfbc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18220)

  выполнить первоначальный поиск в определенном направлении

  **Форма вызова [`qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18220):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init_direction(input__q input__v_init input__step)
  ```

  **Реализация C:** [qs1dsearch.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-127)

  Источник: [qs1dsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-126) · [liquid.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10227) · [LMX adapter: audio.lm2:18211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25b1e0b8637cb419).

  <a id="reading-method-capi_25b1e0b8637cb419"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28383)

  **Форма вызова [`qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28383):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_print(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-77)

  Источник: [liquid.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10224) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e65dc547f272989b).

  <a id="reading-method-capi_e65dc547f272989b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28388)

  **Форма вызова [`qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28388):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_reset(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-84)

  Источник: [liquid.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10225) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d82b41198ef98a33).

  <a id="reading-method-capi_d82b41198ef98a33"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28393)

  **Форма вызова [`qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28393):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_step(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-194)

  Источник: [liquid.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10229) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28368)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d87f2665c3ca8da).

  <a id="reading-method-capi_4d87f2665c3ca8da"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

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

- [`audio.dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824)

  копировать внутренние характеристики существующих хромосом (все остальные внутренние parameter должны быть равны)

  **Форма вызова [`chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_copy(input__parent input__child)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать хромосому

  </details>

  **Реализация C:** [gasearch.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-176)

  Источник: [gasearch.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-175) · [liquid.h:10287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10287) · [LMX adapter: audio.lm2:5817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d18214b273954ff5).

  <a id="reading-method-capi_d18214b273954ff5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22110)

  создать object хромосомы, переменные bit/признак

  **Форма вызова [`chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22110):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create(input__bits_per_trait input__num_traits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать хромосому с различными bit/признаками

  </details>

  **Реализация C:** [gasearch.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-101)

  Источник: [gasearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-98) · [liquid.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10276) · [LMX adapter: audio.lm2:22102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22102)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0115a0f832a3024b).

  <a id="reading-method-capi_0115a0f832a3024b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31152)

  создать object хромосомы, все черты имеют одинаковое разрешение

  **Форма вызова [`chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31152):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create_basic(input__num_traits input__bits_per_trait)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать базовую хромосому

  </details>

  **Реализация C:** [gasearch.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-139)

  Источник: [gasearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-136) · [liquid.h:10280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10280) · [LMX adapter: audio.lm2:31145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31145)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98d48f5d0a736501).

  <a id="reading-method-capi_98d48f5d0a736501"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5813)

  создать object хромосомы, клонировав родителя

  **Форма вызова [`chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5813):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create_clone(input__parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать хромосому, клонируя родителя

  </details>

  **Реализация C:** [gasearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-163)

  Источник: [gasearch.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-162) · [liquid.h:10284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10284) · [LMX adapter: audio.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5807)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a3d0ddd27d1e63d).

  <a id="reading-method-capi_5a3d0ddd27d1e63d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10727)

  Полученная хромосома _c представляет собой скрещивание родителей _p1 и _p2 на _threshold.

  **Форма вызова [`chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10727):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_crossover(input__p1 input__p2 input__c input__threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  скрестить родительские хромосомы и сохранить в дочерней _q: дочернюю хромосому

  </details>

  **Реализация C:** [gasearch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-302)

  Источник: [gasearch.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-297) · [liquid.h:10316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10316) · [LMX adapter: audio.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10717)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe6de6a38f0e5944).

  <a id="reading-method-capi_fe6de6a38f0e5944"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5769)

  Уничтожить object хромосомы

  **Форма вызова [`chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5769):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_destroy(input__c)
  ```

  **Реализация C:** [gasearch.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-186)

  Источник: [liquid.h:10291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10291) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763) · [liquid.h:10292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10292) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5414c3cf3088d77).

  <a id="reading-method-capi_f5414c3cf3088d77"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5803)

  получить количество признаков в хромосоме

  **Форма вызова [`chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5803):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_get_num_traits(input__c)
  ```

  <a id="worked-capi_35cf56ece392f5a1"></a>
  **Пример на LMX · `chromosome_get_num_traits`**

  Сравним результат `chromosome_get_num_traits` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\chromosome_get_num_traits(_c)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [gasearch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-195)

  Источник: [liquid.h:10294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10294) · [LMX adapter: audio.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5797) · [liquid.h:10295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10295) · [LMX adapter: audio.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35cf56ece392f5a1).

  <a id="reading-method-capi_35cf56ece392f5a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10753)

  инициализировать хромосому integer значениями

  **Форма вызова [`chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10753):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_init(input__c input__v)
  ```

  **Реализация C:** [gasearch.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-238)

  Источник: [gasearch.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-237) · [liquid.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10306) · [LMX adapter: audio.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfbc6a9a220c8a4c).

  <a id="reading-method-capi_cfbc6a9a220c8a4c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5775)

  Инициализирует хромосому случайным значением

  **Форма вызова [`chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5775):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_init_random(input__c)
  ```

  **Реализация C:** [gasearch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-356)

  Источник: [liquid.h:10322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10322) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763) · [liquid.h:10323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10323) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76b6164353499601).

  <a id="reading-method-capi_76b6164353499601"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10740)

  инициализировать хромосому значениями с плавающей запятой

  **Форма вызова [`chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10740):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_initf(input__c input__v)
  ```

  **Реализация C:** [gasearch.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-253)

  Источник: [gasearch.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-252) · [liquid.h:10310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10310) · [LMX adapter: audio.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10732)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d326d6322b3a846).

  <a id="reading-method-capi_5d326d6322b3a846"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10779)

  Мутирует хромосому _c в _index

  **Форма вызова [`chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10779):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_mutate(input__c input__index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  изменить bit в _index

  </details>

  **Реализация C:** [gasearch.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-271)

  Источник: [gasearch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-270) · [liquid.h:10313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10313) · [LMX adapter: audio.lm2:10770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10770)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f3b1f272915e83).

  <a id="reading-method-capi_a5f3b1f272915e83"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5781)

  Вывести значения хромосом на экран (двоичное представление)

  **Форма вызова [`chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5781):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_print(input__c)
  ```

  **Реализация C:** [gasearch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-200)

  Источник: [liquid.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10297) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763) · [liquid.h:10298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10298) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7941fccf7b6cd9e).

  <a id="reading-method-capi_e7941fccf7b6cd9e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5787)

  Вывод значений хромосом на экран (представление с плавающей запятой)

  **Форма вызова [`chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5787):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_printf(input__c)
  ```

  **Реализация C:** [gasearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-218)

  Источник: [liquid.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10300) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763) · [liquid.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10301) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_308f5d3e6855fa8a).

  <a id="reading-method-capi_308f5d3e6855fa8a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5793)

  очистить хромосому (установить признаки на ноль)

  **Форма вызова [`chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5793):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_reset(input__c)
  ```

  **Реализация C:** [gasearch.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-229)

  Источник: [gasearch.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-228) · [liquid.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10303) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b834b56fad854e0).

  <a id="reading-method-capi_6b834b56fad854e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10791)

  Возвращает integer представление хромосомы

  **Форма вызова [`chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10791):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_value(input__c input__index)
  ```

  **Реализация C:** [gasearch.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-374)

  Источник: [liquid.h:10325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10325) · [LMX adapter: audio.lm2:10783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10783) · [liquid.h:10326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10326) · [LMX adapter: audio.lm2:10783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01c1c0dfb9fba0ad).

  <a id="reading-method-capi_01c1c0dfb9fba0ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10766)

  Возвращает представление хромосомы с плавающей запятой

  **Форма вызова [`chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10766):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_valuef(input__c input__index)
  ```

  **Реализация C:** [gasearch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-364)

  Источник: [liquid.h:10329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10329) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10758) · [liquid.h:10330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10330) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa01661c00d7d056).

  <a id="reading-method-capi_fa01661c00d7d056"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14621)

  Создайте простой object gasearch; parameter задаются внутри _utility : служебная function приспособленности хромосомы

  **Форма вызова [`gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14621):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_create(input__u input__userdata input__parent input__minmax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте простой object gasearch; parameter указываются внутри _utility : служебная function приспособленности хромосомы

  </details>

  **Реализация C:** [gasearch.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-390)

  Источник: [gasearch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-385) · [liquid.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10339) · [LMX adapter: audio.lm2:14608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29352d152dae95f3).

  <a id="reading-method-capi_29352d152dae95f3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14642)

  Создайте object gasearch, указав parameter поиска.

  **Форма вызова [`gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14642):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_create_advanced(input__utility input__userdata input__parent input__minmax input__population_size input__mutation_rate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object gasearch, указав parameter поиска.

  </details>

  **Реализация C:** [gasearch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-405)

  Источник: [gasearch.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-398) · [liquid.h:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10349) · [LMX adapter: audio.lm2:14626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14626)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e35bd3226ebf1881).

  <a id="reading-method-capi_e35bd3226ebf1881"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8787)

  Уничтожить object газового поиска

  **Форма вызова [`gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8787):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object газового поиска

  </details>

  **Реализация C:** [gasearch.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-472)

  Источник: [gasearch.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-471) · [liquid.h:10364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10364) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_765cb2bf46b05db5).

  <a id="reading-method-capi_765cb2bf46b05db5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8793)

  Перебрать одну эволюцию алгоритма поиска.

  **Форма вызова [`gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8793):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_evolve(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  перебрать одну эволюцию алгоритма поиска

  </details>

  **Реализация C:** [gasearch.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-575)

  Источник: [gasearch.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-574) · [liquid.h:10390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10390) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ef1287f6804543f).

  <a id="reading-method-capi_9ef1287f6804543f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14561)

  Получите оптимальную хромосому

  **Форма вызова [`gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14561):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_getopt(input__q input__c input__utility_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить оптимальную хромосому _g: object поиска ga

  </details>

  **Реализация C:** [gasearch.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-614)

  Источник: [gasearch.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-610) · [liquid.h:10393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10393) · [LMX adapter: audio.lm2:14551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d06a34aa2f482fe2).

  <a id="reading-method-capi_d06a34aa2f482fe2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8799)

  Распечатать внутренние parameter поиска

  **Форма вызова [`gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8799):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние parameter поиска

  </details>

  **Реализация C:** [gasearch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-488)

  Источник: [gasearch.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-487) · [liquid.h:10367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10367) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bf159d9bad7157e).

  <a id="reading-method-capi_9bf159d9bad7157e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14589)

  Выполнить поиск максимального количества итераций или целевой утилиты.

  **Форма вызова [`gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14589):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_run(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните поиск _g : ga search object _tarutility : целевая утилита

  </details>

  **Реализация C:** [gasearch.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-558)

  Источник: [gasearch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-554) · [liquid.h:10382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10382) · [LMX adapter: audio.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14579)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ebd265335e861eb).

  <a id="reading-method-capi_2ebd265335e861eb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14574)

  Установить частоту мутаций для object gasearch

  **Форма вызова [`gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14574):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_set_mutation_rate(input__q input__mutation_rate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить скорость мутации

  </details>

  **Реализация C:** [gasearch.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-544)

  Источник: [gasearch.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-543) · [liquid.h:10370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10370) · [LMX adapter: audio.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13e6698285f35f65).

  <a id="reading-method-capi_13e6698285f35f65"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14603)

  Установить размер совокупности/выборки

  **Форма вызова [`gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14603):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_set_population_size(input__q input__population_size input__selection_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить размер популяции/выборки

  </details>

  **Реализация C:** [gasearch.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-504)

  Источник: [gasearch.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-500) · [liquid.h:10374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10374) · [LMX adapter: audio.lm2:14594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14594)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_027dacff78d49925).

  <a id="reading-method-capi_027dacff78d49925"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-gradient"></a>
### Поиск по градиенту

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_num_parameters` | Изменяемый вектор параметров поиска и его длина. |
| `_u`, `_utility`, `_userdata`, `_direction` | Функция оценки, её данные и направление поиска. |
| `_g` | Вектор вычисленного градиента. |
| `_max_iterations`, `_target_utility` | Условия остановки: число итераций и целевая оценка. |

- [`audio.dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18372)

  Создайте object поиска градиента _u: pointer служебной function

  **Форма вызова [`gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18372):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_create(input__userdata input__v input__num_parameters input__utility input__direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создайте object поиска градиента _u: pointer служебной function

  </details>

  **Реализация C:** [gradsearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-98)

  Источник: [gradsearch.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-92) · [liquid.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10177) · [LMX adapter: audio.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_718f0315d49916a6).

  <a id="reading-method-capi_718f0315d49916a6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8980)

  Уничтожить object градпоиска

  **Форма вызова [`gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8980):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_destroy(input__q)
  ```

  **Реализация C:** [gradsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-126)

  Источник: [liquid.h:10189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10189) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8975) · [liquid.h:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10190) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d48ab9b984391b79).

  <a id="reading-method-capi_d48ab9b984391b79"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14812)

  Выполнить поиск нескольких итераций, пока не будут выполнены критерии остановки.

  **Форма вызова [`gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14812):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пакетное выполнение поиска градиента: выполнить множество шагов и остановиться, когда критерии будут выполнены

  </details>

  **Реализация C:** [gradsearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-218)

  Источник: [gradsearch.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-216) · [liquid.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10198) · [LMX adapter: audio.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0353b1db4778515c).

  <a id="reading-method-capi_0353b1db4778515c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8986)

  Печатает текущий статус поиска

  **Форма вызова [`gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8986):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  статус печати

  </details>

  **Реализация C:** [gradsearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-136)

  Источник: [gradsearch.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-135) · [liquid.h:10192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10192) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f653b3474fc45b69).

  <a id="reading-method-capi_f653b3474fc45b69"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8971)

  Выполните итерацию одного шага, возвращая текущую утилиту.

  **Форма вызова [`gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8971):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_step(input__q)
  ```

  **Реализация C:** [gradsearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-163)

  Источник: [liquid.h:10195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10195) · [LMX adapter: audio.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8965) · [liquid.h:10196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10196) · [LMX adapter: audio.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ea29c50e10756b2).

  <a id="reading-method-capi_0ea29c50e10756b2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18353)

  Создайте простой object qnsearch; parameter указываются внутри _get_utility : pointer служебной function

  **Форма вызова [`qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18353):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_create(input__userdata input__v input__num_parameters input__u input__direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object поиска method квазиньютона

  </details>

  **Реализация C:** [qnsearch.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-69)

  Источник: [qnsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-68) · [liquid.h:10239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10239) · [LMX adapter: audio.lm2:18338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f932a6d86775346).

  <a id="reading-method-capi_3f932a6d86775346"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28119)

  Уничтожить object qnsearch

  **Форма вызова [`qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28119):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_destroy(input__g)
  ```

  **Реализация C:** [qnsearch.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-108)

  Источник: [liquid.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10251) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113) · [liquid.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10252) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ffb76280af57f9e).

  <a id="reading-method-capi_7ffb76280af57f9e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18004)

  Выполнить поиск нескольких итераций, пока не будут выполнены критерии остановки.

  **Форма вызова [`qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18004):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  **Реализация C:** [qnsearch.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-201)

  Источник: [liquid.h:10263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10263) · [LMX adapter: audio.lm2:17994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17994) · [liquid.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10267) · [LMX adapter: audio.lm2:17994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63282b56b529181b).

  <a id="reading-method-capi_63282b56b529181b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28125)

  Печатает текущий статус поиска

  **Форма вызова [`qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28125):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_print(input__g)
  ```

  **Реализация C:** [qnsearch.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-121)

  Источник: [liquid.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10254) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113) · [liquid.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10255) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f2d1c7838ff5316).

  <a id="reading-method-capi_6f2d1c7838ff5316"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28131)

  Сбрасывает внутреннее состояние

  **Форма вызова [`qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28131):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_reset(input__g)
  ```

  **Реализация C:** [qnsearch.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-133)

  Источник: [liquid.h:10257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10257) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113) · [liquid.h:10258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10258) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ff1c8464dbe6e8b).

  <a id="reading-method-capi_2ff1c8464dbe6e8b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28137)

  Выполните итерацию одного шага, возвращая текущую утилиту.

  **Форма вызова [`qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28137):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_step(input__g)
  ```

  <a id="worked-capi_1ebf5d099a40c097"></a>
  **Пример на LMX · `qnsearch_step`**

  Сверим ответ `qnsearch_step` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\qnsearch_step(_g), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [qnsearch.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-149)

  Источник: [liquid.h:10260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10260) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113) · [liquid.h:10261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10261) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28113)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ebf5d099a40c097).

  <a id="reading-method-capi_1ebf5d099a40c097"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-test-objectives"></a>
### Функции для оценки поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `_v`, `_n` | Вектор из `_n` параметров тестовой функции оценки. |
| `_userdata` | Данные, передаваемые функции оценки вызывающим алгоритмом. |

- [`audio.dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18317)

  n-мерная мультимодальная function полезности (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18317):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_multimodal(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная мультимодальная function полезности (минимум при _v = {0,0,0...}

  </details>

  **Реализация C:** [utilities.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-81)

  Источник: [utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-77) · [liquid.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10154) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a256ca722ef5a9f2).

  <a id="reading-method-capi_a256ca722ef5a9f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18325)

  n-мерная function полезности Розенброка (минимум при _v = {1,1,1...}

  **Форма вызова [`liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18325):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rosenbrock(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная function полезности Розенброка, минимум при _v = {1,1,1...}

  </details>

  **Реализация C:** [utilities.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-32)

  Источник: [utilities.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-31) · [liquid.h:10138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10138) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf40c698549ba71e).

  <a id="reading-method-capi_cf40c698549ba71e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18333)

  n-мерная спиральная function полезности (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18333):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_spiral(input__userdata input__v input__n)
  ```

  <a id="worked-capi_f3eeffc2015a3c50"></a>
  **Пример на LMX · `liquid_spiral`**

  Измерим отклонение результата `liquid_spiral` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\liquid_spiral(_userdata _v _n)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная спиральная function полезности (минимум при _v = {0,0,0...}

  </details>

  **Реализация C:** [utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-108)

  Источник: [utilities.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-104) · [liquid.h:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10162) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3eeffc2015a3c50).

  <a id="reading-method-capi_f3eeffc2015a3c50"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
