# Изменение частоты дискретизации

Изменение частоты дискретизации — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Resampling меняет частоту дискретизации. Интерполяция увеличивает число отсчётов, децимация уменьшает, а рациональный преобразователь использует отношение двух целых чисел. Для произвольного отношения учитывается фактически полученное число выходных отсчётов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Изменение частоты дискретизации с интерполяцией и децимацией.


<a id="family-dsp-dds"></a>
### Синтез и перенос частоты DDS

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | DDS-decimator принимает `2^num_stages` входных отсчётов и записывает один; interpolator принимает один и записывает `2^num_stages`. |

- [`audio.dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L10984)

  Запустите object DDS как дециматор.

  **Форма вызова [`dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L10984):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dds.proto.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-288)

  Источник: [liquid.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5421) · [LMX adapter: audio.lm2:10975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10975) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [LMX adapter: audio.lm2:10975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_093a72c8e80d8d4d).

  <a id="reading-method-capi_093a72c8e80d8d4d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6109)

  Получить задержку (выборки) при работе в качестве дециматора

  **Форма вызова [`dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6109):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_delay_decim(input__q)
  ```

  <a id="worked-capi_2fcd4745ff27e16c"></a>
  **Пример на LMX · `dds_cccf_get_delay_decim`**

  Измерим отклонение результата `dds_cccf_get_delay_decim` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\dds_cccf_get_delay_decim(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [dds.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-273)

  Источник: [liquid.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5418) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6103) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6103)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2fcd4745ff27e16c).

  <a id="reading-method-capi_2fcd4745ff27e16c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6141)

  Получить задержку (выборки) при работе в качестве интерполятора

  **Форма вызова [`dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6141):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_delay_interp(input__q)
  ```

  **Реализация C:** [dds.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-262)

  Источник: [liquid.h:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5415) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6135) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6135)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b83471513bfbbde).

  <a id="reading-method-capi_1b83471513bfbbde"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L10957)

  Запустите object DDS в качестве интерполятора.

  **Форма вызова [`dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L10957):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dds.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=ru#line-333)

  Источник: [liquid.h:5429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5429) · [LMX adapter: audio.lm2:10947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10947) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5437) · [LMX adapter: audio.lm2:10947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10947)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af1c32c83d3c1d74).

  <a id="reading-method-capi_af1c32c83d3c1d74"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_k` | Эквалайзер принимает `_k` входных отсчётов, сдвигает историю и записывает один выходной `_y`. |

- [`audio.dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11499)

  Выполнить эквалайзер как дециматор

  **Форма вызова [`eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11499):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_decim_execute(input__q input__x input__y input__k)
  ```

  <a id="worked-capi_0f4a7b6c6528289d"></a>
  **Пример на LMX · `eqlms_cccf_decim_execute`**

  Сверим ответ `eqlms_cccf_decim_execute` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\eqlms_cccf_decim_execute(_q _x _y _k)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-354)

  Источник: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1544) · [LMX adapter: audio.lm2:11488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11488) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f4a7b6c6528289d).

  <a id="reading-method-capi_0f4a7b6c6528289d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11666)

  Выполнить эквалайзер как дециматор

  **Форма вызова [`eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11666):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_decim_execute(input__q input__x input__y input__k)
  ```

  **Реализация C:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-354)

  Источник: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1544) · [LMX adapter: audio.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11655) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11655)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04d8e8c463176d7c).

  <a id="reading-method-capi_04d8e8c463176d7c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-msresamp"></a>
### Многоступенчатое изменение частоты

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_r`, `_type`, `_num_stages` | Отношение output/input либо направление и число каскадов с отношением `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Вход из `_nx` отсчётов, выходной буфер и место для фактически записанного числа `_ny`. |
| `_num_input` | Число будущих входных отсчётов для расчёта требуемой вместимости выхода. |
| `_fc`, `_f0`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio.dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26998)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26998):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_copy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-166)

  Источник: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5241) · [LMX adapter: audio.lm2:26992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26992) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:26992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26992)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b89e5379183ad62).

  <a id="reading-method-capi_4b89e5379183ad62"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15688)

  Создайте многоэтапный полуполосный передискретизатор как дециматор или интерполятор.

  **Форма вызова [`msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15688):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **Реализация C:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5228) · [LMX adapter: audio.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15676) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15676)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1d7abb291a9a3de9).

  <a id="reading-method-capi_1d7abb291a9a3de9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27024)

  Уничтожить многоступенчатый полуполосный ресемплер, освободив всю внутреннюю memory.

  **Форма вызова [`msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27024):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_destroy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-203)

  Источник: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5244) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c451cf72d68c8cca).

  <a id="reading-method-capi_c451cf72d68c8cca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17109)

  Выполнить многоэтапный ресемплер, M = 2^num_stages LIQUID_RESAMP_INTERP: вход: 1, выход: M LIQUID_RESAMP_DECIM: вход: M, выход: 1

  **Форма вызова [`msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17109):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-327)

  Источник: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5265) · [LMX adapter: audio.lm2:17099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17099) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:17099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17099)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_169b100389d97e4a).

  <a id="reading-method-capi_169b100389d97e4a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27008)

  Получить групповую задержку (количество выходных выборок)

  **Форма вызова [`msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27008):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-293)

  Источник: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5262) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27002) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67d40e5282a593b2).

  <a id="reading-method-capi_67d40e5282a593b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27052)

  Получить количество этапов полуполосной передискретизации в object

  **Форма вызова [`msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27052):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_num_stages(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-281)

  Источник: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5256) · [LMX adapter: audio.lm2:27046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27046) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27046)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bba7c46a01ce509e).

  <a id="reading-method-capi_bba7c46a01ce509e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27014)

  Получите многоступенчатую частоту полуполосной передискретизации

  **Форма вызова [`msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27014):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_rate(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-275)

  Источник: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5253) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27002) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4a60785aab4c26d).

  <a id="reading-method-capi_b4a60785aab4c26d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27030)

  Получить type повторной выборки (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Форма вызова [`msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27030):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_type(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5259) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89cacec65e633c15).

  <a id="reading-method-capi_89cacec65e633c15"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27036)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27036):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_print(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-229)

  Источник: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5247) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5224dfcb1270c652).

  <a id="reading-method-capi_5224dfcb1270c652"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27042)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27042):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_reset(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-260)

  Источник: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5250) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4e74262ead2e052).

  <a id="reading-method-capi_b4e74262ead2e052"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27063)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27063):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_copy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-166)

  Источник: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5241) · [LMX adapter: audio.lm2:27057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27057) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27057)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6f651786145334d).

  <a id="reading-method-capi_b6f651786145334d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15704)

  Создайте многоэтапный полуполосный передискретизатор как дециматор или интерполятор.

  **Форма вызова [`msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15704):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **Реализация C:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5228) · [LMX adapter: audio.lm2:15692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15692) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:15692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15692)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18d18b289af24553).

  <a id="reading-method-capi_18d18b289af24553"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27089)

  Уничтожить многоступенчатый полуполосный ресемплер, освободив всю внутреннюю memory.

  **Форма вызова [`msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27089):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_destroy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-203)

  Источник: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5244) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e43df49cbdcf504).

  <a id="reading-method-capi_0e43df49cbdcf504"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17124)

  Выполнить многоэтапный ресемплер, M = 2^num_stages LIQUID_RESAMP_INTERP: вход: 1, выход: M LIQUID_RESAMP_DECIM: вход: M, выход: 1

  **Форма вызова [`msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17124):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-327)

  Источник: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5265) · [LMX adapter: audio.lm2:17114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17114) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:17114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17114)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2856e364806d25c4).

  <a id="reading-method-capi_2856e364806d25c4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27073)

  Получить групповую задержку (количество выходных выборок)

  **Форма вызова [`msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27073):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-293)

  Источник: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5262) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27067) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ace094bbffe8ce7b).

  <a id="reading-method-capi_ace094bbffe8ce7b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27117)

  Получить количество этапов полуполосной передискретизации в object

  **Форма вызова [`msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27117):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_num_stages(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-281)

  Источник: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5256) · [LMX adapter: audio.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27111) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27111)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_440292606a324f00).

  <a id="reading-method-capi_440292606a324f00"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27079)

  Получите многоступенчатую частоту полуполосной передискретизации

  **Форма вызова [`msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27079):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_rate(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-275)

  Источник: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5253) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27067) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_397bcb415fb25fcd).

  <a id="reading-method-capi_397bcb415fb25fcd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27095)

  Получить type повторной выборки (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Форма вызова [`msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27095):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_type(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5259) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8c0593a000ce20f).

  <a id="reading-method-capi_d8c0593a000ce20f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27101)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27101):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_print(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-229)

  Источник: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5247) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1bc20cd6113a874).

  <a id="reading-method-capi_e1bc20cd6113a874"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27107)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27107):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_reset(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-260)

  Источник: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5250) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e9af44b37bbbbf5).

  <a id="reading-method-capi_4e9af44b37bbbbf5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27128)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27128):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_copy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-166)

  Источник: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5241) · [LMX adapter: audio.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27122) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27122)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_52ba4f7682233ace).

  <a id="reading-method-capi_52ba4f7682233ace"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15720)

  Создайте многоэтапный полуполосный передискретизатор как дециматор или интерполятор.

  **Форма вызова [`msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15720):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **Реализация C:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5228) · [LMX adapter: audio.lm2:15708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15708) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:15708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15708)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dee35009e32a16a4).

  <a id="reading-method-capi_dee35009e32a16a4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27154)

  Уничтожить многоступенчатый полуполосный ресемплер, освободив всю внутреннюю memory.

  **Форма вызова [`msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27154):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_destroy(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-203)

  Источник: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5244) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f3f6f0507cb2d14).

  <a id="reading-method-capi_8f3f6f0507cb2d14"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17139)

  Выполнить многоэтапный ресемплер, M = 2^num_stages LIQUID_RESAMP_INTERP: вход: 1, выход: M LIQUID_RESAMP_DECIM: вход: M, выход: 1

  **Форма вызова [`msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17139):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-327)

  Источник: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5265) · [LMX adapter: audio.lm2:17129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17129) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:17129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17129)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d6659e474892377).

  <a id="reading-method-capi_8d6659e474892377"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27138)

  Получить групповую задержку (количество выходных выборок)

  **Форма вызова [`msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27138):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-293)

  Источник: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5262) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27132) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0070a2ef334e8d9).

  <a id="reading-method-capi_b0070a2ef334e8d9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27182)

  Получить количество этапов полуполосной передискретизации в object

  **Форма вызова [`msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27182):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_num_stages(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-281)

  Источник: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5256) · [LMX adapter: audio.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27176) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27176)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37e25009dfabb742).

  <a id="reading-method-capi_37e25009dfabb742"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27144)

  Получите многоступенчатую частоту полуполосной передискретизации

  **Форма вызова [`msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27144):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_rate(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-275)

  Источник: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5253) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27132) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_61302de29d75c0ec).

  <a id="reading-method-capi_61302de29d75c0ec"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27160)

  Получить type повторной выборки (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Форма вызова [`msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27160):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_type(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5259) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b8a5b4c2183df7e).

  <a id="reading-method-capi_2b8a5b4c2183df7e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27166)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27166):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_print(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-229)

  Источник: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5247) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b88605b65b8ff78).

  <a id="reading-method-capi_4b88605b65b8ff78"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27172)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27172):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_reset(input__q)
  ```

  **Реализация C:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=ru#line-260)

  Источник: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5250) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35bcf0525c0c7227).

  <a id="reading-method-capi_35bcf0525c0c7227"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27193)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27193):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_copy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5311) · [LMX adapter: audio.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27187) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27187)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9acb43e2dad0c17).

  <a id="reading-method-capi_e9acb43e2dad0c17"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8103)

  Создайте многоэтапный произвольный передискретизатор

  **Форма вызова [`msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8103):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_create(input__r input__as)
  ```

  **Реализация C:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5305) · [LMX adapter: audio.lm2:8096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8096) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:8096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df1e391e1dbbd765).

  <a id="reading-method-capi_df1e391e1dbbd765"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27219)

  Уничтожить многоступенчатый произвольный ресемплер

  **Форма вызова [`msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27219):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_destroy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5314) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_500ccf5f3061c64a).

  <a id="reading-method-capi_500ccf5f3061c64a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17160)

  Выполните многоэтапный ресэмплер на одном или нескольких входных сэмплах. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок. В общем, хорошей практикой является выделение как минимум \( \lceil{ 1 + 2 r n_x \rceil} \) выборок в выходном array во избежание переполнения.

  **Форма вызова [`msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17160):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-314)

  Источник: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5336) · [LMX adapter: audio.lm2:17144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17144) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:17144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17144)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb4b4b28c0333f2c).

  <a id="reading-method-capi_eb4b4b28c0333f2c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27203)

  Получить задержку фильтра (выходные образцы)

  **Форма вызова [`msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27203):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-257)

  Источник: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5323) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27197) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27197)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5f230fb32c2cbf).

  <a id="reading-method-capi_4e5f230fb32c2cbf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17173)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17173):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-290)

  Источник: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5329) · [LMX adapter: audio.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17165) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17165)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90fefe9c533b6757).

  <a id="reading-method-capi_90fefe9c533b6757"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27209)

  получить общую частоту дискретизации

  **Форма вызова [`msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27209):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_559d985c101e9381"></a>
  **Пример на LMX · `msresamp_cccf_get_rate`**

  Измерим отклонение результата `msresamp_cccf_get_rate` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\msresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-284)

  Источник: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5326) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27197) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27197)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_559d985c101e9381).

  <a id="reading-method-capi_559d985c101e9381"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27225)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27225):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_print(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-188)

  Источник: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5317) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0738ec3c3cf080c).

  <a id="reading-method-capi_a0738ec3c3cf080c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27231)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27231):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_reset(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-241)

  Источник: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5320) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27213)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d688b4bad8f353d).

  <a id="reading-method-capi_3d688b4bad8f353d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27242)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27242):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_copy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5311) · [LMX adapter: audio.lm2:27236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27236) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27236)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_19c109e3ebc0c2b7).

  <a id="reading-method-capi_19c109e3ebc0c2b7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8114)

  Создайте многоэтапный произвольный передискретизатор

  **Форма вызова [`msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8114):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_create(input__r input__as)
  ```

  **Реализация C:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5305) · [LMX adapter: audio.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8107) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22e86fb5cf970e09).

  <a id="reading-method-capi_22e86fb5cf970e09"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27268)

  Уничтожить многоступенчатый произвольный ресемплер

  **Форма вызова [`msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27268):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_destroy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5314) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e62c70848a5382d).

  <a id="reading-method-capi_2e62c70848a5382d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17194)

  Выполните многоэтапный ресэмплер на одном или нескольких входных сэмплах. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок. В общем, хорошей практикой является выделение как минимум \( \lceil{ 1 + 2 r n_x \rceil} \) выборок в выходном array во избежание переполнения.

  **Форма вызова [`msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17194):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-314)

  Источник: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5336) · [LMX adapter: audio.lm2:17178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17178) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:17178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17178)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3de7b102a89ab3b9).

  <a id="reading-method-capi_3de7b102a89ab3b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27252)

  Получить задержку фильтра (выходные образцы)

  **Форма вызова [`msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27252):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-257)

  Источник: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5323) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27246) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27246)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9df9a8353faea6f).

  <a id="reading-method-capi_d9df9a8353faea6f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17207)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17207):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-290)

  Источник: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5329) · [LMX adapter: audio.lm2:17199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17199) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:17199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dde53d5271d4182e).

  <a id="reading-method-capi_dde53d5271d4182e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27258)

  получить общую частоту дискретизации

  **Форма вызова [`msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27258):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_rate(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-284)

  Источник: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5326) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27246) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27246)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f69fb1111f2430fd).

  <a id="reading-method-capi_f69fb1111f2430fd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27274)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27274):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_print(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-188)

  Источник: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5317) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b16ffc979f9f4d6).

  <a id="reading-method-capi_0b16ffc979f9f4d6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27280)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27280):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_reset(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-241)

  Источник: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5320) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f83cbf38f17fbc69).

  <a id="reading-method-capi_f83cbf38f17fbc69"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27291)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27291):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_copy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-148)

  Источник: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5311) · [LMX adapter: audio.lm2:27285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27285) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27285)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_afd74ccfd4b2b777).

  <a id="reading-method-capi_afd74ccfd4b2b777"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8125)

  Создайте многоэтапный произвольный передискретизатор

  **Форма вызова [`msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8125):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_create(input__r input__as)
  ```

  **Реализация C:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-83)

  Источник: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5305) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8118) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d9cd7d8c5a1a028).

  <a id="reading-method-capi_2d9cd7d8c5a1a028"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27317)

  Уничтожить многоступенчатый произвольный ресемплер

  **Форма вызова [`msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27317):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_destroy(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5314) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1ef4d9d03025b38).

  <a id="reading-method-capi_a1ef4d9d03025b38"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17228)

  Выполните многоэтапный ресэмплер на одном или нескольких входных сэмплах. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок. В общем, хорошей практикой является выделение как минимум \( \lceil{ 1 + 2 r n_x \rceil} \) выборок в выходном array во избежание переполнения.

  **Форма вызова [`msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17228):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-314)

  Источник: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5336) · [LMX adapter: audio.lm2:17212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17212) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:17212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17212)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf651961a6b3c789).

  <a id="reading-method-capi_bf651961a6b3c789"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27301)

  Получить задержку фильтра (выходные образцы)

  **Форма вызова [`msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27301):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-257)

  Источник: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5323) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27295) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a631543fb778bd53).

  <a id="reading-method-capi_a631543fb778bd53"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17241)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17241):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-290)

  Источник: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5329) · [LMX adapter: audio.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17233) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17233)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bdfc9e6c73c140b2).

  <a id="reading-method-capi_bdfc9e6c73c140b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27307)

  получить общую частоту дискретизации

  **Форма вызова [`msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27307):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_rate(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-284)

  Источник: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5326) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27295) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d557417d79764c0).

  <a id="reading-method-capi_3d557417d79764c0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27323)

  Распечатать внутренние данные object msresamp на стандартный вывод

  **Форма вызова [`msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27323):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_print(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-188)

  Источник: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5317) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e936cab6e126db3c).

  <a id="reading-method-capi_e936cab6e126db3c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27329)

  Сбросить внутреннее состояние object msresamp

  **Форма вызова [`msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27329):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_reset(input__q)
  ```

  **Реализация C:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=ru#line-241)

  Источник: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5320) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27311)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b18f80c892a67dd0).

  <a id="reading-method-capi_b18f80c892a67dd0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Координаты и значения `_n` известных точек интерполяции. |
