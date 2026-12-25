# Фильтры — 2

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

IIR-фильтр использует обратную связь и сохраняет внутреннее состояние. Варианты SOS представляют его каскадом секций второго порядка; фильтры порядковых статистик выбирают результат из окна отсчётов. Подготовьте объект один раз для последовательной обработки потока.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-filters"></a>
## Фильтры

Проектирование фильтров и обработка последовательностей отсчётов.


<a id="family-dsp-iirdecim"></a>
### Децимация с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один выходной отсчёт требует M входных. В `execute_block` `_n` — число выходных: вход `_n×M`, выход `_n`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio.dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8997)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8997):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_copy(input__q)
  ```

  <a id="worked-capi_f951827394502537"></a>
  **Пример на LMX · `iirdecim_cccf_copy`**

  Соберём входные данные для `iirdecim_cccf_copy` в одном описании метода.

  ```lm2
  ReadIirdecimCccfCopy:
      _q :audio.dsp\liquid_dsp\iirdecim_cccf
      return: audio.dsp\liquid_dsp\iirdecim_cccf
      run:
          return: audio.dsp\liquid_dsp\iirdecim_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `iirdecim_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-113)

  Источник: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4704) · [LMX adapter: audio.lm2:8991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8991) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:8991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8991)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f951827394502537).

  <a id="reading-method-capi_f951827394502537"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25508)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25508):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-47)

  Источник: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4657) · [LMX adapter: audio.lm2:25491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25491) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:25491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25491)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d0772737af82254).

  <a id="reading-method-capi_0d0772737af82254"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30363)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30363):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-71)

  Источник: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4677) · [LMX adapter: audio.lm2:30356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30356) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:30356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30356)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec41918f1e88f498).

  <a id="reading-method-capi_ec41918f1e88f498"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24928)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24928):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-87)

  Источник: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4683) · [LMX adapter: audio.lm2:24909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24909) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:24909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24909)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ead4581a7806ead8).

  <a id="reading-method-capi_ead4581a7806ead8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9007)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9007):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_destroy(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-129)

  Источник: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4707) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_184e465fd2afb17e).

  <a id="reading-method-capi_184e465fd2afb17e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14839)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14839):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4716) · [LMX adapter: audio.lm2:14830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14830) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:14830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14830)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b8b1a51f239353).

  <a id="reading-method-capi_f4b8b1a51f239353"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14856)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14856):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-176)

  Источник: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4724) · [LMX adapter: audio.lm2:14844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14844) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:14844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14844)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50a3c8ab8e5e21d3).

  <a id="reading-method-capi_50a3c8ab8e5e21d3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14825)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14825):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-192)

  Источник: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4734) · [LMX adapter: audio.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14817) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75589827200d679b).

  <a id="reading-method-capi_75589827200d679b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9013)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9013):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_print(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-137)

  Источник: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4710) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35416d1127c0cc83).

  <a id="reading-method-capi_35416d1127c0cc83"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9019)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9019):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_reset(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-144)

  Источник: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4713) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99141d900c87ef16).

  <a id="reading-method-capi_99141d900c87ef16"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9030)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9030):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_copy(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-113)

  Источник: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4704) · [LMX adapter: audio.lm2:9024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9024) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:9024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aec6f13b9db4b728).

  <a id="reading-method-capi_aec6f13b9db4b728"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25258)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25258):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-47)

  Источник: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4657) · [LMX adapter: audio.lm2:25241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25241) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:25241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94d93cf139439260).

  <a id="reading-method-capi_94d93cf139439260"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30374)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30374):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-71)

  Источник: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4677) · [LMX adapter: audio.lm2:30367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30367) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:30367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2301fa36b7b77765).

  <a id="reading-method-capi_2301fa36b7b77765"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24951)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24951):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-87)

  Источник: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4683) · [LMX adapter: audio.lm2:24932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24932) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:24932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0c9fcfc89d8415d).

  <a id="reading-method-capi_f0c9fcfc89d8415d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9040)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9040):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_destroy(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-129)

  Источник: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4707) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dd7368f7fbcf799).

  <a id="reading-method-capi_2dd7368f7fbcf799"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14883)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14883):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4716) · [LMX adapter: audio.lm2:14874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14874) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:14874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14874)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2da1f1a086111c60).

  <a id="reading-method-capi_2da1f1a086111c60"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14900)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14900):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-176)

  Источник: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4724) · [LMX adapter: audio.lm2:14888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14888) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:14888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14888)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d5dc8833e3c50c3).

  <a id="reading-method-capi_8d5dc8833e3c50c3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14869)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14869):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-192)

  Источник: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4734) · [LMX adapter: audio.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14861) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14861)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4cb0d2ae4522a265).

  <a id="reading-method-capi_4cb0d2ae4522a265"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9046)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9046):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_print(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-137)

  Источник: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4710) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6730cd7820fc7297).

  <a id="reading-method-capi_6730cd7820fc7297"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9052)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9052):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_reset(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-144)

  Источник: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4713) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_491ff575ab335059).

  <a id="reading-method-capi_491ff575ab335059"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9063)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9063):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_copy(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-113)

  Источник: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4704) · [LMX adapter: audio.lm2:9057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9057) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:9057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9057)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65c0b428e5056b2e).

  <a id="reading-method-capi_65c0b428e5056b2e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25279)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25279):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-47)

  Источник: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4657) · [LMX adapter: audio.lm2:25262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25262) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:25262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a1032aae981347).

  <a id="reading-method-capi_39a1032aae981347"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30385)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30385):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-71)

  Источник: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4677) · [LMX adapter: audio.lm2:30378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30378) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:30378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30378)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d384a5881b24bd97).

  <a id="reading-method-capi_d384a5881b24bd97"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24974)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24974):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-87)

  Источник: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4683) · [LMX adapter: audio.lm2:24955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24955) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:24955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4b9e6947a2ca7f4).

  <a id="reading-method-capi_a4b9e6947a2ca7f4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9073)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9073):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_destroy(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-129)

  Источник: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4707) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6ec964eb0fe8c82).

  <a id="reading-method-capi_a6ec964eb0fe8c82"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14927)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14927):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4716) · [LMX adapter: audio.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14918) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14918)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1aaced5cf8586ce).

  <a id="reading-method-capi_c1aaced5cf8586ce"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14944)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14944):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-176)

  Источник: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4724) · [LMX adapter: audio.lm2:14932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14932) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:14932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14932)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9385b807a84d862c).

  <a id="reading-method-capi_9385b807a84d862c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14913)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14913):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-192)

  Источник: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4734) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14905) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14905)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92e04c2b85da27f9).

  <a id="reading-method-capi_92e04c2b85da27f9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9079)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9079):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_print(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-137)

  Источник: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4710) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b13eb93c5a3ce2ef).

  <a id="reading-method-capi_b13eb93c5a3ce2ef"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9085)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9085):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_reset(input__q)
  ```

  **Реализация C:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=ru#line-144)

  Источник: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4713) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad6553d58e3b6ec1).

  <a id="reading-method-capi_ad6553d58e3b6ec1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Коэффициенты импульсного фильтра; `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt` — дробное смещение. |