| `_x0` | Координата, в которой вычисляется интерполированное значение. |

- [`audio.dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18515)

  Выполните интерполяцию полиномом Лагранжа на dataset без вычисления коэффициентов в качестве промежуточного шага.

  **Форма вызова [`poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18515):**

  ```lm2
  audio.dsp\liquid_dsp\poly_interp_lagrange(input__x input__y input__n input__x0)
  ```

  <a id="worked-capi_f651f985e9bd97c8"></a>
  **Пример на LMX · `poly_interp_lagrange`**

  Измерим отклонение результата `poly_interp_lagrange` от опорного значения `reference`.

  ```lm2
  double:
      observed := audio.dsp\liquid_dsp\poly_interp_lagrange(_x _y _n _x0)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-83)

  Источник: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8033) · [LMX adapter: audio.lm2:18504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18504) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f651f985e9bd97c8).

  <a id="reading-method-capi_f651f985e9bd97c8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20223)

  Выполните интерполяцию полиномом Лагранжа на dataset без вычисления коэффициентов в качестве промежуточного шага.

  **Форма вызова [`polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20223):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **Реализация C:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-83)

  Источник: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8033) · [LMX adapter: audio.lm2:20212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20212) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20212)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_749736a916f253b9).

  <a id="reading-method-capi_749736a916f253b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20857)

  Выполните интерполяцию полиномом Лагранжа на dataset без вычисления коэффициентов в качестве промежуточного шага.

  **Форма вызова [`polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20857):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **Реализация C:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-83)

  Источник: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8033) · [LMX adapter: audio.lm2:20846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20846) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:20846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a239127074da03ef).

  <a id="reading-method-capi_a239127074da03ef"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19126)

  Выполните интерполяцию полиномом Лагранжа на dataset без вычисления коэффициентов в качестве промежуточного шага.

  **Форма вызова [`polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19126):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **Реализация C:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-83)

  Источник: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8033) · [LMX adapter: audio.lm2:19115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19115) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19115)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6df5f7617dd485e7).

  <a id="reading-method-capi_6df5f7617dd485e7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y` | Децимация читает два отсчёта и записывает один; интерполяция читает один и записывает два. |