| `_b`, `_a`, `_n` | Коэффициенты числителя/знаменателя и порядок фильтра. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Цифровые нули, полюса и усиление до/после преобразования прототипа. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_w`, `_zeta`, `_K` | Частота, коэффициент демпфирования и усиление при проектировании контура PLL. |

- [`audio.dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L20830)

  преобразовать дискретную форму z/p/k в секции второго порядка, где r = _n%2, L = (_n-r)/2

  **Форма вызова [`iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L20830):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk2sosf(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **Реализация C:** [iirdes.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-415)

  Источник: [liquid.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3122) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20816) · [liquid.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3130) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c91a32cf67c3a4ba).

  <a id="reading-method-capi_c91a32cf67c3a4ba"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L20841)

  преобразовать дискретную форму z/p/k в передаточную function

  **Форма вызова [`iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L20841):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk2tff(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **Реализация C:** [iirdes.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-376)

  Источник: [liquid.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3108) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20816) · [liquid.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3115) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e19cdb17c0ca886).

  <a id="reading-method-capi_6e19cdb17c0ca886"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L20811)

  цифровой z/p/k от низкочастотного до полосового

  **Форма вызова [`iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L20811):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk_lp2bp(input__zd input__pd input__n input__f0 input__zdt input__pdt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  цифровое преобразование нижних частот в полосовой z/p/k

  </details>

  **Реализация C:** [iirdes.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-546)

  Источник: [iirdes.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-539) · [liquid.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3094) · [LMX adapter: audio.lm2:20797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ec41cdfc1ae417d).

  <a id="reading-method-capi_9ec41cdfc1ae417d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L20874)

  цифровой z/p/k от нижних частот до верхних частот

  **Форма вызова [`iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L20874):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk_lp2hp(input__zd input__pd input__n input__zdt input__pdt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  цифровое преобразование нижних частот в высокие частоты z/p/k

  </details>

  **Реализация C:** [iirdes.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-524)

  Источник: [iirdes.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-518) · [liquid.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3082) · [LMX adapter: audio.lm2:20862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0507fc001c40d8b).

  <a id="reading-method-capi_e0507fc001c40d8b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L16397)

  вычислить коэффициент предварительной деформации частоты

  **Форма вызова [`iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L16397):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_freqprewarp(input__btype input__fc input__f0)
  ```

  <a id="worked-capi_8ebe600ae186a43e"></a>
  **Пример на LMX · `iirdes_freqprewarp`**

  Измерим отклонение результата `iirdes_freqprewarp` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\iirdes_freqprewarp(_btype _fc _f0)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  новый дизайн IIR

  Вычислите коэффициент предварительной деформации частоты.  См. [Константинид:1967]

  </details>

  **Реализация C:** [iirdes.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-191)

  Источник: [iirdes.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-183) · [liquid.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3030) · [LMX adapter: audio.lm2:16388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16388)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ebe600ae186a43e).

  <a id="reading-method-capi_8ebe600ae186a43e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L19084)

  проверяет стабильность IIR-фильтра

  **Форма вызова [`iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L19084):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_isstable(input__b input__a input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проверяет стабильность IIR-фильтра

  </details>

  **Реализация C:** [iirdes.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-769)

  Источник: [iirdes.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-765) · [liquid.h:3171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3171) · [LMX adapter: audio.lm2:19075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19075)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bff475880c477dad).

  <a id="reading-method-capi_bff475880c477dad"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L14042)

  расчет фильтра 2-го порядка IIR (активный PI) 1 + t2 * s F(s) = ------------ t1 * s

  **Форма вызова [`iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L14042):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_pll_active_PI(input__w input__zeta input__K input__b input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  расчет фильтра 2-го порядка IIR (активный PI)
  1 + t2 * s F(s) = ------------ t1 * s

  </details>

  **Реализация C:** [iirdes.pll.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=ru#line-87)

  Источник: [iirdes.pll.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=ru#line-77) · [liquid.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3155) · [LMX adapter: audio.lm2:14032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14032)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aaa7fd3b0520dc24).

  <a id="reading-method-capi_aaa7fd3b0520dc24"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L14052)

  дополнительные шаблоны дизайна фильтров IIR

  **Форма вызова [`iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L14052):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_pll_active_lag(input__w input__zeta input__K input__b input__a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  расчет фильтра 2-го порядка IIR (активная задержка) 1 + t2 * s F(s) = ------------ 1 + t1 * s

  конструкция фильтра 2-го порядка IIR (активная задержка) 1 + t2 * s F(s) = ------------ 1 + t1 * s

  </details>

  **Реализация C:** [iirdes.pll.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=ru#line-46)

  Источник: [iirdes.pll.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=ru#line-36) · [liquid.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3137) · [LMX adapter: audio.lm2:14032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14032)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ba1079866259537c).

  <a id="reading-method-capi_ba1079866259537c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25878)

  Проектный (приблизительный) фильтр Найквиста-Кайзера

  **Форма вызова [`liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25878):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_arkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте сдвинутый по частоте корневой фильтр Найквиста на основе sinc с использованием окна Кайзера для rho.

  </details>

  **Реализация C:** [rkaiser.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=ru#line-76)

  Источник: [rkaiser.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=ru#line-68) · [liquid.h:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2836) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0015becbddabcf01).

  <a id="reading-method-capi_0015becbddabcf01"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L24621)

  Конструкция доплеровского фильтра FIR

  **Форма вызова [`liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L24621):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_doppler(input__n input__fd input__K input__theta input__h)
  ```

  **Реализация C:** [firdes.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-460)

  Источник: [firdes.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-454) · [liquid.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2805) · [LMX adapter: audio.lm2:24609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24609)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_430fd4734ea9b9a7).

  <a id="reading-method-capi_430fd4734ea9b9a7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L25888)

  Спроектируйте перевернутые дуговые гиперболические секущие фильтры Найквиста/корня Найквиста

  **Форма вызова [`liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L25888):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_farcsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проектирование фаршех-фильтра Найквиста

  </details>

  **Реализация C:** [fnyquist.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-260)

  Источник: [fnyquist.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-254) · [liquid.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2854) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb80220de0b7c500).

  <a id="reading-method-capi_bb80220de0b7c500"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L25898)

  Спроектируйте перевернутые экспоненциальные фильтры Найквиста/корневого фильтра Найквиста

  **Форма вызова [`liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L25898):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_fexp(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проектирование фильтра Найквиста fexp

  </details>

  **Реализация C:** [fnyquist.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-106)

  Источник: [fnyquist.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-100) · [liquid.h:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2846) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f62e6bf6ab77ef09).

  <a id="reading-method-capi_f62e6bf6ab77ef09"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L25908)

  Спроектируйте фильтры Найквиста с перевернутым гиперболическим секансом/корневым фильтром Найквиста.

  **Форма вызова [`liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L25908):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_fsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте фильтр Найквиста fsech

  </details>

  **Реализация C:** [fnyquist.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-183)

  Источник: [fnyquist.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-177) · [liquid.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2850) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4c0bc94f155402e).

  <a id="reading-method-capi_c4c0bc94f155402e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L25918)

  Конструкция приемного фильтра GMSK

  **Форма вызова [`liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L25918):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_gmskrx(input__k input__m input__beta input__dt input__h)
  ```

  **Реализация C:** [gmsk.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=ru#line-86)

  Источник: [gmsk.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=ru#line-80) · [liquid.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2844) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a62f9d1f507ba65).

  <a id="reading-method-capi_9a62f9d1f507ba65"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L25928)

  Конструкция фильтров передачи и приема GMSK

  **Форма вызова [`liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L25928):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_gmsktx(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Конструкция передающего фильтра GMSK

  </details>

  **Реализация C:** [gmsk.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=ru#line-40)

  Источник: [gmsk.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=ru#line-34) · [liquid.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2842) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29a82d61c31d8c32).

  <a id="reading-method-capi_29a82d61c31d8c32"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L25938)

  Спроектировать фильтр Рута-Найквиста-Харриса-Мердера

  **Форма вызова [`liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L25938):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_hM3(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектировать root-Nyquist harris-Moerder filter с помощью алгоритма Parks-McClellan.

  </details>

  **Реализация C:** [hM3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=ru#line-49)

  Источник: [hM3.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=ru#line-41) · [liquid.h:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2839) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1d29d2c16f16363).

  <a id="reading-method-capi_e1d29d2c16f16363"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24605)

  Спроектируйте FIR с использованием окна Kaiser.

  **Форма вызова [`liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24605):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_kaiser(input__n input__fc input__as input__mu input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте FIR с использованием окна kaiser.

  </details>

  **Реализация C:** [firdes.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-309)

  Источник: [firdes.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-303) · [liquid.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2783) · [LMX adapter: audio.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24583)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7718a7c4d3756d1a).

  <a id="reading-method-capi_7718a7c4d3756d1a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L24637)

  Спроектируйте режекторный фильтр с конечной импульсной характеристикой

  **Форма вызова [`liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L24637):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_notch(input__m input__f0 input__as input__h)
  ```

  **Реализация C:** [firdes.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-353)

  Источник: [firdes.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-348) · [liquid.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2795) · [LMX adapter: audio.lm2:24626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24626)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d6ff549c2fadf57f).

  <a id="reading-method-capi_d6ff549c2fadf57f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16356)

  Спроектируйте (корневой) фильтр Найквиста на основе прототипа.

  **Форма вызова [`liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16356):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_prototype(input__type input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте (корневой) фильтр Найквиста на основе прототипа.

  </details>

  **Реализация C:** [firdes.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-403)

  Источник: [firdes.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-396) · [liquid.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2607) · [LMX adapter: audio.lm2:16342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16342)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f4d171844c3cdcf).

  <a id="reading-method-capi_1f4d171844c3cdcf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L25948)

  Спроектируйте фильтр Найквиста с повышенным косинусом

  **Форма вызова [`liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L25948):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rcos(input__k input__m input__beta input__dt input__h)
  ```

  **Реализация C:** [rcos.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=ru#line-39)

  Источник: [rcos.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=ru#line-33) · [liquid.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2818) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fecc6f1a6d309eb2).

  <a id="reading-method-capi_fecc6f1a6d309eb2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L25958)

  Спроектируйте фильтр Найквиста с квадратным корнем Farcsech

  **Форма вызова [`liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L25958):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfarcsech(input__k input__m input__beta input__dt input__h)
  ```

  **Реализация C:** [fnyquist.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-276)

  Источник: [fnyquist.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-270) · [liquid.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2856) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54dc891aa32d13f3).

  <a id="reading-method-capi_54dc891aa32d13f3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L25968)

  Спроектируйте фильтр Найквиста с квадратным корнем fexp

  **Форма вызова [`liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L25968):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfexp(input__k input__m input__beta input__dt input__h)
  ```

  **Реализация C:** [fnyquist.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-122)

  Источник: [fnyquist.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-116) · [liquid.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2848) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e3cfe2538de6f0c).

  <a id="reading-method-capi_8e3cfe2538de6f0c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L25978)

  Спроектируйте фильтр Найквиста с квадратным корнем fsech

  **Форма вызова [`liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L25978):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfsech(input__k input__m input__beta input__dt input__h)
  ```

  **Реализация C:** [fnyquist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-199)

  Источник: [fnyquist.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=ru#line-193) · [liquid.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2852) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e9230425ca3c622).

  <a id="reading-method-capi_7e9230425ca3c622"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25988)

  Спроектируйте корневой фильтр Найквиста Кайзера

  **Форма вызова [`liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25988):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте сдвинутый по частоте корневой фильтр Найквиста на основе sinc с окном Кайзера.

  </details>

  **Реализация C:** [rkaiser.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=ru#line-47)

  Источник: [rkaiser.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=ru#line-39) · [liquid.h:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2833) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fad5b9dca22a8f23).

  <a id="reading-method-capi_fad5b9dca22a8f23"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L25998)

  Спроектируйте фильтр повышенного косинуса корня-Найквиста

  **Форма вызова [`liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L25998):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rrcos(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Спроектируйте фильтр повышенного косинуса корня-Найквиста

  </details>

  **Реализация C:** [rrcos.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=ru#line-38)

  Источник: [rrcos.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=ru#line-32) · [liquid.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2830) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a82d0a21670df0e1).

  <a id="reading-method-capi_a82d0a21670df0e1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L15738)

  Спроектируйте фильтр FIR, используя общий method окна/конуса.

  **Форма вызова [`liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L15738):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_windowf(input__wtype input__n input__fc input__arg input__h)
  ```

  **Реализация C:** [firdes.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-272)

  Источник: [firdes.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-266) · [liquid.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2771) · [LMX adapter: audio.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb80f4fd7da1bed4).

  <a id="reading-method-capi_fb80f4fd7da1bed4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L24685)

  Спроектируйте полуполосный фильтр с помощью алгоритма Паркса-Макклеллана, учитывая длину фильтра и желаемое подавление полосы задерживания.

  **Форма вызова [`liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L24685):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdespm_halfband_as(input__m input__as input__h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить поиск, чтобы найти оптимальные коэффициенты с учетом подавления полосы задерживания

  Примечание: это точный, но медленный метод, поскольку он должен выполнять итерацию по поиску конструкции полуполосного фильтра с определенной полосой перехода.

  </details>

  **Реализация C:** [firdespm_halfband.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=ru#line-218)

  Источник: [firdespm_halfband.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=ru#line-215) · [liquid.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2762) · [LMX adapter: audio.lm2:24675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24675)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ab9f1ebb8a25063).

  <a id="reading-method-capi_1ab9f1ebb8a25063"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L24699)

  Спроектируйте полуполосный фильтр с помощью алгоритма Parks-McClellan, учитывая длину фильтра и желаемую полосу перехода.

  **Форма вызова [`liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L24699):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdespm_halfband_ft(input__m input__ft input__h)
  ```

  **Реализация C — варианты исходников:** [firdespm.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=ru#line-989) · [firdespm_halfband.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=ru#line-203)

  Источник: [liquid.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2753) · [LMX adapter: audio.lm2:24689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24689) · [liquid.h:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2758) · [LMX adapter: audio.lm2:24689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24689)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1914b89e43b1c5c).

  <a id="reading-method-capi_a1914b89e43b1c5c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L16486)

  Шаблон дизайна фильтра IIR

  **Форма вызова [`liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L16486):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_iirdes(input__ftype input__btype input__format input__n input__fc input__f0 input__ap input__as input__b input__a)
  ```

  **Реализация C:** [iirdes.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-581)

  Источник: [iirdes.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=ru#line-570) · [liquid.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2982) · [LMX adapter: audio.lm2:16466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16466)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_171472f8a094af4c).

  <a id="reading-method-capi_171472f8a094af4c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-iirfilt"></a>
### IIR-фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_b`, `_nb`, `_a`, `_na` | Массивы feed-forward/feed-back коэффициентов и их отдельные длины. |
| `_order`, `_ftype`, `_btype`, `_format` | Порядок, тип прототипа/полосы и представление коэффициентов IIR. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |
| `_w`, `_zeta`, `_K`, `_alpha` | Параметры PLL либо коэффициент DC-blocker согласно конструктору. |

- [`audio.dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9097)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9097):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_copy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-434)

  Источник: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3968) · [LMX adapter: audio.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9090) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9090)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ab3ec7edfdaf895).

  <a id="reading-method-capi_6ab3ec7edfdaf895"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21412)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21412):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create(input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-95)

  Источник: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3897) · [LMX adapter: audio.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21397) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dba48ca4fe265ab9).

  <a id="reading-method-capi_dba48ca4fe265ab9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7982)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7982):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_dc_blocker(input__alpha)
  ```

  **Реализация C:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-382)

  Источник: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3954) · [LMX adapter: audio.lm2:7975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7975) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:7975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d926da1205d20e8).

  <a id="reading-method-capi_6d926da1205d20e8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27450)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27450):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_differentiator()
  ```

  **Реализация C:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-329)

  Источник: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3951) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27444) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27444)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a97d52c632c80d33).

  <a id="reading-method-capi_a97d52c632c80d33"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27456)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27456):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_integrator()
  ```

  **Реализация C:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-280)

  Источник: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3948) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27444) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27444)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f798f6b0fc3e80).

  <a id="reading-method-capi_a5f798f6b0fc3e80"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24351)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24351):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_lowpass(input__order input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-267)

  Источник: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3942) · [LMX adapter: audio.lm2:24343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24343) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:24343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24343)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6cbba6e60e9e9186).

  <a id="reading-method-capi_6cbba6e60e9e9186"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8176)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8176):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_pll(input__w input__zeta input__K)
  ```

  **Реализация C:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-406)

  Источник: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3959) · [LMX adapter: audio.lm2:8168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8168) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:8168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_26b724349ef518af).

  <a id="reading-method-capi_26b724349ef518af"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16419)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16419):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3923) · [LMX adapter: audio.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16402) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16402)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f9d8d2367545f094).

  <a id="reading-method-capi_f9d8d2367545f094"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20792)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20792):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_sos(input__b input__a input__nsos)
  ```

  **Реализация C:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-164)

  Источник: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3914) · [LMX adapter: audio.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20783) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_887eea422096e200).

  <a id="reading-method-capi_887eea422096e200"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9108)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9108):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_destroy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-481)

  Источник: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3971) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a02f879b182f8be8).

  <a id="reading-method-capi_a02f879b182f8be8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15007)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15007):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-636)

  Источник: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3990) · [LMX adapter: audio.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14997) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14997)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_15e469ad60f97c30).

  <a id="reading-method-capi_15e469ad60f97c30"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15038)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15038):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-654)

  Источник: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3998) · [LMX adapter: audio.lm2:15025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15025) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:15025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15025)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a75aa1265d7fa01d).

  <a id="reading-method-capi_a75aa1265d7fa01d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14979)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14979):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-678)

  Источник: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4015) · [LMX adapter: audio.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14969) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14969)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fc62e576076cb6be).

  <a id="reading-method-capi_fc62e576076cb6be"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9134)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9134):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_66ee32d55eb0c8d7"></a>
  **Пример на LMX · `iirfilt_cccf_get_length`**

  Сравним результат `iirfilt_cccf_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\iirfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-669)

  Источник: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4010) · [LMX adapter: audio.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9126) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66ee32d55eb0c8d7).

  <a id="reading-method-capi_66ee32d55eb0c8d7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L14957)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L14957):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_psd(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-723)

  Источник: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4023) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14949) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14949)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04d73ba4e8339916).

  <a id="reading-method-capi_04d73ba4e8339916"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15020)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15020):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-560)

  Источник: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3985) · [LMX adapter: audio.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15012) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfa09b77684e7377).

  <a id="reading-method-capi_cfa09b77684e7377"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14964)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14964):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-733)

  Источник: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4029) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14949) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14949)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f30d12a1fa77694).

  <a id="reading-method-capi_1f30d12a1fa77694"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9115)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9115):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_print(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-506)

  Источник: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3974) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b73af12654e1306).

  <a id="reading-method-capi_0b73af12654e1306"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9122)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9122):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_reset(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-535)

  Источник: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3977) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c4b0ab87b37c522).

  <a id="reading-method-capi_5c4b0ab87b37c522"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14992)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14992):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-553)

  Источник: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3980) · [LMX adapter: audio.lm2:14984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14984) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4044) · [LMX adapter: audio.lm2:14984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84d4f0536c5d227c).

  <a id="reading-method-capi_84d4f0536c5d227c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9146)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9146):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_copy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-434)

  Источник: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3968) · [LMX adapter: audio.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9139) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9139)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efebcb997acb682a).

  <a id="reading-method-capi_efebcb997acb682a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19675)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19675):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create(input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-95)

  Источник: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3897) · [LMX adapter: audio.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19660) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19660)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5213c569938aae3).

  <a id="reading-method-capi_c5213c569938aae3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7993)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7993):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_dc_blocker(input__alpha)
  ```

  **Реализация C:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-382)

  Источник: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3954) · [LMX adapter: audio.lm2:7986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7986) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:7986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7986)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87a943702ac10584).

  <a id="reading-method-capi_87a943702ac10584"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27465)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27465):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_differentiator()
  ```

  **Реализация C:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-329)

  Источник: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3951) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27459) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_266f00211ca19cc9).

  <a id="reading-method-capi_266f00211ca19cc9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27471)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27471):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_integrator()
  ```

  **Реализация C:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-280)

  Источник: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3948) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27459) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27459)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3eceada3c7eb7c0b).

  <a id="reading-method-capi_3eceada3c7eb7c0b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24363)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24363):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_lowpass(input__order input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-267)

  Источник: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3942) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24355) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24355)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a9246dac4002952).

  <a id="reading-method-capi_6a9246dac4002952"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8188)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8188):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_pll(input__w input__zeta input__K)
  ```

  **Реализация C:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-406)

  Источник: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3959) · [LMX adapter: audio.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8180) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8180)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3675e6b82de432e6).

  <a id="reading-method-capi_3675e6b82de432e6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16440)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16440):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3923) · [LMX adapter: audio.lm2:16423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16423) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:16423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bab63380b5ed3fd9).

  <a id="reading-method-capi_bab63380b5ed3fd9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19097)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19097):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_sos(input__b input__a input__nsos)
  ```

  **Реализация C:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-164)

  Источник: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3914) · [LMX adapter: audio.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19088) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19088)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2f9166f12aa60d6).

  <a id="reading-method-capi_b2f9166f12aa60d6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9157)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9157):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_destroy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-481)

  Источник: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3971) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89e519f21c706367).

  <a id="reading-method-capi_89e519f21c706367"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15100)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15100):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-636)

  Источник: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3990) · [LMX adapter: audio.lm2:15090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15090) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15090)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3114fb1ee36e83eb).

  <a id="reading-method-capi_3114fb1ee36e83eb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15131)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15131):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-654)

  Источник: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3998) · [LMX adapter: audio.lm2:15118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15118) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3a6b76d983157a5).

  <a id="reading-method-capi_d3a6b76d983157a5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15085)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15085):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-678)

  Источник: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4015) · [LMX adapter: audio.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15075) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15075)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5205f1e584292267).

  <a id="reading-method-capi_5205f1e584292267"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9183)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9183):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_length(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-669)

  Источник: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4010) · [LMX adapter: audio.lm2:9175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9175) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:9175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9175)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4865e593d72cfdb1).

  <a id="reading-method-capi_4865e593d72cfdb1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15051)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15051):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_psd(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-723)

  Источник: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4023) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15043) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15043)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bde63e499122739).

  <a id="reading-method-capi_2bde63e499122739"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15113)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15113):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-560)

  Источник: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3985) · [LMX adapter: audio.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15105) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15105)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6a697807dce48f1).

  <a id="reading-method-capi_f6a697807dce48f1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15058)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15058):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-733)

  Источник: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4029) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15043) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15043)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465409cdb8485d86).

  <a id="reading-method-capi_465409cdb8485d86"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9164)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9164):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_print(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-506)

  Источник: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3974) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10a35d770f21b6f5).

  <a id="reading-method-capi_10a35d770f21b6f5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9171)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9171):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_reset(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-535)

  Источник: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3977) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d2a8e49214cdcc7).

  <a id="reading-method-capi_4d2a8e49214cdcc7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15070)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15070):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-553)

  Источник: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3980) · [LMX adapter: audio.lm2:15062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15062) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4039) · [LMX adapter: audio.lm2:15062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62795bb12f7bcb12).

  <a id="reading-method-capi_62795bb12f7bcb12"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9195)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9195):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_copy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-434)

  Источник: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3968) · [LMX adapter: audio.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9188) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9188)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57be17301121f636).

  <a id="reading-method-capi_57be17301121f636"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19694)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19694):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create(input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-95)

  Источник: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3897) · [LMX adapter: audio.lm2:19679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19679) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:19679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19679)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ba8fd4ac877e768).

  <a id="reading-method-capi_4ba8fd4ac877e768"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8004)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8004):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_dc_blocker(input__alpha)
  ```

  **Реализация C:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-382)

  Источник: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3954) · [LMX adapter: audio.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7997) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7997)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_089cb1bc2b113e79).

  <a id="reading-method-capi_089cb1bc2b113e79"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27480)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27480):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_differentiator()
  ```

  **Реализация C:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-329)

  Источник: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3951) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27474) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27474)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_683c778a487d46ef).

  <a id="reading-method-capi_683c778a487d46ef"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27486)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27486):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_integrator()
  ```

  **Реализация C:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-280)

  Источник: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3948) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27474) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27474)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0a7653a277ed27f).

  <a id="reading-method-capi_c0a7653a277ed27f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24375)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24375):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_lowpass(input__order input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-267)

  Источник: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3942) · [LMX adapter: audio.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24367) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ceaccffb4d6697c).

  <a id="reading-method-capi_4ceaccffb4d6697c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8200)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8200):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_pll(input__w input__zeta input__K)
  ```

  **Реализация C:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-406)

  Источник: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3959) · [LMX adapter: audio.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8192) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8192)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5031cfb7a1bb3d5e).

  <a id="reading-method-capi_5031cfb7a1bb3d5e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16461)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16461):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3923) · [LMX adapter: audio.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16444) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16444)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01a8e5d8be610d9f).

  <a id="reading-method-capi_01a8e5d8be610d9f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19110)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19110):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_sos(input__b input__a input__nsos)
  ```

  **Реализация C:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-164)

  Источник: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3914) · [LMX adapter: audio.lm2:19101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19101) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:19101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abbc5c457af66e6e).

  <a id="reading-method-capi_abbc5c457af66e6e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9206)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9206):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_destroy(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-481)

  Источник: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3971) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c7a376c026621be2).

  <a id="reading-method-capi_c7a376c026621be2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-636)

  Источник: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3990) · [LMX adapter: audio.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15168) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab7a009bdc485393).

  <a id="reading-method-capi_ab7a009bdc485393"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15224)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15224):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-654)

  Источник: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3998) · [LMX adapter: audio.lm2:15211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15211) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d2102cbe2dcd8ec).

  <a id="reading-method-capi_2d2102cbe2dcd8ec"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15193)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15193):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **Реализация C:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-678)

  Источник: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4015) · [LMX adapter: audio.lm2:15183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15183) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15183)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c1d1ee1e0928d8).

  <a id="reading-method-capi_77c1d1ee1e0928d8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9232)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9232):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_length(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-669)

  Источник: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4010) · [LMX adapter: audio.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9224) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9224)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_924eec9d76327512).

  <a id="reading-method-capi_924eec9d76327512"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15144)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15144):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_psd(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-723)

  Источник: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4023) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15136) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15136)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48b63c57d0c3cc95).

  <a id="reading-method-capi_48b63c57d0c3cc95"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15206)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15206):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-560)

  Источник: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3985) · [LMX adapter: audio.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15198) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15198)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc6d34676772b74e).

  <a id="reading-method-capi_cc6d34676772b74e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15151)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15151):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-733)

  Источник: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4029) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15136) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15136)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4dd5ff2a8644f794).

  <a id="reading-method-capi_4dd5ff2a8644f794"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9213)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9213):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_print(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-506)

  Источник: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3974) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4155ed582496446b).

  <a id="reading-method-capi_4155ed582496446b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9220)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9220):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_reset(input__q)
  ```

  **Реализация C:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-535)

  Источник: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3977) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9d2210b31c5cb54).

  <a id="reading-method-capi_a9d2210b31c5cb54"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15163)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15163):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=ru#line-553)

  Источник: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3980) · [LMX adapter: audio.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15155) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4034) · [LMX adapter: audio.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84431ba189449465).

  <a id="reading-method-capi_84431ba189449465"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-iirfiltsos"></a>
### Секции второго порядка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_b`, `_a` | Три коэффициента числителя и три знаменателя секции второго порядка. |
| `_x`, `_y` | Один входной отсчёт и место для одного выходного. |
| `_fc` | Нормированная частота для вычисления групповой задержки. |

- [`audio.dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9243)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9243):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_copy(input__q)
  ```

  <a id="worked-capi_bed88f9e91f5635b"></a>
  **Пример на LMX · `iirfiltsos_cccf_copy`**

  Соберём входные данные для `iirfiltsos_cccf_copy` в одном описании метода.

  ```lm2
  ReadIirfiltsosCccfCopy:
      _q :audio.dsp\liquid_dsp\iirfiltsos_cccf
      return: audio.dsp\liquid_dsp\iirfiltsos_cccf
      run:
          return: audio.dsp\liquid_dsp\iirfiltsos_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `iirfiltsos_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-103)

  Источник: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4068) · [LMX adapter: audio.lm2:9237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9237) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:9237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9237)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bed88f9e91f5635b).

  <a id="reading-method-capi_bed88f9e91f5635b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28568)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28568):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_create(input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-57)

  Источник: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4062) · [LMX adapter: audio.lm2:28561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28561) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:28561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28561)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f55f85fe4cf86041).

  <a id="reading-method-capi_f55f85fe4cf86041"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9253)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9253):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_destroy(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-124)

  Источник: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4079) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6133e279589d5e7f).

  <a id="reading-method-capi_6133e279589d5e7f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15252)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15252):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-175)

  Источник: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4088) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3655d19fe2cf4cee).

  <a id="reading-method-capi_3655d19fe2cf4cee"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15260)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15260):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute_df1(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-188)

  Источник: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4096) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_707ef84f525a8088).

  <a id="reading-method-capi_707ef84f525a8088"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15268)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15268):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute_df2(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4104) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15242)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85e026624dc21bbf).

  <a id="reading-method-capi_85e026624dc21bbf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15237)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15237):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-267)

  Источник: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4112) · [LMX adapter: audio.lm2:15229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15229) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:15229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15229)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3c303501ffa97df1).

  <a id="reading-method-capi_3c303501ffa97df1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9259)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9259):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_print(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4082) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22fda9da52eff7e4).

  <a id="reading-method-capi_22fda9da52eff7e4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9265)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9265):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_reset(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4085) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9247)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ddc69b5c4a3f0f7).

  <a id="reading-method-capi_4ddc69b5c4a3f0f7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15282)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15282):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_set_coefficients(input__q input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-78)

  Источник: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4071) · [LMX adapter: audio.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15273) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4128) · [LMX adapter: audio.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15273)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f47b2e483746ab68).

  <a id="reading-method-capi_f47b2e483746ab68"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9276)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9276):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_copy(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-103)

  Источник: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4068) · [LMX adapter: audio.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9270) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_980f2a134890dd46).

  <a id="reading-method-capi_980f2a134890dd46"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28498)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28498):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_create(input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-57)

  Источник: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4062) · [LMX adapter: audio.lm2:28491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28491) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:28491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28491)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f17d2dce2861778).

  <a id="reading-method-capi_9f17d2dce2861778"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9286)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9286):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_destroy(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-124)

  Источник: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4079) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8b390ba193fd8ac).

  <a id="reading-method-capi_f8b390ba193fd8ac"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15310)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15310):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-175)

  Источник: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4088) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_418de1b6e64c269e).

  <a id="reading-method-capi_418de1b6e64c269e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15318)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15318):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute_df1(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-188)

  Источник: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4096) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c786075b4689b505).

  <a id="reading-method-capi_c786075b4689b505"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15326)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15326):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute_df2(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4104) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15300)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51332b59f045d3c1).

  <a id="reading-method-capi_51332b59f045d3c1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15295)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15295):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-267)

  Источник: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4112) · [LMX adapter: audio.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15287) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15287)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d12711665afd291).

  <a id="reading-method-capi_4d12711665afd291"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9292)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9292):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_print(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4082) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de4674e7119f09bd).

  <a id="reading-method-capi_de4674e7119f09bd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9298)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9298):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_reset(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4085) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9280)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e857547d35264866).

  <a id="reading-method-capi_e857547d35264866"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15340)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15340):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_set_coefficients(input__q input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-78)

  Источник: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4071) · [LMX adapter: audio.lm2:15331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15331) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4123) · [LMX adapter: audio.lm2:15331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15331)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f991b26970849b7f).

  <a id="reading-method-capi_f991b26970849b7f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9309)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9309):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_copy(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-103)

  Источник: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4068) · [LMX adapter: audio.lm2:9303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9303) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:9303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9303)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc0a5b69d097f2f3).

  <a id="reading-method-capi_cc0a5b69d097f2f3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28509)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28509):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_create(input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-57)

  Источник: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4062) · [LMX adapter: audio.lm2:28502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28502) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:28502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28502)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df596f096cf070e0).

  <a id="reading-method-capi_df596f096cf070e0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9319)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9319):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_destroy(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-124)

  Источник: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4079) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_612427eb2f9af6c2).

  <a id="reading-method-capi_612427eb2f9af6c2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15368)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15368):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-175)

  Источник: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4088) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46a5b54d11316a16).

  <a id="reading-method-capi_46a5b54d11316a16"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15376)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15376):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute_df1(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-188)

  Источник: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4096) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fd470a31396f526).

  <a id="reading-method-capi_1fd470a31396f526"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15384)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15384):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute_df2(input__q input__x input__y)
  ```

  **Реализация C:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-232)

  Источник: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4104) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15358)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e509f1f28a0cf488).

  <a id="reading-method-capi_e509f1f28a0cf488"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15353)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15353):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-267)

  Источник: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4112) · [LMX adapter: audio.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15345) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15345)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a221c7613609bc8a).

  <a id="reading-method-capi_a221c7613609bc8a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9325)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9325):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_print(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-135)

  Источник: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4082) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f64d11be41a7c085).

  <a id="reading-method-capi_f64d11be41a7c085"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9331)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9331):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_reset(input__q)
  ```

  **Реализация C:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-154)

  Источник: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4085) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9313)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b20b8ef1fe89ecf3).

  <a id="reading-method-capi_b20b8ef1fe89ecf3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15398)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15398):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_set_coefficients(input__q input__b input__a)
  ```

  **Реализация C:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=ru#line-78)

  Источник: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4071) · [LMX adapter: audio.lm2:15389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15389) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4118) · [LMX adapter: audio.lm2:15389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15389)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53df9d715b13434a).

  <a id="reading-method-capi_53df9d715b13434a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_ftype`, `_as`, `_ap` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio.dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15428)

  Выполнить преобразование Гильберта (от сложного к реальному)

  **Форма вызова [`iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15428):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_c2r_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-190)

  Источник: [liquid.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3744) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15418) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bbc86634a5a64948).

  <a id="reading-method-capi_bbc86634a5a64948"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15494)

  Выполнить преобразование Гильберта (от сложного к действительному) на блоке выборок

  **Форма вызова [`iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15494):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_c2r_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-226)

  Источник: [liquid.h:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3752) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15482) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15482)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d47842fb32c8b4a5).

  <a id="reading-method-capi_d47842fb32c8b4a5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9342)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9342):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_copy(input__q)
  ```

  <a id="worked-capi_06031fdb66c1548b"></a>
  **Пример на LMX · `iirhilbf_copy`**

  Соберём входные данные для `iirhilbf_copy` в одном описании метода.

  ```lm2
  ReadIirhilbfCopy:
      _q :audio.dsp\liquid_dsp\iirhilbf
      return: audio.dsp\liquid_dsp\iirhilbf
      run:
          return: audio.dsp\liquid_dsp\iirhilbf_copy(_q)
  ```

  При вызове `run` получим значение типа `iirhilbf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [iirhilb.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-81)

  Источник: [liquid.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3709) · [LMX adapter: audio.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9336) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9336)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06031fdb66c1548b).

  <a id="reading-method-capi_06031fdb66c1548b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L16502)

  Создайте object iirhilb с определенным type фильтра, порядком и желаемым затуханием в полосе пропускания и задерживания.

  **Форма вызова [`iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L16502):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_create(input__ftype input__n input__ap input__as)
  ```

  **Реализация C:** [iirhilb.proto.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-42)

  Источник: [liquid.h:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3698) · [LMX adapter: audio.lm2:16491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16491) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:16491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16491)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_56b053aa2803171d).

  <a id="reading-method-capi_56b053aa2803171d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30940)

  Создайте object iirhilb по умолчанию с определенным порядком фильтра.

  **Форма вызова [`iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30940):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_create_default(input__n)
  ```

  **Реализация C:** [iirhilb.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-69)

  Источник: [liquid.h:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3712) · [LMX adapter: audio.lm2:30934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30934) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:30934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30934)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f9e1651450232d2).

  <a id="reading-method-capi_0f9e1651450232d2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15451)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15451):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_decim_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-241)

  Источник: [liquid.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3762) · [LMX adapter: audio.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15441) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13686fc3217d9321).

  <a id="reading-method-capi_13686fc3217d9321"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15468)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15468):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-273)

  Источник: [liquid.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3770) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15456) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15456)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebb354da26f926ed).

  <a id="reading-method-capi_ebb354da26f926ed"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9352)

  Уничтожьте преобразование Гильберта с конечной импульсной характеристикой, освободив всю внутренне выделенную memory и object.

  **Форма вызова [`iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9352):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_destroy(input__q)
  ```

  **Реализация C:** [iirhilb.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-99)

  Источник: [liquid.h:3716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3716) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0148bb9754f390ab).

  <a id="reading-method-capi_0148bb9754f390ab"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15436)

  Выполнить интерполятор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15436):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_interp_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-289)

  Источник: [liquid.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3781) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15418) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaaf6621cd9f57ff).

  <a id="reading-method-capi_eaaf6621cd9f57ff"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15503)

  Выполнить интерполятор преобразования Гильберта (от комплексного к действительному) на блоке выборок

  **Форма вызова [`iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15503):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-321)

  Источник: [liquid.h:3789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3789) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15482) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15482)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_431343c1135cae17).

  <a id="reading-method-capi_431343c1135cae17"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L9358)

  Вывести внутренние данные object iirhilb на стандартный вывод

  **Форма вызова [`iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L9358):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_print(input__q)
  ```

  **Реализация C:** [iirhilb.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-114)

  Источник: [liquid.h:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3720) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86d392ab90bbca34).

  <a id="reading-method-capi_86d392ab90bbca34"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15413)

  Выполнить преобразование Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15413):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_r2c_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-138)

  Источник: [liquid.h:3726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3726) · [LMX adapter: audio.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15403) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d93e5dc257ad87be).

  <a id="reading-method-capi_d93e5dc257ad87be"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15477)

  Выполнить преобразование Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15477):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_r2c_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirhilb.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-175)

  Источник: [liquid.h:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3734) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15456) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15456)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92e5103f2b16e543).

  <a id="reading-method-capi_92e5103f2b16e543"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9364)

  Сбросить внутреннее состояние object iirhilb

  **Форма вызова [`iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9364):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_reset(input__q)
  ```

  **Реализация C:** [iirhilb.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=ru#line-121)

  Источник: [liquid.h:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3723) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9346)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5b5b21be41b7a071).

  <a id="reading-method-capi_5b5b21be41b7a071"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-iirinterp"></a>
### Интерполяция с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один входной отсчёт даёт M выходных. В `execute_block` вход имеет `_n` элементов, выход — `_n×M`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio.dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9375)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9375):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_copy(input__q)
  ```

  <a id="worked-capi_b832d9d742c8849e"></a>
  **Пример на LMX · `iirinterp_cccf_copy`**

  Соберём входные данные для `iirinterp_cccf_copy` в одном описании метода.

  ```lm2
  ReadIirinterpCccfCopy:
      _q :audio.dsp\liquid_dsp\iirinterp_cccf
      return: audio.dsp\liquid_dsp\iirinterp_cccf
      run:
          return: audio.dsp\liquid_dsp\iirinterp_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `iirinterp_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4482) · [LMX adapter: audio.lm2:9369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9369) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:9369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9369)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b832d9d742c8849e).

  <a id="reading-method-capi_b832d9d742c8849e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25529)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25529):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4435) · [LMX adapter: audio.lm2:25512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25512) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:25512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25512)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b2fb7f3966b13e4).

  <a id="reading-method-capi_3b2fb7f3966b13e4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30396)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30396):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-69)

  Источник: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4455) · [LMX adapter: audio.lm2:30389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30389) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:30389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30389)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a756881d3259e3f2).

  <a id="reading-method-capi_a756881d3259e3f2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24997)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24997):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4461) · [LMX adapter: audio.lm2:24978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24978) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:24978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24978)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cdaf7a2859bf96bb).

  <a id="reading-method-capi_cdaf7a2859bf96bb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9385)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9385):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_destroy(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-131)

  Источник: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4485) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4374b2abdbd66b38).

  <a id="reading-method-capi_4374b2abdbd66b38"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15531)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15531):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-155)

  Источник: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4494) · [LMX adapter: audio.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15521) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15521)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30a5a57e160e1db5).

  <a id="reading-method-capi_30a5a57e160e1db5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15548)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15548):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4503) · [LMX adapter: audio.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15536) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15536)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_140f302dfb0e1077).

  <a id="reading-method-capi_140f302dfb0e1077"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15516)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15516):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4513) · [LMX adapter: audio.lm2:15508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15508) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:15508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15508)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a33249ad7ff16934).

  <a id="reading-method-capi_a33249ad7ff16934"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9391)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9391):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_print(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-139)

  Источник: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4488) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e58def10e6c8a86c).

  <a id="reading-method-capi_e58def10e6c8a86c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9397)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9397):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_reset(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-146)

  Источник: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4491) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9379)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4fa7cb3f75932ae).

  <a id="reading-method-capi_b4fa7cb3f75932ae"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9408)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9408):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_copy(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4482) · [LMX adapter: audio.lm2:9402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9402) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:9402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9402)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec932455b6464e3f).

  <a id="reading-method-capi_ec932455b6464e3f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25300)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25300):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4435) · [LMX adapter: audio.lm2:25283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25283) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:25283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25283)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9793eefb841489d2).

  <a id="reading-method-capi_9793eefb841489d2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30407)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30407):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-69)

  Источник: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4455) · [LMX adapter: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30400) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30400)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e583350925eddc4d).

  <a id="reading-method-capi_e583350925eddc4d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25020)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25020):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4461) · [LMX adapter: audio.lm2:25001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25001) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:25001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d6663cc2a424d91).

  <a id="reading-method-capi_2d6663cc2a424d91"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9418)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9418):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_destroy(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-131)

  Источник: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4485) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bdca21278ea09bd1).

  <a id="reading-method-capi_bdca21278ea09bd1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15576)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15576):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-155)

  Источник: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4494) · [LMX adapter: audio.lm2:15566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15566) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:15566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_723d944c0614b79a).

  <a id="reading-method-capi_723d944c0614b79a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15593)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15593):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4503) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15581) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_781885c46e2b9b8a).

  <a id="reading-method-capi_781885c46e2b9b8a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15561)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15561):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4513) · [LMX adapter: audio.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15553) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15553)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d332240456ae23e2).

  <a id="reading-method-capi_d332240456ae23e2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9424)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9424):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_print(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-139)

  Источник: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4488) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97871099d92dbec7).

  <a id="reading-method-capi_97871099d92dbec7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9430)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9430):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_reset(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-146)

  Источник: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4491) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ffb3685db6520de).

  <a id="reading-method-capi_3ffb3685db6520de"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9441)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9441):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_copy(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-115)

  Источник: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4482) · [LMX adapter: audio.lm2:9435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9435) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:9435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_604977bb147f2ecf).

  <a id="reading-method-capi_604977bb147f2ecf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25321)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25321):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **Реализация C:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-45)

  Источник: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4435) · [LMX adapter: audio.lm2:25304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25304) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:25304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25304)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0cdfc5a18edfb57d).

  <a id="reading-method-capi_0cdfc5a18edfb57d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30418)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30418):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create_default(input__M input__order)
  ```

  **Реализация C:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-69)

  Источник: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4455) · [LMX adapter: audio.lm2:30411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30411) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:30411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30411)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_691eb069a440f3f6).

  <a id="reading-method-capi_691eb069a440f3f6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25043)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25043):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **Реализация C:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4461) · [LMX adapter: audio.lm2:25024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25024) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:25024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25024)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71538ce751a1b8f4).

  <a id="reading-method-capi_71538ce751a1b8f4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9451)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9451):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_destroy(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-131)

  Источник: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4485) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12245c799040fe02).

  <a id="reading-method-capi_12245c799040fe02"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15621)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15621):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-155)

  Источник: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4494) · [LMX adapter: audio.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15611) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15611)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd04a1b8c86e9d05).

  <a id="reading-method-capi_dd04a1b8c86e9d05"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15638)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15638):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-171)

  Источник: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4503) · [LMX adapter: audio.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15626) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15626)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd9f37ed3dceaf5a).

  <a id="reading-method-capi_bd9f37ed3dceaf5a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15606)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15606):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_groupdelay(input__q input__fc)
  ```

  **Реализация C:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-187)

  Источник: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4513) · [LMX adapter: audio.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15598) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15598)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0691e72cc69a7942).

  <a id="reading-method-capi_0691e72cc69a7942"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9457)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9457):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_print(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-139)

  Источник: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4488) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4639f9321fde3eaf).

  <a id="reading-method-capi_4639f9321fde3eaf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9463)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9463):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_reset(input__q)
  ```

  **Реализация C:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=ru#line-146)

  Источник: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4491) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9445)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_640bbc83219e6102).

  <a id="reading-method-capi_640bbc83219e6102"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-filter-analysis"></a>
### Характеристики фильтра

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_g`, `_g_len`, `_lag` | Второй фильтр и его длина для корреляции; `_lag` — сдвиг в отсчётах. |
| `_fc`, `_H`, `_nfft` | Нормированная частота, место для комплексного отклика и размер FFT при оценке характеристик. |
| `_rms`, `_max` | Выходные RMS и максимальное значение характеристики, вычисляемой выбранной функцией. |