| `_m`, `_f0`, `_as` | Полудлина фильтра, нормированная центральная частота и подавление в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22183)

  Выполните ресэмплер как набор фильтров полуполосного анализа на паре последовательных входных выборок во временной области. Прореженные выходные данные эквивалентных фильтров нижних и верхних частот сохраняются в \(y_0\) и \(y_1\) соответственно.

  **Форма вызова [`resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22183):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-294)

  Источник: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4827) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0b83f5578102730).

  <a id="reading-method-capi_f0b83f5578102730"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28613)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28613):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_copy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-159)

  Источник: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4788) · [LMX adapter: audio.lm2:28607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28607) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:28607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28607)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2998741503718b43).

  <a id="reading-method-capi_2998741503718b43"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24467)

  Создайте полуполосный ресэмплер из проектного прототипа.

  **Форма вызова [`resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24467):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_create(input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-55)

  Источник: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4770) · [LMX adapter: audio.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24458) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24458)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8737011b19e37c5).

  <a id="reading-method-capi_b8737011b19e37c5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22191)

  Выполните передискретизатор как полуполосный дециматор на паре последовательных входных выборок во временной области.

  **Форма вызова [`resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22191):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4849) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b462776be3faf857).

  <a id="reading-method-capi_b462776be3faf857"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28623)

  Уничтожить ресэмплер, освободив всю внутренне выделенную memory.

  **Форма вызова [`resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28623):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_destroy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4791) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb22d9b2de63c7ee).

  <a id="reading-method-capi_eb22d9b2de63c7ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28645)

  Получить задержку фильтра передискретизации (полудлина м)

  **Форма вызова [`resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28645):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_get_delay(input__q)
  ```

  <a id="worked-capi_7a81a8da9d7ceec9"></a>
  **Пример на LMX · `resamp2_cccf_get_delay`**

  Сверим ответ `resamp2_cccf_get_delay` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\resamp2_cccf_get_delay(_q)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-224)

  Источник: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4800) · [LMX adapter: audio.lm2:28639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28639) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:28639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28639)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a81a8da9d7ceec9).

  <a id="reading-method-capi_7a81a8da9d7ceec9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22168)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22168):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-238)

  Источник: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4809) · [LMX adapter: audio.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22160) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a2ec737b28a6942).

  <a id="reading-method-capi_5a2ec737b28a6942"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22138)

  Выполните ресэмплер как полуполосный интерполятор на одной входной выборке.

  **Форма вызова [`resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22138):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-375)

  Источник: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4858) · [LMX adapter: audio.lm2:22128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22128) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25bef7d1ae8a2eb5).

  <a id="reading-method-capi_25bef7d1ae8a2eb5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28629)

  вывести внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28629):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_print(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4794) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f55aa41312e01dd).

  <a id="reading-method-capi_1f55aa41312e01dd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22217)

  Воссоздать полуполосный ресэмплер с новыми свойствами.

  **Форма вызова [`resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22217):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_recreate(input__q input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-118)

  Источник: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4778) · [LMX adapter: audio.lm2:22206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22206) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22206)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a63f1719c1b6d7e0).

  <a id="reading-method-capi_a63f1719c1b6d7e0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28635)

  Сбросить внутренний buffer

  **Форма вызова [`resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28635):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_reset(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-214)

  Источник: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4797) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a852942bf6405d41).

  <a id="reading-method-capi_a852942bf6405d41"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22123)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22123):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4803) · [LMX adapter: audio.lm2:22115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22115) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22115)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a131dafaee373ee).

  <a id="reading-method-capi_7a131dafaee373ee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22201)

  Выполните ресэмплер как набор фильтров полуполосного синтеза на паре входных выборок. Входные выборки нижних и верхних частот представлены \(x_0\) и \(x_1\) соответственно. Последовательные выходные выборки во временной области хранятся в \(y_0\) и \(y_1\).

  **Форма вызова [`resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22201):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-321)

  Источник: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4838) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e2edc7452c07c64).

  <a id="reading-method-capi_1e2edc7452c07c64"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22290)

  Выполните ресэмплер как набор фильтров полуполосного анализа на паре последовательных входных выборок во временной области. Прореженные выходные данные эквивалентных фильтров нижних и верхних частот сохраняются в \(y_0\) и \(y_1\) соответственно.

  **Форма вызова [`resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22290):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-294)

  Источник: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4827) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d82c4d1fc3d50886).

  <a id="reading-method-capi_d82c4d1fc3d50886"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28656)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28656):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_copy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-159)

  Источник: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4788) · [LMX adapter: audio.lm2:28650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28650) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:28650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28650)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2acb7d66bab1c5a9).

  <a id="reading-method-capi_2acb7d66bab1c5a9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24480)

  Создайте полуполосный ресэмплер из проектного прототипа.

  **Форма вызова [`resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24480):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_create(input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-55)

  Источник: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4770) · [LMX adapter: audio.lm2:24471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24471) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:24471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24471)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd41345359e8d04a).

  <a id="reading-method-capi_bd41345359e8d04a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22298)

  Выполните передискретизатор как полуполосный дециматор на паре последовательных входных выборок во временной области.

  **Форма вызова [`resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22298):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4849) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9eb7064732106d7).

  <a id="reading-method-capi_d9eb7064732106d7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28666)

  Уничтожить ресэмплер, освободив всю внутренне выделенную memory.

  **Форма вызова [`resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28666):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_destroy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4791) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c115b946f48eb2f7).

  <a id="reading-method-capi_c115b946f48eb2f7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28688)

  Получить задержку фильтра передискретизации (полудлина м)

  **Форма вызова [`resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28688):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_get_delay(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-224)

  Источник: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4800) · [LMX adapter: audio.lm2:28682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28682) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:28682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28682)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b821de392818e1a7).

  <a id="reading-method-capi_b821de392818e1a7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22275)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22275):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-238)

  Источник: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4809) · [LMX adapter: audio.lm2:22267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22267) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a8039be679c461c).

  <a id="reading-method-capi_1a8039be679c461c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22245)

  Выполните ресэмплер как полуполосный интерполятор на одной входной выборке.

  **Форма вызова [`resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22245):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-375)

  Источник: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4858) · [LMX adapter: audio.lm2:22235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22235) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22235)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35697b245136ea04).

  <a id="reading-method-capi_35697b245136ea04"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28672)

  вывести внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28672):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_print(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4794) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d1e5d18f2e8d297).

  <a id="reading-method-capi_8d1e5d18f2e8d297"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22324)

  Воссоздать полуполосный ресэмплер с новыми свойствами.

  **Форма вызова [`resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22324):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_recreate(input__q input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-118)

  Источник: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4778) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22313) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8663b97c338ea14b).

  <a id="reading-method-capi_8663b97c338ea14b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28678)

  Сбросить внутренний buffer

  **Форма вызова [`resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28678):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_reset(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-214)

  Источник: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4797) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e057246e639919f3).

  <a id="reading-method-capi_e057246e639919f3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22230)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22230):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4803) · [LMX adapter: audio.lm2:22222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22222) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0df0ead8004a1ed).

  <a id="reading-method-capi_f0df0ead8004a1ed"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22308)

  Выполните ресэмплер как набор фильтров полуполосного синтеза на паре входных выборок. Входные выборки нижних и верхних частот представлены \(x_0\) и \(x_1\) соответственно. Последовательные выходные выборки во временной области хранятся в \(y_0\) и \(y_1\).

  **Форма вызова [`resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22308):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-321)

  Источник: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4838) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7c41b5e64b0a471a).

  <a id="reading-method-capi_7c41b5e64b0a471a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22397)

  Выполните ресэмплер как набор фильтров полуполосного анализа на паре последовательных входных выборок во временной области. Прореженные выходные данные эквивалентных фильтров нижних и верхних частот сохраняются в \(y_0\) и \(y_1\) соответственно.

  **Форма вызова [`resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22397):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_analyzer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-294)

  Источник: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4827) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4eeef646169da3a5).

  <a id="reading-method-capi_4eeef646169da3a5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28699)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28699):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_copy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-159)

  Источник: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4788) · [LMX adapter: audio.lm2:28693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28693) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:28693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2089434fd5cadb57).

  <a id="reading-method-capi_2089434fd5cadb57"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L24493)

  Создайте полуполосный ресэмплер из проектного прототипа.

  **Форма вызова [`resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L24493):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_create(input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-55)

  Источник: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4770) · [LMX adapter: audio.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24484) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24484)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66459b230b87072e).

  <a id="reading-method-capi_66459b230b87072e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22405)

  Выполните передискретизатор как полуполосный дециматор на паре последовательных входных выборок во временной области.

  **Форма вызова [`resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22405):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-349)

  Источник: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4849) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82d98aff075d4910).

  <a id="reading-method-capi_82d98aff075d4910"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28709)

  Уничтожить ресэмплер, освободив всю внутренне выделенную memory.

  **Форма вызова [`resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28709):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_destroy(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4791) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab6233c324f8816d).

  <a id="reading-method-capi_ab6233c324f8816d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28731)

  Получить задержку фильтра передискретизации (полудлина м)

  **Форма вызова [`resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28731):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-224)

  Источник: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4800) · [LMX adapter: audio.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28725) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_42ed6e4bb798cd6c).

  <a id="reading-method-capi_42ed6e4bb798cd6c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22382)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22382):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-238)

  Источник: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4809) · [LMX adapter: audio.lm2:22374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22374) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22374)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b5506b295954b91f).

  <a id="reading-method-capi_b5506b295954b91f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22352)

  Выполните ресэмплер как полуполосный интерполятор на одной входной выборке.

  **Форма вызова [`resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22352):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-375)

  Источник: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4858) · [LMX adapter: audio.lm2:22342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22342) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22342)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8a8b0c5383a4824).

  <a id="reading-method-capi_f8a8b0c5383a4824"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28715)

  вывести внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28715):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_print(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4794) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a689c3edd5fca994).

  <a id="reading-method-capi_a689c3edd5fca994"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22431)

  Воссоздать полуполосный ресэмплер с новыми свойствами.

  **Форма вызова [`resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22431):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_recreate(input__q input__m input__f0 input__as)
  ```

  **Реализация C:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-118)

  Источник: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4778) · [LMX adapter: audio.lm2:22420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22420) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22420)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8913475d05c59cc).

  <a id="reading-method-capi_f8913475d05c59cc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28721)

  Сбросить внутренний buffer

  **Форма вызова [`resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28721):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_reset(input__q)
  ```

  **Реализация C:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-214)

  Источник: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4797) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0cdb89ebeb8323d9).

  <a id="reading-method-capi_0cdb89ebeb8323d9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22337)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22337):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-230)

  Источник: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4803) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22329) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22329)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a843513ceed63fbd).

  <a id="reading-method-capi_a843513ceed63fbd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22415)

  Выполните ресэмплер как набор фильтров полуполосного синтеза на паре входных выборок. Входные выборки нижних и верхних частот представлены \(x_0\) и \(x_1\) соответственно. Последовательные выходные выборки во временной области хранятся в \(y_0\) и \(y_1\).

  **Форма вызова [`resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22415):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_synthesizer_execute(input__q input__x input__y)
  ```

  **Реализация C:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-321)

  Источник: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4838) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22387)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5185827f50c4ba21).

  <a id="reading-method-capi_5185827f50c4ba21"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-resamp"></a>
### Произвольное отношение частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_rate`, `_gamma` | Отношение выходной частоты к входной; `_gamma` меняет его множителем. |
| `_x`, `_nx`, `_y`, `_ny`, `_num_written` | Один входной отсчёт либо блок из `_nx`; выходной буфер и фактически записанное число. |
| `_num_input` | Число входных отсчётов для предварительного расчёта размера выхода. |
| `_m`, `_npfb`, `_tau`, `_delta` | Полудлина фильтра, число фаз банка, текущее временное смещение `_tau` и его изменение `_delta` в отсчётах. |
| `_fc`, `_as` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22456)

  настроить скорость произвольного ресемплера

  **Форма вызова [`resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22456):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_adjust_rate(input__q input__gamma)
  ```

  **Реализация C:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-221)

  Источник: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5139) · [LMX adapter: audio.lm2:22448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22448) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22448)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c5fc36f63227700).

  <a id="reading-method-capi_4c5fc36f63227700"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22444)

  Отрегулируйте фазу синхронизации передискретизации

  **Форма вызова [`resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22444):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_adjust_timing_phase(input__q input__delta)
  ```

  **Реализация C:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-252)

  Источник: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5151) · [LMX adapter: audio.lm2:22436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22436) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22436)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5976ded1c9291fe2).

  <a id="reading-method-capi_5976ded1c9291fe2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28743)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28743):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_copy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-139)

  Источник: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5103) · [LMX adapter: audio.lm2:28736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28736) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28736)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a88bac2c04b2b17a).

  <a id="reading-method-capi_a88bac2c04b2b17a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14152)

  Создайте произвольный object передискретизации из прототипа фильтра.

  **Форма вызова [`resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14152):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **Реализация C:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-54)

  Источник: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5079) · [LMX adapter: audio.lm2:14139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14139) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:14139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14139)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e0b4d2d8a0788c6).

  <a id="reading-method-capi_1e0b4d2d8a0788c6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8138)

  Создайте произвольный object передискретизации с заданной входной частотой передискретизации и parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 7 (полудлина фильтра), fc = min(0.49,_rate/2) (частота среза фильтра), as = 60 dB ( затухание в полосе задерживания фильтра) и npfb = 64 (количество фильтров в банке).

  **Форма вызова [`resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8138):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_create_default(input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-122)

  Источник: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5091) · [LMX adapter: audio.lm2:8129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8129) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:8129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8129)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9b5cba5a27075ff2).

  <a id="reading-method-capi_9b5cba5a27075ff2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28765)

  Уничтожить произвольный object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28765):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_destroy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-157)

  Источник: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5106) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_009ca1361c7cc9a2).

  <a id="reading-method-capi_009ca1361c7cc9a2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22511)

  Выполните произвольный ресэмплер на одной входной выборке и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации, но не может превышать \( \lceil{ r \rceil} \) выборок.

  **Форма вызова [`resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22511):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_execute(input__q input__x input__y input__num_written)
  ```

  **Реализация C:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5164) · [LMX adapter: audio.lm2:22498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22498) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_582b3b81d0fee0ca).

  <a id="reading-method-capi_582b3b81d0fee0ca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22545)

  Выполните произвольный ресэмплер на блоке входных выборок и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок, но не может превышать \( \lceil{ r n_x \rceil} \) выборок.

  **Форма вызова [`resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22545):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-318)

  Источник: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5177) · [LMX adapter: audio.lm2:22529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22529) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_673bd2eb30a2c598).

  <a id="reading-method-capi_673bd2eb30a2c598"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_delay(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-187)

  Источник: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5115) · [LMX adapter: audio.lm2:28783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28783) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de37b32a1fd8bda6).

  <a id="reading-method-capi_de37b32a1fd8bda6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22558)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22558):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-266)

  Источник: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5157) · [LMX adapter: audio.lm2:22550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22550) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22550)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0b33956dc1e9aff).

  <a id="reading-method-capi_a0b33956dc1e9aff"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28754)

  Получить скорость произвольного ресемплера

  **Форма вызова [`resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28754):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_ae45ddcc29bdf093"></a>
  **Пример на LMX · `resamp_cccf_get_rate`**

  Измерим отклонение результата `resamp_cccf_get_rate` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\resamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-215)

  Источник: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5136) · [LMX adapter: audio.lm2:28747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28747) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae45ddcc29bdf093).

  <a id="reading-method-capi_ae45ddcc29bdf093"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22524)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22524):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5124) · [LMX adapter: audio.lm2:22516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22516) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22516)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d91f8fe106895be7).

  <a id="reading-method-capi_d91f8fe106895be7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28772)

  Распечатать внутренние данные object resamp на стандартный вывод

  **Форма вызова [`resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28772):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_print(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-169)

  Источник: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5109) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3f1f1fe52e1a7f3).

  <a id="reading-method-capi_a3f1f1fe52e1a7f3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28779)

  Сбросить внутренние параметры object повторной настройки

  **Форма вызова [`resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28779):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_reset(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-177)

  Источник: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5112) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_069887abf984c516).

  <a id="reading-method-capi_069887abf984c516"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22468)

  Установить скорость произвольного ресемплера

  **Форма вызова [`resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22468):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-195)

  Источник: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5130) · [LMX adapter: audio.lm2:22460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22460) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c5321d30fef0706).

  <a id="reading-method-capi_4c5321d30fef0706"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22493)

  Установите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22493):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5118) · [LMX adapter: audio.lm2:22485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22485) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22485)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d6381a2b45ac2f5).

  <a id="reading-method-capi_0d6381a2b45ac2f5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22480)

  Установить фазу синхронизации передискретизации

  **Форма вызова [`resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22480):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_timing_phase(input__q input__tau)
  ```

  **Реализация C:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-235)

  Источник: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5145) · [LMX adapter: audio.lm2:22472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22472) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5202) · [LMX adapter: audio.lm2:22472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22472)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_937f67eb7381a399).

  <a id="reading-method-capi_937f67eb7381a399"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22583)

  настроить скорость произвольного ресемплера

  **Форма вызова [`resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22583):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_adjust_rate(input__q input__gamma)
  ```

  **Реализация C:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-221)

  Источник: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5139) · [LMX adapter: audio.lm2:22575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22575) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22575)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10cf3a05a8a29fe9).

  <a id="reading-method-capi_10cf3a05a8a29fe9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22571)

  Отрегулируйте фазу синхронизации передискретизации

  **Форма вызова [`resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22571):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_adjust_timing_phase(input__q input__delta)
  ```

  **Реализация C:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-252)

  Источник: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5151) · [LMX adapter: audio.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22563) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd9aff2d1424a582).

  <a id="reading-method-capi_cd9aff2d1424a582"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28802)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28802):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_copy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-139)

  Источник: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5103) · [LMX adapter: audio.lm2:28795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28795) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28795)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3be3ac248f79a50).

  <a id="reading-method-capi_a3be3ac248f79a50"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14169)

  Создайте произвольный object передискретизации из прототипа фильтра.

  **Форма вызова [`resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14169):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **Реализация C:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-54)

  Источник: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5079) · [LMX adapter: audio.lm2:14156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14156) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:14156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f2f17dc819108ce).

  <a id="reading-method-capi_5f2f17dc819108ce"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8151)

  Создайте произвольный object передискретизации с заданной входной частотой передискретизации и parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 7 (полудлина фильтра), fc = min(0.49,_rate/2) (частота среза фильтра), as = 60 dB ( затухание в полосе задерживания фильтра) и npfb = 64 (количество фильтров в банке).

  **Форма вызова [`resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8151):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_create_default(input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-122)

  Источник: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5091) · [LMX adapter: audio.lm2:8142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8142) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:8142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67480e6a7e73e5e9).

  <a id="reading-method-capi_67480e6a7e73e5e9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28824)

  Уничтожить произвольный object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28824):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_destroy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-157)

  Источник: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5106) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d4d0826147c3597).

  <a id="reading-method-capi_3d4d0826147c3597"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22637)

  Выполните произвольный ресэмплер на одной входной выборке и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации, но не может превышать \( \lceil{ r \rceil} \) выборок.

  **Форма вызова [`resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22637):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_execute(input__q input__x input__y input__num_written)
  ```

  **Реализация C:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5164) · [LMX adapter: audio.lm2:22624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22624) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22624)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0c22abdace9f5a67).

  <a id="reading-method-capi_0c22abdace9f5a67"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22671)

  Выполните произвольный ресэмплер на блоке входных выборок и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок, но не может превышать \( \lceil{ r n_x \rceil} \) выборок.

  **Форма вызова [`resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22671):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-318)

  Источник: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5177) · [LMX adapter: audio.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22655) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22655)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0bb0343e563f0e9e).

  <a id="reading-method-capi_0bb0343e563f0e9e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28849)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28849):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_delay(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-187)

  Источник: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5115) · [LMX adapter: audio.lm2:28842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28842) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6f624ac8bd76dc5).

  <a id="reading-method-capi_c6f624ac8bd76dc5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22684)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22684):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-266)

  Источник: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5157) · [LMX adapter: audio.lm2:22676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22676) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22676)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e404025ac65f63df).

  <a id="reading-method-capi_e404025ac65f63df"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28813)

  Получить скорость произвольного ресемплера

  **Форма вызова [`resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28813):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_rate(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-215)

  Источник: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5136) · [LMX adapter: audio.lm2:28806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28806) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28806)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9273b8216ed0bf85).

  <a id="reading-method-capi_9273b8216ed0bf85"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22650)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22650):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5124) · [LMX adapter: audio.lm2:22642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22642) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_56529b48446f92e8).

  <a id="reading-method-capi_56529b48446f92e8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28831)

  Распечатать внутренние данные object resamp на стандартный вывод

  **Форма вызова [`resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28831):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_print(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-169)

  Источник: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5109) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9be639d15d9aa312).

  <a id="reading-method-capi_9be639d15d9aa312"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28838)

  Сбросить внутренние параметры object повторной настройки

  **Форма вызова [`resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28838):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_reset(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-177)

  Источник: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5112) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e6a33a61b23d8df).

  <a id="reading-method-capi_9e6a33a61b23d8df"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22595)

  Установить скорость произвольного ресемплера

  **Форма вызова [`resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22595):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-195)

  Источник: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5130) · [LMX adapter: audio.lm2:22587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22587) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22587)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fc5793545dbf8719).

  <a id="reading-method-capi_fc5793545dbf8719"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22607)

  Установите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22607):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5118) · [LMX adapter: audio.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22599) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22599)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d84e3a845a89c85).

  <a id="reading-method-capi_6d84e3a845a89c85"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22619)

  Установить фазу синхронизации передискретизации

  **Форма вызова [`resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22619):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_timing_phase(input__q input__tau)
  ```

  **Реализация C:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-235)

  Источник: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5145) · [LMX adapter: audio.lm2:22611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22611) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5197) · [LMX adapter: audio.lm2:22611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7cfe1e2b69f98dc).

  <a id="reading-method-capi_f7cfe1e2b69f98dc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22709)

  настроить скорость произвольного ресемплера

  **Форма вызова [`resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22709):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_adjust_rate(input__q input__gamma)
  ```

  **Реализация C:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-221)

  Источник: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5139) · [LMX adapter: audio.lm2:22701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22701) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d7da12e14e9e22f).

  <a id="reading-method-capi_9d7da12e14e9e22f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22697)

  Отрегулируйте фазу синхронизации передискретизации

  **Форма вызова [`resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22697):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_adjust_timing_phase(input__q input__delta)
  ```

  **Реализация C:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-252)

  Источник: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5151) · [LMX adapter: audio.lm2:22689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22689) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22689)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7175414c678754db).

  <a id="reading-method-capi_7175414c678754db"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28861)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28861):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_copy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-139)

  Источник: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5103) · [LMX adapter: audio.lm2:28854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28854) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28854)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be6a2aed445b72a8).

  <a id="reading-method-capi_be6a2aed445b72a8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14186)

  Создайте произвольный object передискретизации из прототипа фильтра.

  **Форма вызова [`resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14186):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **Реализация C:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-54)

  Источник: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5079) · [LMX adapter: audio.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14173) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20b62bcbd36668ac).

  <a id="reading-method-capi_20b62bcbd36668ac"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8164)

  Создайте произвольный object передискретизации с заданной входной частотой передискретизации и parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 7 (полудлина фильтра), fc = min(0.49,_rate/2) (частота среза фильтра), as = 60 dB ( затухание в полосе задерживания фильтра) и npfb = 64 (количество фильтров в банке).

  **Форма вызова [`resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8164):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_create_default(input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-122)

  Источник: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5091) · [LMX adapter: audio.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8155) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d49a402293178ff7).

  <a id="reading-method-capi_d49a402293178ff7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28883)

  Уничтожить произвольный object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28883):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_destroy(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-157)

  Источник: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5106) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6337e23185cdf1ea).

  <a id="reading-method-capi_6337e23185cdf1ea"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22763)

  Выполните произвольный ресэмплер на одной входной выборке и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации, но не может превышать \( \lceil{ r \rceil} \) выборок.

  **Форма вызова [`resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22763):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_execute(input__q input__x input__y input__num_written)
  ```

  **Реализация C:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-287)

  Источник: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5164) · [LMX adapter: audio.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22750) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3022c6cef289d72).

  <a id="reading-method-capi_f3022c6cef289d72"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22797)

  Выполните произвольный ресэмплер на блоке входных выборок и сохраните полученные выборки в выходном array. Количество выходных выборок зависит от частоты передискретизации и количества входных выборок, но не может превышать \( \lceil{ r n_x \rceil} \) выборок.

  **Форма вызова [`resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22797):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-318)

  Источник: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5177) · [LMX adapter: audio.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22781) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a35bc2f4937db49c).

  <a id="reading-method-capi_a35bc2f4937db49c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28908)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28908):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-187)

  Источник: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5115) · [LMX adapter: audio.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28901) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28901)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa6d63b4c32369a8).

  <a id="reading-method-capi_fa6d63b4c32369a8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22810)

  Получите количество выходных выборок с учетом текущего состояния и размера input buffer.

  **Форма вызова [`resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22810):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **Реализация C:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-266)

  Источник: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5157) · [LMX adapter: audio.lm2:22802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22802) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a0081615ff43819).

  <a id="reading-method-capi_5a0081615ff43819"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28872)

  Получить скорость произвольного ресемплера

  **Форма вызова [`resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28872):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_rate(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-215)

  Источник: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5136) · [LMX adapter: audio.lm2:28865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28865) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28865)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df32dbadb8c99c1f).

  <a id="reading-method-capi_df32dbadb8c99c1f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22776)

  Получите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22776):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5124) · [LMX adapter: audio.lm2:22768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22768) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4078595de5d3916).

  <a id="reading-method-capi_f4078595de5d3916"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28890)

  Распечатать внутренние данные object resamp на стандартный вывод

  **Форма вызова [`resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28890):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_print(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-169)

  Источник: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5109) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57dd1946a51f8d35).

  <a id="reading-method-capi_57dd1946a51f8d35"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28897)

  Сбросить внутренние параметры object повторной настройки

  **Форма вызова [`resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28897):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_reset(input__q)
  ```

  **Реализация C:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-177)

  Источник: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5112) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d57ddb1b95085aa8).

  <a id="reading-method-capi_d57ddb1b95085aa8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22721)

  Установить скорость произвольного ресемплера

  **Форма вызова [`resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22721):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-195)

  Источник: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5130) · [LMX adapter: audio.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22713) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22713)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b4212de6300ac2d).

  <a id="reading-method-capi_4b4212de6300ac2d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22733)

  Установите выходное масштабирование для ресемплера

  **Форма вызова [`resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22733):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_scale(input__q input__scale)
  ```

  Источник: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5118) · [LMX adapter: audio.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22725) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b9cc68419a514f8).

  <a id="reading-method-capi_4b9cc68419a514f8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22745)

  Установить фазу синхронизации передискретизации

  **Форма вызова [`resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22745):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_timing_phase(input__q input__tau)
  ```

  **Реализация C:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=ru#line-235)

  Источник: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5145) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22737) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5192) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c279993f615c7f0c).

  <a id="reading-method-capi_c279993f615c7f0c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-rresamp"></a>
### Рациональное отношение частот

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_interp`, `_decim` | Целые P и Q: частота выхода/входа равна P/Q. |
| `_x`, `_y`, `_n` | `execute` преобразует Q входных отсчётов в P выходных; `execute_block` повторяет это `_n` раз. |
| `_buf` | Для `write` — входной блок размера `get_decim`, после сокращения общих множителей P и Q. |
| `_h`, `_m` | Коэффициенты и полудлина прототипа; при ручных коэффициентах размер равен `2×_interp×_m`. |
| `_bw`, `_as`, `_beta`, `_type` | Нормированная полоса, подавление в dB, roll-off и тип прототипа. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio.dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28920)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28920):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_copy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-190)

  Источник: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4961) · [LMX adapter: audio.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28913) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b0ef4915d4a719b).

  <a id="reading-method-capi_1b0ef4915d4a719b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26364)

  Создайте object передискретизации с рациональной скоростью из внешних коэффициентов, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание, что для сохранения коэффициентов входного фильтра наибольший общий делитель (НОД) не удаляется внутри из interp и decim при вызове этого method.

  **Форма вызова [`rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26364):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create(input__interp input__decim input__m input__h)
  ```

  **Реализация C:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-50)

  Источник: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4894) · [LMX adapter: audio.lm2:26352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26352) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:26352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26352)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99db3d72da60c3f6).

  <a id="reading-method-capi_99db3d72da60c3f6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30624)

  Создайте рациональный object повторной выборки с заданной частотой повторной выборки, равной точно interp/decim, с parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 12 (полудлина фильтра), bw = 0.5 (полоса пропускания фильтра) и as = 60 dB ( затухание в полосе задерживания фильтра).

  **Форма вызова [`rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30624):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_default(input__interp input__decim)
  ```

  **Реализация C:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-177)

  Источник: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4947) · [LMX adapter: audio.lm2:30614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30614) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:30614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30614)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3ba1caee7659e07).

  <a id="reading-method-capi_f3ba1caee7659e07"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26266)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim.

  **Форма вызова [`rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26266):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости. ресэмплер настроен как интерполятор, рекомендуется значение 0.5 (критическая фильтрация) или меньше. Когда ресэмплер настроен как дециматор, критическая полоса пропускания равна 0.5*_interp/_decim. Если _bw < 0, object будет использовать соответствующую критическую полосу пропускания (интерполяцию или прореживание), 0 < _bw <= 0.5.

  </details>

  **Реализация C:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-86)

  Источник: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4908) · [LMX adapter: audio.lm2:26253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26253) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:26253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26253)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa325486585037f6).

  <a id="reading-method-capi_fa325486585037f6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16138)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости.

  **Форма вызова [`rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16138):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **Реализация C:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4931) · [LMX adapter: audio.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16124) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16124)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90b4a7599fe071bf).

  <a id="reading-method-capi_90b4a7599fe071bf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28942)

  Уничтожить object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28942):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_destroy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4964) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49d501fe74413008).

  <a id="reading-method-capi_49d501fe74413008"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22866)

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  **Форма вызова [`rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22866):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  Это ожидание сохраняется. Таким образом, если object создается со скоростью интерполяции \(P=80\) и скоростью прореживания \(Q=72\), object внутренне установит \(P=10\) и \(Q=9\) (с g.c.d 8); однако при вызове "execute" ресэмплер по-прежнему будет ожидать input buffer 72 и output buffer 80.

  </details>

  **Реализация C:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-307)

  Источник: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5019) · [LMX adapter: audio.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22854) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22854)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2dcd80890ea562b).

  <a id="reading-method-capi_b2dcd80890ea562b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22883)

  Выполнить на блоке образцов

  **Форма вызова [`rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22883):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-329)

  Источник: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5041) · [LMX adapter: audio.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22871) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22871)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8a537a3bed55453).

  <a id="reading-method-capi_d8a537a3bed55453"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L28967)

  Получите исходный коэффициент интерполяции при создании object, прежде чем удалять наибольший общий делитель.

  **Форма вызова [`rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L28967):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_P(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-268)

  Источник: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4988) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5df59ead0d9acdd).

  <a id="reading-method-capi_e5df59ead0d9acdd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L28974)

  Получите исходный коэффициент децимации \(Q\), когда object был создан до удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L28974):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_Q(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-280)

  Источник: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4996) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8553f2a50de95ae).

  <a id="reading-method-capi_d8553f2a50de95ae"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L28982)

  Получите длину блока (например, наибольший общий делитель) между исходными значениями скорости интерполяции \(P\) и скорости прореживания \(Q\).

  **Форма вызова [`rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L28982):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_block_len(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-256)

  Источник: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5004) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_424dcf73dadb035d).

  <a id="reading-method-capi_424dcf73dadb035d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L28989)

  Получите внутренний коэффициент децимации передискретизатора \(Q\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L28989):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_decim(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-286)

  Источник: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5000) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3dc45252da98728f).

  <a id="reading-method-capi_3dc45252da98728f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28996)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28996):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_delay(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4985) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2fd5b344ef20bd08).

  <a id="reading-method-capi_2fd5b344ef20bd08"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29003)

  Получите внутренний коэффициент интерполяции передискретизатора \(P\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29003):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_interp(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-274)

  Источник: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4992) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03871d04a9be81ed).

  <a id="reading-method-capi_03871d04a9be81ed"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28931)

  Получить скорость повторной выборки, \(r = P/Q\) = interp/decim

  **Форма вызова [`rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28931):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_e444deeb6fa5f4a7"></a>
  **Пример на LMX · `rresamp_cccf_get_rate`**

  Измерим отклонение результата `rresamp_cccf_get_rate` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\rresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-262)

  Источник: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5008) · [LMX adapter: audio.lm2:28924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28924) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e444deeb6fa5f4a7).

  <a id="reading-method-capi_e444deeb6fa5f4a7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22849)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22849):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-243)

  Источник: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4979) · [LMX adapter: audio.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22841) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f95f210b79c8ead).

  <a id="reading-method-capi_4f95f210b79c8ead"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28949)

  Распечатать внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28949):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_print(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-217)

  Источник: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4967) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5bd053029834794).

  <a id="reading-method-capi_c5bd053029834794"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28956)

  Сбросить внутренние параметры object ресемплера

  **Форма вызова [`rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28956):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_reset(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-225)

  Источник: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4970) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28935)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6daac952aa266035).

  <a id="reading-method-capi_6daac952aa266035"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22823)

  Установить выходное масштабирование для фильтра, по умолчанию: \( 2 w \sqrt{P/Q} \)

  **Форма вызова [`rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22823):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4973) · [LMX adapter: audio.lm2:22815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22815) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:22815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22815)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16cbfa80912b7b95).

  <a id="reading-method-capi_16cbfa80912b7b95"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L22837)

  Запишите входные выборки \(Q\) (после удаления наибольшего общего делителя) в buffer, но не вычисляйте выходные данные. Это эффективно обновляет внутреннее состояние ресэмплера.

  **Форма вызова [`rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L22837):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_write(input__q input__buf)
  ```

  **Реализация C:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-296)

  Источник: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5011) · [LMX adapter: audio.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22828) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5061) · [LMX adapter: audio.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22828)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f30ee2583c99193).

  <a id="reading-method-capi_6f30ee2583c99193"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29015)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29015):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_copy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-190)

  Источник: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4961) · [LMX adapter: audio.lm2:29008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29008) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29008)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cd8520efdec585e).

  <a id="reading-method-capi_2cd8520efdec585e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26331)

  Создайте object передискретизации с рациональной скоростью из внешних коэффициентов, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание, что для сохранения коэффициентов входного фильтра наибольший общий делитель (НОД) не удаляется внутри из interp и decim при вызове этого method.

  **Форма вызова [`rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26331):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create(input__interp input__decim input__m input__h)
  ```

  **Реализация C:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-50)

  Источник: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4894) · [LMX adapter: audio.lm2:26319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26319) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:26319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b40abe2fb118dc3).

  <a id="reading-method-capi_2b40abe2fb118dc3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30638)

  Создайте рациональный object повторной выборки с заданной частотой повторной выборки, равной точно interp/decim, с parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 12 (полудлина фильтра), bw = 0.5 (полоса пропускания фильтра) и as = 60 dB ( затухание в полосе задерживания фильтра).

  **Форма вызова [`rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30638):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_default(input__interp input__decim)
  ```

  **Реализация C:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-177)

  Источник: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4947) · [LMX adapter: audio.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30628) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30628)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ddfa74e1248befc).

  <a id="reading-method-capi_1ddfa74e1248befc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26283)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim.

  **Форма вызова [`rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26283):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости. ресэмплер настроен как интерполятор, рекомендуется значение 0.5 (критическая фильтрация) или меньше. Когда ресэмплер настроен как дециматор, критическая полоса пропускания равна 0.5*_interp/_decim. Если _bw < 0, object будет использовать соответствующую критическую полосу пропускания (интерполяцию или прореживание), 0 < _bw <= 0.5.

  </details>

  **Реализация C:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-86)

  Источник: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4908) · [LMX adapter: audio.lm2:26270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26270) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:26270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2844b6f54dab6965).

  <a id="reading-method-capi_2844b6f54dab6965"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16156)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости.

  **Форма вызова [`rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16156):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **Реализация C:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4931) · [LMX adapter: audio.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16142) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5631912ddda7f604).

  <a id="reading-method-capi_5631912ddda7f604"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29037)

  Уничтожить object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29037):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_destroy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4964) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45e784357f67f5ae).

  <a id="reading-method-capi_45e784357f67f5ae"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22940)

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  **Форма вызова [`rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22940):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  Это ожидание сохраняется. Таким образом, если object создается со скоростью интерполяции \(P=80\) и скоростью прореживания \(Q=72\), object внутренне установит \(P=10\) и \(Q=9\) (с g.c.d 8); однако при вызове "execute" ресэмплер по-прежнему будет ожидать input buffer 72 и output buffer 80.

  </details>

  **Реализация C:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-307)

  Источник: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5019) · [LMX adapter: audio.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22928) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22928)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec2662f8f121addc).

  <a id="reading-method-capi_ec2662f8f121addc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22957)

  Выполнить на блоке образцов

  **Форма вызова [`rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22957):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-329)

  Источник: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5041) · [LMX adapter: audio.lm2:22945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22945) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:22945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22945)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b49dca1afcefb3fd).

  <a id="reading-method-capi_b49dca1afcefb3fd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29062)

  Получите исходный коэффициент интерполяции при создании object, прежде чем удалять наибольший общий делитель.

  **Форма вызова [`rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29062):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_P(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-268)

  Источник: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4988) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c7d48f559558089).

  <a id="reading-method-capi_9c7d48f559558089"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29069)

  Получите исходный коэффициент децимации \(Q\), когда object был создан до удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29069):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_Q(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-280)

  Источник: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4996) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a3d051f08f9dfa3).

  <a id="reading-method-capi_1a3d051f08f9dfa3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29077)

  Получите длину блока (например, наибольший общий делитель) между исходными значениями скорости интерполяции \(P\) и скорости прореживания \(Q\).

  **Форма вызова [`rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29077):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_block_len(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-256)

  Источник: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5004) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ba3eee49c07751d).

  <a id="reading-method-capi_0ba3eee49c07751d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29084)

  Получите внутренний коэффициент децимации передискретизатора \(Q\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29084):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_decim(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-286)

  Источник: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5000) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8b860460062a3c5).

  <a id="reading-method-capi_c8b860460062a3c5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29091)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29091):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_delay(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4985) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fbdd41ab50e2ee6e).

  <a id="reading-method-capi_fbdd41ab50e2ee6e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29098)

  Получите внутренний коэффициент интерполяции передискретизатора \(P\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29098):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_interp(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-274)

  Источник: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4992) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1558c41981983e9).

  <a id="reading-method-capi_b1558c41981983e9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29026)

  Получить скорость повторной выборки, \(r = P/Q\) = interp/decim

  **Форма вызова [`rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29026):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_rate(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-262)

  Источник: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5008) · [LMX adapter: audio.lm2:29019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29019) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29019)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2718894cb2e7d58e).

  <a id="reading-method-capi_2718894cb2e7d58e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22909)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22909):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-243)

  Источник: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4979) · [LMX adapter: audio.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22901) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22901)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_42495804164d3e5c).

  <a id="reading-method-capi_42495804164d3e5c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29044)

  Распечатать внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29044):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_print(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-217)

  Источник: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4967) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6114fe9a65f4c3d0).

  <a id="reading-method-capi_6114fe9a65f4c3d0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29051)

  Сбросить внутренние параметры object ресемплера

  **Форма вызова [`rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29051):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_reset(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-225)

  Источник: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4970) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4db84657fc13b6b).

  <a id="reading-method-capi_b4db84657fc13b6b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22896)

  Установить выходное масштабирование для фильтра, по умолчанию: \( 2 w \sqrt{P/Q} \)

  **Форма вызова [`rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22896):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4973) · [LMX adapter: audio.lm2:22888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22888) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:22888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22888)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_15b8a0bdc6287d9a).

  <a id="reading-method-capi_15b8a0bdc6287d9a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L22923)

  Запишите входные выборки \(Q\) (после удаления наибольшего общего делителя) в buffer, но не вычисляйте выходные данные. Это эффективно обновляет внутреннее состояние ресэмплера.

  **Форма вызова [`rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L22923):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_write(input__q input__buf)
  ```

  **Реализация C:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-296)

  Источник: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5011) · [LMX adapter: audio.lm2:22914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22914) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5056) · [LMX adapter: audio.lm2:22914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22914)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fbee1878a83cc17c).

  <a id="reading-method-capi_fbee1878a83cc17c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29110)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29110):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_copy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-190)

  Источник: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4961) · [LMX adapter: audio.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29103) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29103)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d444744228ba1b9).

  <a id="reading-method-capi_9d444744228ba1b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26347)

  Создайте object передискретизации с рациональной скоростью из внешних коэффициентов, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание, что для сохранения коэффициентов входного фильтра наибольший общий делитель (НОД) не удаляется внутри из interp и decim при вызове этого method.

  **Форма вызова [`rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26347):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create(input__interp input__decim input__m input__h)
  ```

  **Реализация C:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-50)

  Источник: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4894) · [LMX adapter: audio.lm2:26335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26335) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:26335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75ff3a875062fbad).

  <a id="reading-method-capi_75ff3a875062fbad"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30652)

  Создайте рациональный object повторной выборки с заданной частотой повторной выборки, равной точно interp/decim, с parameter по умолчанию. Это упрощенный method, обеспечивающий базовый ресэмплер базовым набором parameter, позволяющий абстрагироваться от некоторых сложностей, связанных с разработкой банка фильтров. parameter по умолчанию: m = 12 (полудлина фильтра), bw = 0.5 (полоса пропускания фильтра) и as = 60 dB ( затухание в полосе задерживания фильтра).

  **Форма вызова [`rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30652):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_default(input__interp input__decim)
  ```

  **Реализация C:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-177)

  Источник: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4947) · [LMX adapter: audio.lm2:30642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30642) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:30642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30642)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_401e1e0a21367f33).

  <a id="reading-method-capi_401e1e0a21367f33"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26300)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim.

  **Форма вызова [`rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26300):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости. ресэмплер настроен как интерполятор, рекомендуется значение 0.5 (критическая фильтрация) или меньше. Когда ресэмплер настроен как дециматор, критическая полоса пропускания равна 0.5*_interp/_decim. Если _bw < 0, object будет использовать соответствующую критическую полосу пропускания (интерполяцию или прореживание), 0 < _bw <= 0.5.

  </details>

  **Реализация C:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-86)

  Источник: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4908) · [LMX adapter: audio.lm2:26287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26287) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:26287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26287)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79b6647595da3117).

  <a id="reading-method-capi_79b6647595da3117"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16174)

  Создайте object повторной выборки с рациональной скоростью из прототипа фильтра, чтобы выполнить повторную выборку с точной скоростью \(P/Q\) = interp/decim. Обратите внимание: поскольку коэффициенты фильтра здесь вычисляются внутри, наибольший общий делитель (НОД) из _interp и _decim удаляется внутри для повышения скорости.

  **Форма вызова [`rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16174):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **Реализация C:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4931) · [LMX adapter: audio.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16160) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dbb04469f8536402).

  <a id="reading-method-capi_dbb04469f8536402"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29132)

  Уничтожить object ресэмплера, освободив всю внутреннюю memory.

  **Форма вызова [`rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29132):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_destroy(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-206)

  Источник: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4964) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a49cea896d8bcbe2).

  <a id="reading-method-capi_a49cea896d8bcbe2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23013)

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  **Форма вызова [`rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23013):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните передискретизацию с рациональной скоростью на блоке входных выборок и сохраните полученные выборки в выходном array. Обратите внимание, что размер входного и output buffer соответствует значениям скоростей интерполяции и прореживания (\(P\) и \(Q\) соответственно), переданных при создании object, даже если они имеют общий делитель. Внутри рациональный ресэмплер уменьшает \(P\) и \(Q\) на их наибольший общий знаменатель, чтобы сократить обработку; однако иногда удобно создать object на основе ожидаемых размеров выходного/входного блока.

  Это ожидание сохраняется. Таким образом, если object создается со скоростью интерполяции \(P=80\) и скоростью прореживания \(Q=72\), object внутренне установит \(P=10\) и \(Q=9\) (с g.c.d 8); однако при вызове "execute" ресэмплер по-прежнему будет ожидать input buffer 72 и output buffer 80.

  </details>

  **Реализация C:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-307)

  Источник: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5019) · [LMX adapter: audio.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23001) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a02e06ef19e1e40c).

  <a id="reading-method-capi_a02e06ef19e1e40c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L23030)

  Выполнить на блоке образцов

  **Форма вызова [`rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L23030):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-329)

  Источник: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5041) · [LMX adapter: audio.lm2:23018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23018) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:23018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23018)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edc61766b50f3425).

  <a id="reading-method-capi_edc61766b50f3425"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29157)

  Получите исходный коэффициент интерполяции при создании object, прежде чем удалять наибольший общий делитель.

  **Форма вызова [`rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29157):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_P(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-268)

  Источник: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4988) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11edf9e53330ec5b).

  <a id="reading-method-capi_11edf9e53330ec5b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29164)

  Получите исходный коэффициент децимации \(Q\), когда object был создан до удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29164):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_Q(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-280)

  Источник: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4996) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20131e3c7c5d886e).

  <a id="reading-method-capi_20131e3c7c5d886e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29172)

  Получите длину блока (например, наибольший общий делитель) между исходными значениями скорости интерполяции \(P\) и скорости прореживания \(Q\).

  **Форма вызова [`rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29172):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_block_len(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-256)

  Источник: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5004) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_548979685d7e0b97).

  <a id="reading-method-capi_548979685d7e0b97"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29179)

  Получите внутренний коэффициент децимации передискретизатора \(Q\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29179):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_decim(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-286)

  Источник: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5000) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b824d4fea8696001).

  <a id="reading-method-capi_b824d4fea8696001"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29186)

  Получить задержку передискретизации (полудлина фильтра \(m\))

  **Форма вызова [`rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29186):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4985) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f607334ffabee4fb).

  <a id="reading-method-capi_f607334ffabee4fb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29193)

  Получите внутренний коэффициент интерполяции передискретизатора \(P\) после удаления наибольшего общего делителя.

  **Форма вызова [`rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29193):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_interp(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-274)

  Источник: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4992) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8c69fb469849d50).

  <a id="reading-method-capi_b8c69fb469849d50"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29121)

  Получить скорость повторной выборки, \(r = P/Q\) = interp/decim

  **Форма вызова [`rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29121):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_rate(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-262)

  Источник: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5008) · [LMX adapter: audio.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29114) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29114)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e27a3d8baed6580).

  <a id="reading-method-capi_4e27a3d8baed6580"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22996)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22996):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-243)

  Источник: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4979) · [LMX adapter: audio.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22988) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22988)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a8348fd4285e178).

  <a id="reading-method-capi_6a8348fd4285e178"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29139)

  Распечатать внутренние данные object передискретизации на стандартный вывод

  **Форма вызова [`rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29139):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_print(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-217)

  Источник: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4967) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3759a0c677a84b01).

  <a id="reading-method-capi_3759a0c677a84b01"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29146)

  Сбросить внутренние параметры object ресемплера

  **Форма вызова [`rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29146):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_reset(input__q)
  ```

  **Реализация C:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-225)

  Источник: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4970) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29125)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98a01bd46cb04fab).

  <a id="reading-method-capi_98a01bd46cb04fab"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22970)

  Установить выходное масштабирование для фильтра, по умолчанию: \( 2 w \sqrt{P/Q} \)

  **Форма вызова [`rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22970):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-234)

  Источник: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4973) · [LMX adapter: audio.lm2:22962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22962) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:22962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22962)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe2111aa7f9566d8).

  <a id="reading-method-capi_fe2111aa7f9566d8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L22984)

  Запишите входные выборки \(Q\) (после удаления наибольшего общего делителя) в buffer, но не вычисляйте выходные данные. Это эффективно обновляет внутреннее состояние ресэмплера.

  **Форма вызова [`rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L22984):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_write(input__q input__buf)
  ```

  **Реализация C:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=ru#line-296)

  Источник: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5011) · [LMX adapter: audio.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22975) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5051) · [LMX adapter: audio.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_862bfba08ea95a0c).

  <a id="reading-method-capi_862bfba08ea95a0c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