- [`audio.dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L19517)

  liquid_filter_autocorr()

  **Форма вызова [`liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L19517):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_autocorr(input__h input__h_len input__lag)
  ```

  <a id="worked-capi_bb3d0c17aae3734f"></a>
  **Пример на LMX · `liquid_filter_autocorr`**

  Измерим отклонение результата `liquid_filter_autocorr` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\liquid_filter_autocorr(_h _h_len _lag)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет auto-correlation фильтра при заданном lag.

  Анализ filter

  liquid_filter_autocorr()

  Вычисляет auto-correlation фильтра при заданном lag.

  </details>

  **Реализация C:** [firdes.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-503)

  Источник: [firdes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-492) · [liquid.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2879) · [LMX adapter: audio.lm2:19507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb3d0c17aae3734f).

  <a id="reading-method-capi_bb3d0c17aae3734f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L19732)

  liquid_filter_crosscorr()

  **Форма вызова [`liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L19732):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_crosscorr(input__h input__h_len input__g input__g_len input__lag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет cross-correlation двух filters при заданном lag.

  liquid_filter_crosscorr()

  Вычисляет cross-correlation двух filters при заданном lag.

  </details>

  **Реализация C:** [firdes.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-531)

  Источник: [firdes.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-522) · [liquid.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2890) · [LMX adapter: audio.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19718)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bc5bc098c9c19d9e).

  <a id="reading-method-capi_bc5bc098c9c19d9e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L19502)

  Вычислить относительную внеполосную энергию

  **Форма вызова [`liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L19502):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_energy(input__h input__h_len input__fc input__nfft)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислить относительную внеполосную энергию

  </details>

  **Реализация C:** [firdes.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-621)

  Источник: [firdes.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-615) · [liquid.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2921) · [LMX adapter: audio.lm2:19490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8364b87c175e8a7).

  <a id="reading-method-capi_c8364b87c175e8a7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L20005)

  liquid_filter_isi()

  **Форма вызова [`liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L20005):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_isi(input__h input__k input__m input__rms input__max)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет inter-symbol interference (ISI), как RMS,
  так и максимальное значение, для filter _h.

  liquid_filter_isi()

  Вычисляет inter-symbol interference (ISI), как RMS,
  так и максимальное значение, для filter _h.

  </details>

  **Реализация C:** [firdes.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-585)

  Источник: [firdes.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-575) · [liquid.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2905) · [LMX adapter: audio.lm2:19994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_530fbdcccb9f56fe).

  <a id="reading-method-capi_530fbdcccb9f56fe"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L21145)

  Получите статическую частотную характеристику из коэффициентов фильтра на определенной частоте с комплексными коэффициентами.

  **Форма вызова [`liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L21145):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_freqrespcf(input__h input__h_len input__fc input__H)
  ```

  **Реализация C:** [firdes.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-702)

  Источник: [liquid.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2943) · [LMX adapter: audio.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21133) · [liquid.h:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2949) · [LMX adapter: audio.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16e5e76aae4d02ac).

  <a id="reading-method-capi_16e5e76aae4d02ac"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L19485)

  Получите статическую частотную характеристику из коэффициентов фильтра на определенной частоте с вещественными коэффициентами.

  **Форма вызова [`liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L19485):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_freqrespf(input__h input__h_len input__fc input__H)
  ```

  **Реализация C:** [firdes.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=ru#line-680)

  Источник: [liquid.h:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2932) · [LMX adapter: audio.lm2:19473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19473) · [liquid.h:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-2938) · [LMX adapter: audio.lm2:19473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19473)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d6666447cca4f27).

  <a id="reading-method-capi_6d6666447cca4f27"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L19627)

  решить уравнения Юла-Уокера, используя рекурсию Левинсона-Дурбина для автокорреляции _symmetric_

  **Форма вызова [`liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L19627):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_levinson(input__r input__p input__a input__e)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечания:
  По определению _a[0] = 1.0

  решит уравнения Юла-Уокера, используя рекурсию Левинсона-Дурбина для автокорреляции _symmetric_

  примечания:
  По определению _a[0] = 1.0

  </details>

  **Реализация C:** [lpc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=ru#line-78)

  Источник: [lpc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=ru#line-69) · [liquid.h:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3195) · [LMX adapter: audio.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19617)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6c9fe3fefa004f6).

  <a id="reading-method-capi_a6c9fe3fefa004f6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L20021)

  линейное предсказание

  **Форма вызова [`liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L20021):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lpc(input__x input__n input__p input__a input__g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить коэффициенты линейного прогнозирования для входного сигнала _x _e : дисперсия ошибки прогнозирования, [размер: _p+1 x 1]

  вычислить коэффициенты линейного прогнозирования для входного сигнала _x _e : дисперсия ошибки прогнозирования [размер: _p+1 x 1]

  </details>

  **Реализация C:** [lpc.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=ru#line-39)

  Источник: [lpc.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=ru#line-34) · [liquid.h:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3179) · [LMX adapter: audio.lm2:20009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f02b66c8a16d644b).

  <a id="reading-method-capi_f02b66c8a16d644b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-ordfilt"></a>
### Порядковые статистики

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_k`, `_m` | Длина окна и ранг выбираемого элемента; конкретный конструктор задаёт окно `_n` или `2×_m+1`. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |

- [`audio.dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27749)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27749):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_copy(input__q)
  ```

  <a id="worked-capi_b6d2ad944d6ef065"></a>
  **Пример на LMX · `ordfilt_rrrf_copy`**

  Соберём входные данные для `ordfilt_rrrf_copy` в одном описании метода.

  ```lm2
  ReadOrdfiltRrrfCopy:
      _q :audio.dsp\liquid_dsp\ordfilt_rrrf
      return: audio.dsp\liquid_dsp\ordfilt_rrrf
      run:
          return: audio.dsp\liquid_dsp\ordfilt_rrrf_copy(_q)
  ```

  При вызове `run` получим значение типа `ordfilt_rrrf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [ordfilt.proto.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-100)

  Источник: [liquid.h:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5687) · [LMX adapter: audio.lm2:27743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27743) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:27743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27743)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6d2ad944d6ef065).

  <a id="reading-method-capi_b6d2ad944d6ef065"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30890)

  Создайте object фильтра статистики заказов (ordfilt), указав размер buffer и соответствующий index выборки статистики заказов.

  **Форма вызова [`ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30890):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_create(input__n input__k)
  ```

  **Реализация C:** [ordfilt.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-66)

  Источник: [liquid.h:5676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5676) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30882) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30882)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e63ea472b822ee87).

  <a id="reading-method-capi_e63ea472b822ee87"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30801)

  Создайте медианный фильтр путем определения полудлины buffer.

  **Форма вызова [`ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30801):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_create_medfilt(input__m)
  ```

  **Реализация C:** [ordfilt.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-94)

  Источник: [liquid.h:5683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5683) · [LMX adapter: audio.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30795) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30795)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d92ffab98b3a9b0f).

  <a id="reading-method-capi_d92ffab98b3a9b0f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27759)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27759):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_destroy(input__q)
  ```

  **Реализация C:** [ordfilt.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-124)

  Источник: [liquid.h:5690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5690) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99b54beec7d06f1b).

  <a id="reading-method-capi_99b54beec7d06f1b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17734)

  Выполнить во внутреннем buffer фильтра

  **Форма вызова [`ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17734):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [ordfilt.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-183)

  Источник: [liquid.h:5713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5713) · [LMX adapter: audio.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17726) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17726)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3295943aae9b33bc).

  <a id="reading-method-capi_3295943aae9b33bc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17767)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17767):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [ordfilt.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-222)

  Источник: [liquid.h:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5727) · [LMX adapter: audio.lm2:17754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17754) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:17754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17754)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2726d7cbb51a2897).

  <a id="reading-method-capi_2726d7cbb51a2897"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L17721)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L17721):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **Реализация C:** [ordfilt.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-208)

  Источник: [liquid.h:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5719) · [LMX adapter: audio.lm2:17711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17711) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:17711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17711)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f3b2709397e6fef).

  <a id="reading-method-capi_8f3b2709397e6fef"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27765)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27765):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_print(input__q)
  ```

  **Реализация C:** [ordfilt.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-146)

  Источник: [liquid.h:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5696) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c9edd97f126cf422).

  <a id="reading-method-capi_c9edd97f126cf422"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L17706)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L17706):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [ordfilt.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-155)

  Источник: [liquid.h:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5699) · [LMX adapter: audio.lm2:17698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17698) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:17698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17698)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e334bd17d4312a8).

  <a id="reading-method-capi_2e334bd17d4312a8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27771)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27771):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_reset(input__q)
  ```

  **Реализация C:** [ordfilt.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-136)

  Источник: [liquid.h:5693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5693) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b437fcc5cdbf9753).

  <a id="reading-method-capi_b437fcc5cdbf9753"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L17749)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L17749):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [ordfilt.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=ru#line-169)

  Источник: [liquid.h:5705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5705) · [LMX adapter: audio.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17739) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5738) · [LMX adapter: audio.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17739)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3523466aba4fbc7).

  <a id="reading-method-capi_f3523466aba4fbc7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y0`, `_y1` | Два входных отсчёта `_x` и два выхода банка: низкочастотный `_y0` и высокочастотный `_y1`. |

- [`audio.dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22155)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22155):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  <a id="worked-capi_5fa3003f71bfeae4"></a>
  **Пример на LMX · `resamp2_cccf_filter_execute`**

  Сверим ответ `resamp2_cccf_filter_execute` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\resamp2_cccf_filter_execute(_q _x _y0 _y1)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4815) · [LMX adapter: audio.lm2:22143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22143) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:22143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5fa3003f71bfeae4).

  <a id="reading-method-capi_5fa3003f71bfeae4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22262)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22262):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **Реализация C:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4815) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22250) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57460425a7c8ca2b).

  <a id="reading-method-capi_57460425a7c8ca2b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22369)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22369):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **Реализация C:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=ru#line-250)

  Источник: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4815) · [LMX adapter: audio.lm2:22357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22357) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-4866) · [LMX adapter: audio.lm2:22357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e7e437a0ab37ed2).

  <a id="reading-method-capi_4e7e437a0ab37ed2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
