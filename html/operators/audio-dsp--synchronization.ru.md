# Синхронизация и оценка канала

Синхронизация и оценка канала — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Синхронизация восстанавливает время символов, частоту и фазу по принятому потоку. Детекторы ищут известную последовательность, эквалайзеры компенсируют канал, а отслеживающие объекты обновляют оценки по мере поступления отсчётов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-synchronization"></a>
## Синхронизация и оценка канала

Восстановление временных и фазовых параметров сигнала, оценка и компенсация канала.


<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_s`, `_s_len` | Эталонная последовательность для поиска и её длина. |
| `_x`, `_n`, `_buf_len` | Входной сигнал и число входных отсчётов. |
| `_threshold`, `_dphi_max` | Порог обнаружения и предел поиска частотного рассогласования в радианах на отсчёт. |
| `_dphi_hat`, `_tau_hat`, `_rxy`, `_g` | Оценки частотного/временного рассогласования, корреляции и амплитуды. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio.dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21162)

  Создать синхронизатор перед демодуляцией из внешней последовательности

  **Форма вызова [`bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21162):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **Реализация C:** [bpresync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-65)

  Источник: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6954) · [LMX adapter: audio.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21150) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21150)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b72b9486b19f72b7).

  <a id="reading-method-capi_b72b9486b19f72b7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5421)

  Уничтожить преддемодирующий синхронизатор, освободив всю внутреннюю memory.

  **Форма вызова [`bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5421):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_destroy(input__q)
  ```

  **Реализация C:** [bpresync.proto.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-120)

  Источник: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6964) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2630c8336d6e79b8).

  <a id="reading-method-capi_2630c8336d6e79b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10382)

  Сопоставьте исходную последовательность с внутренним input buffer

  **Форма вызова [`bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10382):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **Реализация C:** [bpresync.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-179)

  Источник: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6979) · [LMX adapter: audio.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10372) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3859d2e19d7e1a17).

  <a id="reading-method-capi_3859d2e19d7e1a17"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5427)

  Распечатать внутреннее состояние синхронизатора перед демодуляцией

  **Форма вызова [`bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5427):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_print(input__q)
  ```

  **Реализация C:** [bpresync.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-147)

  Источник: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6967) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5e83cd36f765b2c5).

  <a id="reading-method-capi_5e83cd36f765b2c5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10367)

  Вставьте входной образец в синхронизатор перед демодуляцией

  **Форма вызова [`bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10367):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_push(input__q input__x)
  ```

  **Реализация C:** [bpresync.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-166)

  Источник: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6973) · [LMX adapter: audio.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10359) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10359)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_507a345f6a4d9f57).

  <a id="reading-method-capi_507a345f6a4d9f57"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5433)

  Сброс внутреннего состояния синхронизатора перед демодуляцией

  **Форма вызова [`bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5433):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_reset(input__q)
  ```

  **Реализация C:** [bpresync.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=ru#line-153)

  Источник: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6970) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06828fabe3bb92ed).

  <a id="reading-method-capi_06828fabe3bb92ed"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10451)

  Коррелируйте входной сигнал с внутренней последовательностью

  **Форма вызова [`bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10451):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_correlate(input__q input__x input__y)
  ```

  **Реализация C:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-152)

  Источник: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6914) · [LMX adapter: audio.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10441) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6932) · [LMX adapter: audio.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b973f5655fb7f6db).

  <a id="reading-method-capi_b973f5655fb7f6db"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25361)

  Создайте object bsync с учетом входной корреляционной последовательности.

  **Форма вызова [`bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25361):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_create(input__n input__v)
  ```

  **Реализация C:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-49)

  Источник: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6894) · [LMX adapter: audio.lm2:25353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25353) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6932) · [LMX adapter: audio.lm2:25353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25353)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6018f0e4133a1474).

  <a id="reading-method-capi_6018f0e4133a1474"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30471)

  Создать двоичный синхронизатор из m-последовательности

  **Форма вызова [`bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30471):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_create_msequence(input__g input__k)
  ```

  **Реализация C:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-76)

  Источник: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6900) · [LMX adapter: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30464) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6932) · [LMX adapter: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e5a10e9af5f4b717).

  <a id="reading-method-capi_e5a10e9af5f4b717"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5545)

  Уничтожить object двоичного синхронизатора, освободив всю внутреннюю memory.

  **Форма вызова [`bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5545):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_destroy(input__q)
  ```

  **Реализация C:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-131)

  Источник: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6906) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5539) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6932) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57945e8805010aef).

  <a id="reading-method-capi_57945e8805010aef"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5551)

  Распечатать внутренние данные object на стандартный вывод

  **Форма вызова [`bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5551):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_print(input__q)
  ```

  **Реализация C:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-146)

  Источник: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6910) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5539) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6932) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb3d60da35f2dd92).

  <a id="reading-method-capi_cb3d60da35f2dd92"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10466)

  Коррелируйте входной сигнал с внутренней последовательностью

  **Форма вызова [`bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10466):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_correlate(input__q input__x input__y)
  ```

  **Реализация C:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-152)

  Источник: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6914) · [LMX adapter: audio.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10456) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6927) · [LMX adapter: audio.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10456)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ff6be8c1fb60d54).

  <a id="reading-method-capi_0ff6be8c1fb60d54"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25083)

  Создайте object bsync с учетом входной корреляционной последовательности.

  **Форма вызова [`bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25083):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_create(input__n input__v)
  ```

  **Реализация C:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-49)

  Источник: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6894) · [LMX adapter: audio.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25075) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6927) · [LMX adapter: audio.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25075)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3e07d049b77da36).

  <a id="reading-method-capi_f3e07d049b77da36"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30482)

  Создать двоичный синхронизатор из m-последовательности

  **Форма вызова [`bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30482):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_create_msequence(input__g input__k)
  ```

  **Реализация C:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-76)

  Источник: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6900) · [LMX adapter: audio.lm2:30475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30475) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6927) · [LMX adapter: audio.lm2:30475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30475)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_203d5a5b8ed5d3e8).

  <a id="reading-method-capi_203d5a5b8ed5d3e8"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5562)

  Уничтожить object двоичного синхронизатора, освободив всю внутреннюю memory.

  **Форма вызова [`bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5562):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_destroy(input__q)
  ```

  **Реализация C:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-131)

  Источник: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6906) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5556) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6927) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5556)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8c415cc41eecaa37).

  <a id="reading-method-capi_8c415cc41eecaa37"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5568)

  Распечатать внутренние данные object на стандартный вывод

  **Форма вызова [`bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5568):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_print(input__q)
  ```

  **Реализация C:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-146)

  Источник: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6910) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5556) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6927) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5556)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f303c5d0a1db0d3).

  <a id="reading-method-capi_9f303c5d0a1db0d3"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10481)

  Коррелируйте входной сигнал с внутренней последовательностью

  **Форма вызова [`bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10481):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_correlate(input__q input__x input__y)
  ```

  **Реализация C:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-152)

  Источник: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6914) · [LMX adapter: audio.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10471) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6922) · [LMX adapter: audio.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10471)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c2cc6ec4d3306b5c).

  <a id="reading-method-capi_c2cc6ec4d3306b5c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25095)

  Создайте object bsync с учетом входной корреляционной последовательности.

  **Форма вызова [`bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25095):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_create(input__n input__v)
  ```

  **Реализация C:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-49)

  Источник: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6894) · [LMX adapter: audio.lm2:25087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25087) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6922) · [LMX adapter: audio.lm2:25087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25087)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39063e5ff6a5396b).

  <a id="reading-method-capi_39063e5ff6a5396b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30493)

  Создать двоичный синхронизатор из m-последовательности

  **Форма вызова [`bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30493):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_create_msequence(input__g input__k)
  ```

  **Реализация C:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-76)

  Источник: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6900) · [LMX adapter: audio.lm2:30486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30486) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6922) · [LMX adapter: audio.lm2:30486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30486)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_902389296fac4691).

  <a id="reading-method-capi_902389296fac4691"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5579)

  Уничтожить object двоичного синхронизатора, освободив всю внутреннюю memory.

  **Форма вызова [`bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5579):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_destroy(input__q)
  ```

  **Реализация C:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-131)

  Источник: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6906) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5573) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6922) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5573)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f4c93fb0309ade5).

  <a id="reading-method-capi_7f4c93fb0309ade5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5585)

  Распечатать внутренние данные object на стандартный вывод

  **Форма вызова [`bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5585):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_print(input__q)
  ```

  **Реализация C:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=ru#line-146)

  Источник: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6910) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5573) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6922) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5573)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64f09c3a744d57f7).

  <a id="reading-method-capi_64f09c3a744d57f7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11001)

  Пропустите образец через коррелятор преддемодулирующего детектора. Возвращает '1', если сигнал был обнаружен, '0' в противном случае.

  **Форма вызова [`detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11001):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_correlate(input__q input__x input__tau_hat input__dphi_hat input__gamma_hat)
  ```

  **Реализация C:** [detector_cccf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=ru#line-245)

  Источник: [liquid.h:7300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7300) · [LMX adapter: audio.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10989) · [liquid.h:7307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7307) · [LMX adapter: audio.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8213f8410808fa26).

  <a id="reading-method-capi_8213f8410808fa26"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21128)

  создать преддемодный детектор

  **Форма вызова [`detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21128):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_create(input__s input__n input__threshold input__dphi_max)
  ```

  **Реализация C:** [detector_cccf.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=ru#line-108)

  Источник: [liquid.h:7281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7281) · [LMX adapter: audio.lm2:21117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21117) · [liquid.h:7286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7286) · [LMX adapter: audio.lm2:21117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21117)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_321948f21bfcb401).

  <a id="reading-method-capi_321948f21bfcb401"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6157)

  уничтожить object детектора перед демодификацией

  **Форма вызова [`detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6157):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_destroy(input__q)
  ```

  **Реализация C:** [detector_cccf.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=ru#line-178)

  Источник: [liquid.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7291) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152) · [liquid.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7292) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8d9721db756dff7).

  <a id="reading-method-capi_f8d9721db756dff7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6163)

  распечатать внутреннее состояние детектора перед демодуляцией

  **Форма вызова [`detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6163):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_print(input__q)
  ```

  **Реализация C:** [detector_cccf.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=ru#line-209)

  Источник: [liquid.h:7294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7294) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152) · [liquid.h:7295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7295) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9336e38f2b43437c).

  <a id="reading-method-capi_9336e38f2b43437c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6169)

  сброс внутреннего состояния детектора перед демодуляцией

  **Форма вызова [`detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6169):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_reset(input__q)
  ```

  **Реализация C:** [detector_cccf.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=ru#line-219)

  Источник: [liquid.h:7297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7297) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152) · [liquid.h:7298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7298) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3f7f96e32232d7d).

  <a id="reading-method-capi_a3f7f96e32232d7d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21178)

  Создать синхронизатор перед демодуляцией из внешней последовательности

  **Форма вызова [`presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21178):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **Реализация C:** [presync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-65)

  Источник: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6954) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21166) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21166)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5e5a9705bd2a591).

  <a id="reading-method-capi_c5e5a9705bd2a591"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27851)

  Уничтожить преддемодирующий синхронизатор, освободив всю внутреннюю memory.

  **Форма вызова [`presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27851):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_destroy(input__q)
  ```

  **Реализация C:** [presync.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-122)

  Источник: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6964) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49d1e75577c95638).

  <a id="reading-method-capi_49d1e75577c95638"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17849)

  Сопоставьте исходную последовательность с внутренним input buffer

  **Форма вызова [`presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17849):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **Реализация C:** [presync.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-178)

  Источник: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6979) · [LMX adapter: audio.lm2:17839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17839) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:17839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_575feaef4283d497).

  <a id="reading-method-capi_575feaef4283d497"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27857)

  Распечатать внутреннее состояние синхронизатора перед демодуляцией

  **Форма вызова [`presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27857):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_print(input__q)
  ```

  **Реализация C:** [presync.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-149)

  Источник: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6967) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c871d0aa43433448).

  <a id="reading-method-capi_c871d0aa43433448"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L17834)

  Вставьте входной образец в синхронизатор перед демодуляцией

  **Форма вызова [`presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L17834):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_push(input__q input__x)
  ```

  **Реализация C:** [presync.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-165)

  Источник: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6973) · [LMX adapter: audio.lm2:17826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17826) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:17826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17826)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0286fb99bbe588c9).

  <a id="reading-method-capi_0286fb99bbe588c9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27863)

  Сброс внутреннего состояния синхронизатора перед демодуляцией

  **Форма вызова [`presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27863):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_reset(input__q)
  ```

  **Реализация C:** [presync.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=ru#line-155)

  Источник: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6970) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27845)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5cec560319d9be8a).

  <a id="reading-method-capi_5cec560319d9be8a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27875)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27875):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_copy(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-267)

  Источник: [liquid.h:7065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7065) · [LMX adapter: audio.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27868) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_329cff5881e56f92).

  <a id="reading-method-capi_329cff5881e56f92"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21024)

  Создайте детектор с общей последовательностью

  **Форма вызова [`qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21024):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create(input__s input__s_len)
  ```

  **Реализация C:** [qdetector.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-83)

  Источник: [liquid.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7013) · [LMX adapter: audio.lm2:21016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21016) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:21016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21016)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c52f92d2ade75c8c).

  <a id="reading-method-capi_c52f92d2ade75c8c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21198)

  Создайте детектор из последовательности символов с помощью внутреннего линейного интерполятора

  **Форма вызова [`qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21198):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_linear(input__sequence input__sequence_len input__ftype input__k input__m input__beta)
  ```

  **Реализация C:** [qdetector.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-142)

  Источник: [liquid.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7019) · [LMX adapter: audio.lm2:21183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21183) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:21183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21183)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89c9c8e5079ef4dd).

  <a id="reading-method-capi_89c9c8e5079ef4dd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27950)

  Уничтожить object синхронизатора и освободить всю внутреннюю memory.

  **Форма вызова [`qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27950):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_destroy(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-306)

  Источник: [liquid.h:7068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7068) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa0e7262efc165e3).

  <a id="reading-method-capi_fa0e7262efc165e3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17904)

  запустить детектор, ища последовательность; вернуть pointer на выровненные буферизованные образцы

  **Форма вызова [`qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17904):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_execute(input__q input__x)
  ```

  **Реализация C:** [qdetector.proto.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-352)

  Источник: [liquid.h:7077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7077) · [LMX adapter: audio.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17895) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17895)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a1d56b57e8d92ea).

  <a id="reading-method-capi_0a1d56b57e8d92ea"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L27975)

  Получить длину output buffer после обнаружения

  **Форма вызова [`qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L27975):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_buf_len(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-449)

  Источник: [liquid.h:7114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7114) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27968) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27968)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4ab626edf6462b6).

  <a id="reading-method-capi_b4ab626edf6462b6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L27897)

  Получите оценку offset несущей частоты обнаруженного frame

  **Форма вызова [`qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L27897):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_dphi(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-473)

  Источник: [liquid.h:7126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7126) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_448c06d7a5d0cd4e).

  <a id="reading-method-capi_448c06d7a5d0cd4e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L27904)

  Получить усиление канала обнаруженного frame

  **Форма вызова [`qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L27904):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_gamma(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-467)

  Источник: [liquid.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7123) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0caef7aab2e14ba).

  <a id="reading-method-capi_a0caef7aab2e14ba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L27911)

  Получите оценку offset фазы несущей обнаруженного frame

  **Форма вызова [`qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L27911):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_phi(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-479)

  Источник: [liquid.h:7129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7129) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_36519120f26b0abe).

  <a id="reading-method-capi_36519120f26b0abe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L27918)

  Получить диапазон поиска offset несущей

  **Форма вызова [`qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L27918):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_range(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-398)

  Источник: [liquid.h:7089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7089) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b13fe197638a4a4).

  <a id="reading-method-capi_2b13fe197638a4a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L27925)

  Получите вывод коррелятора обнаруженного frame

  **Форма вызова [`qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L27925):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_rxy(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-455)

  Источник: [liquid.h:7117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7117) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_023a6cec69512fa3).

  <a id="reading-method-capi_023a6cec69512fa3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L27982)

  Получить длину исходной последовательности

  **Форма вызова [`qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L27982):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_seq_len(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-437)

  Источник: [liquid.h:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7108) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27968) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27968)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_562efd4a9c1ab5e0).

  <a id="reading-method-capi_562efd4a9c1ab5e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L27886)

  Получить pointer на исходную последовательность

  **Форма вызова [`qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L27886):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_sequence(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-443)

  Источник: [liquid.h:7111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7111) · [LMX adapter: audio.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27879) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27879)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e4d98a10d35cbfc).

  <a id="reading-method-capi_9e4d98a10d35cbfc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L27932)

  Получите оценку дробного временного offset обнаруженного frame

  **Форма вызова [`qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L27932):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_tau(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-461)

  Источник: [liquid.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7120) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66aab2f14ba3ca9e).

  <a id="reading-method-capi_66aab2f14ba3ca9e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L27939)

  получить порог обнаружения

  **Форма вызова [`qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L27939):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_threshold(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-380)

  Источник: [liquid.h:7081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7081) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d16cccacdcb137a).

  <a id="reading-method-capi_0d16cccacdcb137a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27957)

  Вывести информацию об object синхронизатора на стандартный вывод

  **Форма вызова [`qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27957):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_print(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-325)

  Источник: [liquid.h:7074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7074) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82601babd4ec3e42).

  <a id="reading-method-capi_82601babd4ec3e42"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27964)

  Сбросить внутренний buffer object синхронизатора

  **Форма вызова [`qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27964):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_reset(input__q)
  ```

  **Реализация C:** [qdetector.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-338)

  Источник: [liquid.h:7071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7071) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27943)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30421fd1015e7ddf).

  <a id="reading-method-capi_30421fd1015e7ddf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17864)

  Установить диапазон поиска offset несущей; обратите внимание, что чем больше это значение, тем больше тактов потребуется для выполнения(). Фактически это значение представляет собой процент от входной частоты дискретизации: fmax = 2 * pi * _dphi_max/Fs относительно частоты дискретизации [радианы/выборка]

  **Форма вызова [`qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17864):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_range(input__q input__dphi_max)
  ```

  **Реализация C:** [qdetector.proto.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-404)

  Источник: [liquid.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7092) · [LMX adapter: audio.lm2:17854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17854) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:17854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17854)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5eb626418125c19).

  <a id="reading-method-capi_c5eb626418125c19"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L17890)

  Установите диапазон поиска offset несущей на основе index offset FFT 0 <= _index_max < sequence_len.

  **Форма вызова [`qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L17890):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_range_index(input__q input__index_max)
  ```

  **Реализация C:** [qdetector.proto.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-419)

  Источник: [liquid.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7101) · [LMX adapter: audio.lm2:17882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17882) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:17882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17882)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ce278c1bb49bb45).

  <a id="reading-method-capi_8ce278c1bb49bb45"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17877)

  Установите порог обнаружения (должен находиться в диапазоне от 0 до 1, хорошей отправной точкой является 0.5)

  **Форма вызова [`qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17877):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_threshold(input__q input__threshold)
  ```

  **Реализация C:** [qdetector.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=ru#line-386)

  Источник: [liquid.h:7084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7084) · [LMX adapter: audio.lm2:17868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17868) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7132) · [LMX adapter: audio.lm2:17868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_144cdf83e0b23ef0).

  <a id="reading-method-capi_144cdf83e0b23ef0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27994)

  Копировать object рекурсивно, включая все внутренние object и состояние

  **Форма вызова [`qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27994):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_copy(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-158)

  Источник: [liquid.h:7201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7201) · [LMX adapter: audio.lm2:27987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27987) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:27987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e55ed936a38cd1e7).

  <a id="reading-method-capi_e55ed936a38cd1e7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21222)

  создать детектор с общей последовательностью

  **Форма вызова [`qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21222):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_create_linear(input__s input__s_len input__ftype input__k input__m input__beta input__callback input__context)
  ```

  **Реализация C:** [qdsync.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-116)

  Источник: [liquid.h:7159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7159) · [LMX adapter: audio.lm2:21203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21203) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:21203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21203)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_570dad119e72ff93).

  <a id="reading-method-capi_570dad119e72ff93"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28069)

  Уничтожить object синхронизатора и освободить всю внутреннюю memory.

  **Форма вызова [`qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28069):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_destroy(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-184)

  Источник: [liquid.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7204) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f472d0f98c4874b9).

  <a id="reading-method-capi_f472d0f98c4874b9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17975)

  выполнить блок образцов

  **Форма вызова [`qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17975):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_execute(input__q input__buf input__buf_len)
  ```

  **Реализация C:** [qdsync.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-303)

  Источник: [liquid.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7241) · [LMX adapter: audio.lm2:17964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17964) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17964)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67afc407811c1721).

  <a id="reading-method-capi_67afc407811c1721"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28016)

  Получите оценку offset частоты синхронизатора после обнаружения frame

  **Форма вызова [`qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28016):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_dphi(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-361)

  Источник: [liquid.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7264) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75c6ffe48c7d7373).

  <a id="reading-method-capi_75c6ffe48c7d7373"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L28023)

  Получить усиление канала синхронизатора после обнаружения frame

  **Форма вызова [`qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L28023):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_gamma(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-355)

  Источник: [liquid.h:7261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7261) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6cfcbb4cd6549adb).

  <a id="reading-method-capi_6cfcbb4cd6549adb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28030)

  Получите оценку offset фазы синхронизатора после обнаружения frame

  **Форма вызова [`qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28030):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_phi(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-367)

  Источник: [liquid.h:7267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7267) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb8d04912662de16).

  <a id="reading-method-capi_fb8d04912662de16"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L28037)

  Получить диапазон поиска offset несущей

  **Форма вызова [`qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L28037):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_range(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-235)

  Источник: [liquid.h:7223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7223) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70bef32bd911f750).

  <a id="reading-method-capi_70bef32bd911f750"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L28044)

  Получите выходные данные коррелятора синхронизатора после обнаружения frame

  **Форма вызова [`qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L28044):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_rxy(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-343)

  Источник: [liquid.h:7255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7255) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_423bbf2bbbd4cb67).

  <a id="reading-method-capi_423bbf2bbbd4cb67"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L28108)

  Получить длину исходной последовательности

  **Форма вызова [`qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L28108):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_seq_len(input__q)
  ```

  <a id="worked-capi_b8d7d3c32e0f6b9e"></a>
  **Пример на LMX · `qdsync_cccf_get_seq_len`**

  Сравним результат `qdsync_cccf_get_seq_len` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qdsync_cccf_get_seq_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [qdsync.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-331)

  Источник: [liquid.h:7249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7249) · [LMX adapter: audio.lm2:28101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28101) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8d7d3c32e0f6b9e).

  <a id="reading-method-capi_b8d7d3c32e0f6b9e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L28005)

  Получить pointer на исходную последовательность

  **Форма вызова [`qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L28005):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_sequence(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-337)

  Источник: [liquid.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7252) · [LMX adapter: audio.lm2:27998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27998) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:27998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27998)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1dfbf4fbe177359).

  <a id="reading-method-capi_b1dfbf4fbe177359"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L28051)

  Получить дробное offset синхронизации синхронизатора после обнаружения frame

  **Форма вызова [`qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L28051):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_tau(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-349)

  Источник: [liquid.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7258) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa15db59a97ffce5).

  <a id="reading-method-capi_aa15db59a97ffce5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L28058)

  Получить порог обнаружения

  **Форма вызова [`qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L28058):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_threshold(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-223)

  Источник: [liquid.h:7216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7216) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d6bab1f3d2e9a33b).

  <a id="reading-method-capi_d6bab1f3d2e9a33b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L28076)

  flag возврата, указывающий, обнаружена ли последовательность или нет.

  **Форма вызова [`qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L28076):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_is_detected(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-217)

  Источник: [liquid.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7213) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c2230f69cc49fde).

  <a id="reading-method-capi_9c2230f69cc49fde"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L28083)

  Возвращаемый flag, указывающий, активен ли синхронизатор.

  **Форма вызова [`qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L28083):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_is_open(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-325)

  Источник: [liquid.h:7246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7246) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f5a3c454e69ecb).

  <a id="reading-method-capi_f2f5a3c454e69ecb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28090)

  Вывести информацию об object синхронизатора на стандартный вывод

  **Форма вызова [`qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28090):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_print(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-209)

  Источник: [liquid.h:7210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7210) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f43d6e8ff03c640d).

  <a id="reading-method-capi_f43d6e8ff03c640d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28097)

  Сбросить внутренний buffer object синхронизатора

  **Форма вызова [`qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28097):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_reset(input__q)
  ```

  **Реализация C:** [qdsync.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-199)

  Источник: [liquid.h:7207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7207) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1201cb515c4fa5f5).

  <a id="reading-method-capi_1201cb515c4fa5f5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L17989)

  Установите размер buffer callback (количество символов, предоставляемых callback при каждом его вызове).

  **Форма вызова [`qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L17989):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_buf_len(input__q input__buf_len)
  ```

  **Реализация C:** [qdsync.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-262)

  Источник: [liquid.h:7237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7237) · [LMX adapter: audio.lm2:17980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17980) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17980)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d0bac9a3bfbac4d).

  <a id="reading-method-capi_7d0bac9a3bfbac4d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17945)

  Установить пользовательский method callback

  **Форма вызова [`qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17945):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_callback(input__q input__callback)
  ```

  **Реализация C:** [qdsync.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-247)

  Источник: [liquid.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7230) · [LMX adapter: audio.lm2:17936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17936) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17936)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_47f6141016fd22f0).

  <a id="reading-method-capi_47f6141016fd22f0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L17959)

  Установить пользовательское значение context

  **Форма вызова [`qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L17959):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_context(input__q input__context)
  ```

  **Реализация C:** [qdsync.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-254)

  Источник: [liquid.h:7234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7234) · [LMX adapter: audio.lm2:17950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17950) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17950)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ee3940cfbad0f1b).

  <a id="reading-method-capi_3ee3940cfbad0f1b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17918)

  Установить диапазон поиска offset несущей

  **Форма вызова [`qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17918):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_range(input__q input__dphi_max)
  ```

  **Реализация C:** [qdsync.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-241)

  Источник: [liquid.h:7226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7226) · [LMX adapter: audio.lm2:17909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17909) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17909)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0173283a895d9822).

  <a id="reading-method-capi_0173283a895d9822"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17931)

  Установить порог обнаружения

  **Форма вызова [`qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17931):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_threshold(input__q input__threshold)
  ```

  **Реализация C:** [qdsync.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=ru#line-229)

  Источник: [liquid.h:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7219) · [LMX adapter: audio.lm2:17922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17922) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7270) · [LMX adapter: audio.lm2:17922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17922)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62402598f98ef6af).

  <a id="reading-method-capi_62402598f98ef6af"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-channel"></a>
### Модель канала

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_frequency`, `_phase` | Сдвиг несущей в радианах на отсчёт и начальная фаза в радианах. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_sigma`, `_fd` | Параметры изменения затухания канала: стандартное отклонение и нормированная частота Doppler. |
| `_std`, `_tau` | Для изменяющегося multipath-канала: стандартное отклонение коэффициентов и нормированное время когерентности (0 < `_tau` < 1). |

- [`audio.dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L10639)

  Включить ухудшение offset несущей

  **Форма вызова [`channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L10639):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_carrier_offset(input__q input__frequency input__phase)
  ```

  **Реализация C:** [channel.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-160)

  Источник: [liquid.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1177) · [LMX adapter: audio.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10630) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10630)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2190b78f82b0496).

  <a id="reading-method-capi_f2190b78f82b0496"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L10695)

  Включить ухудшение многолучевого канала

  **Форма вызова [`channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L10695):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_multipath(input__q input__h input__h_len)
  ```

  **Реализация C:** [channel.proto.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-181)

  Источник: [liquid.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1185) · [LMX adapter: audio.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10685) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10685)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_988161c142581230).

  <a id="reading-method-capi_988161c142581230"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L10665)

  Включить медленно меняющееся ухудшение затенения

  **Форма вызова [`channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L10665):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_shadowing(input__q input__sigma input__fd)
  ```

  **Реализация C:** [channel.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-228)

  Источник: [liquid.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1193) · [LMX adapter: audio.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10656) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10656)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d0c29442434f9de).

  <a id="reading-method-capi_9d0c29442434f9de"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5742)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5742):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_copy(input__q)
  ```

  **Реализация C:** [channel.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-84)

  Источник: [liquid.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1160) · [LMX adapter: audio.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5736) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5736)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b886a1e9c09e3126).

  <a id="reading-method-capi_b886a1e9c09e3126"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27433)

  Создайте object канала с parameter по умолчанию.

  **Форма вызова [`channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27433):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_create()
  ```

  **Реализация C:** [channel.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-61)

  Источник: [liquid.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1157) · [LMX adapter: audio.lm2:27427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27427) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:27427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27427)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_337005c3888af451).

  <a id="reading-method-capi_337005c3888af451"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5752)

  Уничтожить object канала, освободив всю внутреннюю memory

  **Форма вызова [`channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5752):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_destroy(input__q)
  ```

  **Реализация C:** [channel.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-110)

  Источник: [liquid.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1163) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5746) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5746)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f162f45ea768aaf3).

  <a id="reading-method-capi_f162f45ea768aaf3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10680)

  Примените искажения канала к одной входной выборке

  **Форма вызова [`channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10680):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [channel.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-260)

  Источник: [liquid.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1201) · [LMX adapter: audio.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10670) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10670)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be6eaeb34ce1c5a8).

  <a id="reading-method-capi_be6eaeb34ce1c5a8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10712)

  Примените искажения канала к блоку выборок

  **Форма вызова [`channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10712):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [channel.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-305)

  Источник: [liquid.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1209) · [LMX adapter: audio.lm2:10700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10700) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:10700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_60900a55f0680b98).

  <a id="reading-method-capi_60900a55f0680b98"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5758)

  Вывести внутренние данные object канала на стандартный вывод

  **Форма вызова [`channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5758):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_print(input__q)
  ```

  **Реализация C:** [channel.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=ru#line-125)

  Источник: [liquid.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1166) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5746) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1219) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5746)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62772c12fb83d4e7).

  <a id="reading-method-capi_62772c12fb83d4e7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30318)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30318):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_copy(input__q)
  ```

  <a id="worked-capi_89a6bcdeba4e30c0"></a>
  **Пример на LMX · `tvmpch_cccf_copy`**

  Соберём входные данные для `tvmpch_cccf_copy` в одном описании метода.

  ```lm2
  ReadTvmpchCccfCopy:
      _q :audio.dsp\liquid_dsp\tvmpch_cccf
      return: audio.dsp\liquid_dsp\tvmpch_cccf
      run:
          return: audio.dsp\liquid_dsp\tvmpch_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `tvmpch_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tvmpch.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-86)

  Источник: [liquid.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1252) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30312) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89a6bcdeba4e30c0).

  <a id="reading-method-capi_89a6bcdeba4e30c0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24508)

  Создайте изменяющийся во времени object эмулятора многопутевого канала, задав количество коэффициентов, стандартное отклонение коэффициентов и время когерентности. Чем больше стандартное отклонение, тем драматичнее частотная характеристика канала. Чем короче время когерентности, тем быстрее эффект канала.

  **Форма вызова [`tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24508):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_create(input__n input__std input__tau)
  ```

  **Реализация C:** [tvmpch.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-49)

  Источник: [liquid.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1240) · [LMX adapter: audio.lm2:24497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24497) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:24497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24497)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe871e3700e63ea0).

  <a id="reading-method-capi_fe871e3700e63ea0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30328)

  Уничтожить object канала, освободив всю внутреннюю memory

  **Форма вызова [`tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30328):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_destroy(input__q)
  ```

  **Реализация C:** [tvmpch.proto.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-107)

  Источник: [liquid.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1255) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21ec7f6af842854f).

  <a id="reading-method-capi_21ec7f6af842854f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24232)

  Вычислить выходной образец

  **Форма вызова [`tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24232):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute(input__q input__y)
  ```

  **Реализация C:** [tvmpch.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-156)

  Источник: [liquid.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1270) · [LMX adapter: audio.lm2:24224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24224) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:24224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24224)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f20e4046871cad18).

  <a id="reading-method-capi_f20e4046871cad18"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24249)

  Примените искажения канала к блоку выборок

  **Форма вызова [`tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24249):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [tvmpch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-183)

  Источник: [liquid.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1284) · [LMX adapter: audio.lm2:24237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24237) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:24237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24237)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bccc9206e926b160).

  <a id="reading-method-capi_bccc9206e926b160"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L24219)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L24219):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute_one(input__q input__x input__y)
  ```

  **Реализация C:** [tvmpch.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-169)

  Источник: [liquid.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1276) · [LMX adapter: audio.lm2:24209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24209) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:24209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24209)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f22ee6ac517a5be).

  <a id="reading-method-capi_3f22ee6ac517a5be"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30334)

  Вывести внутренние данные object канала на стандартный вывод

  **Форма вызова [`tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30334):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_print(input__q)
  ```

  **Реализация C:** [tvmpch.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-123)

  Источник: [liquid.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1261) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b53f10b3b544bef7).

  <a id="reading-method-capi_b53f10b3b544bef7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L24204)

  Загрузить образец в эмулятор

  **Форма вызова [`tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L24204):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_push(input__q input__x)
  ```

  **Реализация C:** [tvmpch.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-139)

  Источник: [liquid.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1264) · [LMX adapter: audio.lm2:24196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24196) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:24196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24196)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1338cf98c8e9d126).

  <a id="reading-method-capi_1338cf98c8e9d126"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30340)

  Сброс состояния object канала, очистка внутренних buffer

  **Форма вызова [`tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30340):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_reset(input__q)
  ```

  **Реализация C:** [tvmpch.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=ru#line-116)

  Источник: [liquid.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1258) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30322)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22eaf685f3130ccd).

  <a id="reading-method-capi_22eaf685f3130ccd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-equalizer"></a>
### Адаптивные эквалайзеры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_w`, `_n` | Коэффициенты эквалайзера и их число; обучение обновляет коэффициенты состояния. |
| `_x`, `_y`, `_d`, `_d_hat` | Вход, результат фильтрации, желаемый учебный символ и оценённый символ. |
| `_k` | Отсчётов на символ при обработке обучающей последовательности. |
| `_mu`, `_lambda` | Шаг обучения LMS и коэффициент забывания RLS. |
| `_type`, `_k`, `_m`, `_beta`, `_dt`, `_mu` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |

- [`audio.dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6446)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6446):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_copy(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-182)

  Источник: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1483) · [LMX adapter: audio.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6440) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6440)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f501d0f28ce7c5d2).

  <a id="reading-method-capi_f501d0f28ce7c5d2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11444)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11444):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_copy_coefficients(input__q input__w)
  ```

  **Реализация C:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-286)

  Источник: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1510) · [LMX adapter: audio.lm2:11436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11436) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11436)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0bb6125a6237586c).

  <a id="reading-method-capi_0bb6125a6237586c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20987)

  Создайте LMS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20987):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create(input__h input__n)
  ```

  **Реализация C:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-54)

  Источник: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1446) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af5053002b6ff9a2).

  <a id="reading-method-capi_af5053002b6ff9a2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24327)

  Создайте LMS EQ , инициализированный с помощью фильтра нижних частот.

  **Форма вызова [`eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24327):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create_lowpass(input__n input__fc)
  ```

  **Реализация C:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1469) · [LMX adapter: audio.lm2:24319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24319) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:24319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24319)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a0cc9b8eedfc4de).

  <a id="reading-method-capi_0a0cc9b8eedfc4de"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15899)

  Создайте LMS EQ initialized с фильтром-прототипом Найквиста с квадратным корнем в качестве начального набора коэффициентов. Это полезно для приложений, где фильтр, согласованный с базовой линией, является хорошей отправной точкой, но где необходима коррекция для правильного устранения межсимвольных помех. Длина фильтра \(2 k m + 1\)

  **Форма вызова [`eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15899):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **Реализация C:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-94)

  Источник: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1452) · [LMX adapter: audio.lm2:15885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15885) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:15885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15885)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_446924f22dd7eff6).

  <a id="reading-method-capi_446924f22dd7eff6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6466)

  Уничтожить object эквалайзера, освободив всю внутреннюю memory

  **Форма вызова [`eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6466):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_destroy(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-208)

  Источник: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1486) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67eef4e5d11b92e2).

  <a id="reading-method-capi_67eef4e5d11b92e2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11466)

  Выполнить внутреннее скалярное произведение и вернуть результат

  **Форма вызова [`eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11466):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_execute(input__q input__y)
  ```

  **Реализация C:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-329)

  Источник: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1538) · [LMX adapter: audio.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11458) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11458)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_354649e3639e1986).

  <a id="reading-method-capi_354649e3639e1986"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11548)

  Выполните эквалайзер с блоком выборок с использованием алгоритма постоянного модуля, работающего со скоростью прореживания _k выборок.

  **Форма вызова [`eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11548):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **Реализация C:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-378)

  Источник: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1554) · [LMX adapter: audio.lm2:11533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11533) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11533)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_329803bbd68752d9).

  <a id="reading-method-capi_329803bbd68752d9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6456)

  Получить скорость обучения эквалайзера

  **Форма вызова [`eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6456):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_bw(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-246)

  Источник: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1495) · [LMX adapter: audio.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6450) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f881cd246a0e0f2).

  <a id="reading-method-capi_0f881cd246a0e0f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6488)

  Получить pointer на array коэффициентов

  **Форма вызова [`eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6488):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_coefficients(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-271)

  Источник: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1507) · [LMX adapter: audio.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6482) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6482)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_930b6202c7dee0f7).

  <a id="reading-method-capi_930b6202c7dee0f7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6498)

  Получить длину object эквалайзера (количество внутренних коэффициентов)

  **Форма вызова [`eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6498):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_length(input__q)
  ```

  <a id="worked-capi_c1e46b98bf73d443"></a>
  **Пример на LMX · `eqlms_cccf_get_length`**

  Сравним результат `eqlms_cccf_get_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\eqlms_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-265)

  Источник: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1504) · [LMX adapter: audio.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6492) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1e46b98bf73d443).

  <a id="reading-method-capi_c1e46b98bf73d443"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11454)

  **Форма вызова [`eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11454):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_weights(input__q input__w)
  ```

  **Реализация C:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-277)

  Источник: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11448)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f3f917aeca4bf47).

  <a id="reading-method-capi_6f3f917aeca4bf47"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6472)

  Распечатать внутреннее состояние эквалайзера

  **Форма вызова [`eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6472):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_print(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-239)

  Источник: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1492) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1d5268cb586b7d9).

  <a id="reading-method-capi_a1d5268cb586b7d9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11417)

  Поместите сэмпл во внутренний buffer эквалайзера.

  **Форма вызова [`eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11417):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_push(input__q input__x)
  ```

  **Реализация C:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-298)

  Источник: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1524) · [LMX adapter: audio.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11409) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d03aeb2c66f997d1).

  <a id="reading-method-capi_d03aeb2c66f997d1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11528)

  Поместите блок семплов во внутренний buffer object эквалайзера.

  **Форма вызова [`eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11528):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_push_block(input__q input__x input__n)
  ```

  **Реализация C:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-316)

  Источник: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1530) · [LMX adapter: audio.lm2:11518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11518) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11518)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d87f7a6e204841d).

  <a id="reading-method-capi_2d87f7a6e204841d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11514)

  Воссоздать LMS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11514):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-156)

  Источник: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1475) · [LMX adapter: audio.lm2:11504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11504) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b43b63c26da5800).

  <a id="reading-method-capi_3b43b63c26da5800"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6478)

  Сброс object эквалайзера, очистка внутреннего состояния

  **Форма вызова [`eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6478):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_reset(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-221)

  Источник: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1489) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c7a5860807d1a4).

  <a id="reading-method-capi_77c7a5860807d1a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11392)

  Установить скорость обучения эквалайзера

  **Форма вызова [`eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11392):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_set_bw(input__q input__lambda)
  ```

  **Реализация C:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-254)

  Источник: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1498) · [LMX adapter: audio.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11384) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6af1d4706904b293).

  <a id="reading-method-capi_6af1d4706904b293"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11431)

  Пройдите один цикл тренировки эквалайзера

  **Форма вызова [`eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11431):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_step(input__q input__d input__d_hat)
  ```

  **Реализация C:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-413)

  Источник: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1568) · [LMX adapter: audio.lm2:11422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11422) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11422)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5812188efaac50a7).

  <a id="reading-method-capi_5812188efaac50a7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11405)

  Шаг через один цикл тренировки эквалайзера (вслепую)

  **Форма вызова [`eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11405):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_step_blind(input__q input__d_hat)
  ```

  **Реализация C:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-465)

  Источник: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1576) · [LMX adapter: audio.lm2:11397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11397) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11397)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6360e11dcfa32f32).

  <a id="reading-method-capi_6360e11dcfa32f32"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11483)

  **Форма вызова [`eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11483):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **Реализация C:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-483)

  Источник: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1597) · [LMX adapter: audio.lm2:11471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11471)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4c216a6f231ffbca).

  <a id="reading-method-capi_4c216a6f231ffbca"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6509)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6509):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_copy(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-182)

  Источник: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1483) · [LMX adapter: audio.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6503) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6503)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c03dc2640d69bed6).

  <a id="reading-method-capi_c03dc2640d69bed6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11612)

  Копирование внутренних коэффициентов во внешний buffer

  **Форма вызова [`eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11612):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_copy_coefficients(input__q input__w)
  ```

  **Реализация C:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-286)

  Источник: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1510) · [LMX adapter: audio.lm2:11604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11604) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11604)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9cec3770a5b8dd71).

  <a id="reading-method-capi_9cec3770a5b8dd71"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19284)

  Создайте LMS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19284):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create(input__h input__n)
  ```

  **Реализация C:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-54)

  Источник: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1446) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19276) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19276)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3769134ed93f92a).

  <a id="reading-method-capi_d3769134ed93f92a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24339)

  Создайте LMS EQ , инициализированный с помощью фильтра нижних частот.

  **Форма вызова [`eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24339):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create_lowpass(input__n input__fc)
  ```

  **Реализация C:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-129)

  Источник: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1469) · [LMX adapter: audio.lm2:24331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24331) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:24331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24331)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_69d1b5ba8590a818).

  <a id="reading-method-capi_69d1b5ba8590a818"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15917)

  Создайте LMS EQ initialized с фильтром-прототипом Найквиста с квадратным корнем в качестве начального набора коэффициентов. Это полезно для приложений, где фильтр, согласованный с базовой линией, является хорошей отправной точкой, но где необходима коррекция для правильного устранения межсимвольных помех. Длина фильтра \(2 k m + 1\)

  **Форма вызова [`eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15917):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **Реализация C:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-94)

  Источник: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1452) · [LMX adapter: audio.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15903) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df082cb0be0c3097).

  <a id="reading-method-capi_df082cb0be0c3097"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6539)

  Уничтожить object эквалайзера, освободив всю внутреннюю memory

  **Форма вызова [`eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6539):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_destroy(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-208)

  Источник: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1486) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa6f89b69cd0bc7d).

  <a id="reading-method-capi_fa6f89b69cd0bc7d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11634)

  Выполнить внутреннее скалярное произведение и вернуть результат

  **Форма вызова [`eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11634):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-329)

  Источник: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1538) · [LMX adapter: audio.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11626) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11626)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74edfabcb0a4e956).

  <a id="reading-method-capi_74edfabcb0a4e956"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11715)

  Выполните эквалайзер с блоком выборок с использованием алгоритма постоянного модуля, работающего со скоростью прореживания _k выборок.

  **Форма вызова [`eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11715):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **Реализация C:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-378)

  Источник: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1554) · [LMX adapter: audio.lm2:11700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11700) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b09e44743da408f5).

  <a id="reading-method-capi_b09e44743da408f5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6529)

  Получить скорость обучения эквалайзера

  **Форма вызова [`eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6529):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_bw(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-246)

  Источник: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1495) · [LMX adapter: audio.lm2:6523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6523) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6523)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8041ed3ec34992ba).

  <a id="reading-method-capi_8041ed3ec34992ba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6519)

  Получить pointer на array коэффициентов

  **Форма вызова [`eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6519):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_coefficients(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-271)

  Источник: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1507) · [LMX adapter: audio.lm2:6513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6513) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6513)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b5de5d815aa3271).

  <a id="reading-method-capi_6b5de5d815aa3271"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6561)

  Получить длину object эквалайзера (количество внутренних коэффициентов)

  **Форма вызова [`eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6561):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_length(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-265)

  Источник: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1504) · [LMX adapter: audio.lm2:6555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6555) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6555)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75126d338d4b41fa).

  <a id="reading-method-capi_75126d338d4b41fa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11622)

  **Форма вызова [`eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11622):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_weights(input__q input__w)
  ```

  **Реализация C:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-277)

  Источник: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11616)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_286fd150f8045d4d).

  <a id="reading-method-capi_286fd150f8045d4d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6545)

  Распечатать внутреннее состояние эквалайзера

  **Форма вызова [`eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6545):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_print(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-239)

  Источник: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1492) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_480cc310dade619c).

  <a id="reading-method-capi_480cc310dade619c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11585)

  Поместите сэмпл во внутренний buffer эквалайзера.

  **Форма вызова [`eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11585):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-298)

  Источник: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1524) · [LMX adapter: audio.lm2:11577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11577) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3327822c2d21bb02).

  <a id="reading-method-capi_3327822c2d21bb02"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11695)

  Поместите блок семплов во внутренний buffer object эквалайзера.

  **Форма вызова [`eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11695):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_push_block(input__q input__x input__n)
  ```

  **Реализация C:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-316)

  Источник: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1530) · [LMX adapter: audio.lm2:11685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11685) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11685)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_617002db2bdc5626).

  <a id="reading-method-capi_617002db2bdc5626"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11681)

  Воссоздать LMS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11681):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-156)

  Источник: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1475) · [LMX adapter: audio.lm2:11671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11671) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11671)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74d2e8e8b252d728).

  <a id="reading-method-capi_74d2e8e8b252d728"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6551)

  Сброс object эквалайзера, очистка внутреннего состояния

  **Форма вызова [`eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6551):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_reset(input__q)
  ```

  **Реализация C:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-221)

  Источник: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1489) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71897b3e9ab1273a).

  <a id="reading-method-capi_71897b3e9ab1273a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11573)

  Установить скорость обучения эквалайзера

  **Форма вызова [`eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11573):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_set_bw(input__q input__lambda)
  ```

  **Реализация C:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-254)

  Источник: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1498) · [LMX adapter: audio.lm2:11565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11565) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11565)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc18cd10ffe93fd2).

  <a id="reading-method-capi_cc18cd10ffe93fd2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11599)

  Пройдите один цикл тренировки эквалайзера

  **Форма вызова [`eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11599):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_step(input__q input__d input__d_hat)
  ```

  **Реализация C:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-413)

  Источник: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1568) · [LMX adapter: audio.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11590) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11590)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a612cfd58c118f03).

  <a id="reading-method-capi_a612cfd58c118f03"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11561)

  Шаг через один цикл тренировки эквалайзера (вслепую)

  **Форма вызова [`eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11561):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_step_blind(input__q input__d_hat)
  ```

  **Реализация C:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-465)

  Источник: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1576) · [LMX adapter: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11553) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11553)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ad8e416c7e02b1d).

  <a id="reading-method-capi_6ad8e416c7e02b1d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11650)

  **Форма вызова [`eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11650):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **Реализация C:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=ru#line-483)

  Источник: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1596) · [LMX adapter: audio.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11639)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_42602e0e9b0b52a4).

  <a id="reading-method-capi_42602e0e9b0b52a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6572)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6572):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_copy(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-131)

  Источник: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1626) · [LMX adapter: audio.lm2:6566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6566) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:6566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4971111ccb24fdbe).

  <a id="reading-method-capi_4971111ccb24fdbe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20999)

  Создайте RLS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20999):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_create(input__h input__n)
  ```

  **Реализация C:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-55)

  Источник: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1612) · [LMX adapter: audio.lm2:20991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20991) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:20991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20991)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d65e0f1cd1b88713).

  <a id="reading-method-capi_d65e0f1cd1b88713"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6592)

  Уничтожить object эквалайзера, освободив всю внутреннюю memory

  **Форма вызова [`eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6592):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_destroy(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-160)

  Источник: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1629) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd000d87a6ee27ab).

  <a id="reading-method-capi_dd000d87a6ee27ab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11780)

  Выполнить внутреннее скалярное произведение и вернуть результат

  **Форма вызова [`eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11780):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_execute(input__q input__y)
  ```

  **Реализация C:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-247)

  Источник: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1652) · [LMX adapter: audio.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11772) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1d804eec48d383c).

  <a id="reading-method-capi_c1d804eec48d383c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6582)

  Получить скорость обучения эквалайзера

  **Форма вызова [`eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6582):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_get_bw(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-214)

  Источник: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1638) · [LMX adapter: audio.lm2:6576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6576) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:6576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_961147c0dda5f33a).

  <a id="reading-method-capi_961147c0dda5f33a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11768)

  Получить внутренние коэффициенты эквалайзера

  **Форма вызова [`eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11768):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_get_weights(input__q input__w)
  ```

  **Реализация C:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-329)

  Источник: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1663) · [LMX adapter: audio.lm2:11760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11760) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11760)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80be9f5459eb94b4).

  <a id="reading-method-capi_80be9f5459eb94b4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6598)

  Распечатать внутреннее состояние эквалайзера

  **Форма вызова [`eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6598):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_print(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-183)

  Источник: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1635) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0f5f58ae4cb5c62).

  <a id="reading-method-capi_b0f5f58ae4cb5c62"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11741)

  Поместите сэмпл во внутренний buffer эквалайзера.

  **Форма вызова [`eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11741):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_push(input__q input__x)
  ```

  **Реализация C:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-236)

  Источник: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1647) · [LMX adapter: audio.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11733) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11733)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc7f6956362af21a).

  <a id="reading-method-capi_cc7f6956362af21a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11812)

  Воссоздать EQ, инициализированный с внешними коэффициентами.

  **Форма вызова [`eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11812):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-105)

  Источник: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1618) · [LMX adapter: audio.lm2:11802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11802) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d3ed6fd1fe018b1).

  <a id="reading-method-capi_6d3ed6fd1fe018b1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6604)

  Сброс object эквалайзера, очистка внутреннего состояния

  **Форма вызова [`eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6604):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_reset(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-191)

  Источник: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1632) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8a2b22703ea8824).

  <a id="reading-method-capi_f8a2b22703ea8824"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11728)

  Установить скорость обучения эквалайзера

  **Форма вызова [`eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11728):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_set_bw(input__q input__mu)
  ```

  **Реализация C:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-222)

  Источник: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1641) · [LMX adapter: audio.lm2:11720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11720) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11720)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70f652686adc6da2).

  <a id="reading-method-capi_70f652686adc6da2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11755)

  Пройдите один цикл тренировки эквалайзера

  **Форма вызова [`eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11755):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_step(input__q input__d input__d_hat)
  ```

  **Реализация C:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-262)

  Источник: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1657) · [LMX adapter: audio.lm2:11746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11746) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11746)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_386f730c8809f923).

  <a id="reading-method-capi_386f730c8809f923"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11797)

  Обучите object эквалайзера на группе семплов

  **Форма вызова [`eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11797):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **Реализация C:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-345)

  Источник: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1669) · [LMX adapter: audio.lm2:11785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11785) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1682) · [LMX adapter: audio.lm2:11785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11785)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02e7313ab1671ab3).

  <a id="reading-method-capi_02e7313ab1671ab3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6615)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6615):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_copy(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-131)

  Источник: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1626) · [LMX adapter: audio.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6609) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6609)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_19bb26f5cf77495c).

  <a id="reading-method-capi_19bb26f5cf77495c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19296)

  Создайте RLS EQ , инициализированный внешними коэффициентами.

  **Форма вызова [`eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19296):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_create(input__h input__n)
  ```

  **Реализация C:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-55)

  Источник: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1612) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19288) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19288)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_79415f0aa264534d).

  <a id="reading-method-capi_79415f0aa264534d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6635)

  Уничтожить object эквалайзера, освободив всю внутреннюю memory

  **Форма вызова [`eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6635):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_destroy(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-160)

  Источник: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1629) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_819cce0f8e6d47ce).

  <a id="reading-method-capi_819cce0f8e6d47ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11876)

  Выполнить внутреннее скалярное произведение и вернуть результат

  **Форма вызова [`eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11876):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-247)

  Источник: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1652) · [LMX adapter: audio.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11868) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2ae5da8bc761748).

  <a id="reading-method-capi_a2ae5da8bc761748"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6625)

  Получить скорость обучения эквалайзера

  **Форма вызова [`eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6625):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_get_bw(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-214)

  Источник: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1638) · [LMX adapter: audio.lm2:6619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6619) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:6619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6619)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b61e517c2bec2be8).

  <a id="reading-method-capi_b61e517c2bec2be8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11864)

  Получить внутренние коэффициенты эквалайзера

  **Форма вызова [`eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11864):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_get_weights(input__q input__w)
  ```

  **Реализация C:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-329)

  Источник: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1663) · [LMX adapter: audio.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11856) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_995146e29544380d).

  <a id="reading-method-capi_995146e29544380d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6641)

  Распечатать внутреннее состояние эквалайзера

  **Форма вызова [`eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6641):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_print(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-183)

  Источник: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1635) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d00bac2af0818e21).

  <a id="reading-method-capi_d00bac2af0818e21"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11837)

  Поместите сэмпл во внутренний buffer эквалайзера.

  **Форма вызова [`eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11837):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-236)

  Источник: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1647) · [LMX adapter: audio.lm2:11829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11829) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11829)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14e730e4d1c4020e).

  <a id="reading-method-capi_14e730e4d1c4020e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11908)

  Воссоздать EQ, инициализированный с внешними коэффициентами.

  **Форма вызова [`eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11908):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_recreate(input__q input__h input__n)
  ```

  **Реализация C:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-105)

  Источник: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1618) · [LMX adapter: audio.lm2:11898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11898) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7f769670288b0c8).

  <a id="reading-method-capi_d7f769670288b0c8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6647)

  Сброс object эквалайзера, очистка внутреннего состояния

  **Форма вызова [`eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6647):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_reset(input__q)
  ```

  **Реализация C:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-191)

  Источник: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1632) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6629)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1d9a1d305a9da943).

  <a id="reading-method-capi_1d9a1d305a9da943"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11825)

  Установить скорость обучения эквалайзера

  **Форма вызова [`eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11825):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_set_bw(input__q input__mu)
  ```

  **Реализация C:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-222)

  Источник: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1641) · [LMX adapter: audio.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11817) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12b657db7cd2ea65).

  <a id="reading-method-capi_12b657db7cd2ea65"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11851)

  Пройдите один цикл тренировки эквалайзера

  **Форма вызова [`eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11851):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_step(input__q input__d input__d_hat)
  ```

  **Реализация C:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-262)

  Источник: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1657) · [LMX adapter: audio.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11842) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_42b9b7dbac6011e8).

  <a id="reading-method-capi_42b9b7dbac6011e8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11893)

  Обучите object эквалайзера на группе семплов

  **Форма вызова [`eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11893):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **Реализация C:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=ru#line-345)

  Источник: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1669) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11881) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1681) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11881)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f894de95f9f69f4d).

  <a id="reading-method-capi_f894de95f9f69f4d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и шаг pilot-символов. |
| `_payload`, `_frame` | Полезные символы и кадр с pilot; генератор вставляет pilot, синхронизатор восстанавливает полезные символы. |

- [`audio.dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L31183)

  пилот-генератор/синхронизатор для восстановления packet

  **Форма вызова [`qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L31183):**

  ```lm2
  audio.dsp\liquid_dsp\qpilot_num_pilots(input__payload_len input__pilot_spacing)
  ```

  <a id="worked-capi_a10607e0bdf2f85c"></a>
  **Пример на LMX · `qpilot_num_pilots`**

  Добавим к пакету из 64 символов опорные сигналы с интервалом 8.

  ```lm2
  uint:
      payload := 64
      spacing := 8
      pilots := audio.dsp\liquid_dsp\qpilot_num_pilots(payload spacing)
      total := payload + pilots
  ```

  Размер полного кадра учитывает и данные, и опорные символы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить количество пилотов в frame

  получить количество пилотов в frame

  </details>

  **Реализация C:** [qpilotgen.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-34)

  Источник: [qpilotgen.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-33) · [liquid.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5955) · [LMX adapter: audio.lm2:31167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31167)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a10607e0bdf2f85c).

  <a id="reading-method-capi_a10607e0bdf2f85c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L28237)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L28237):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_copy(input__q)
  ```

  **Реализация C:** [qpilotgen.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-121)

  Источник: [qpilotgen.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-120) · [liquid.h:5981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5981) · [LMX adapter: audio.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28231)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fefb8f68bcdf842).

  <a id="reading-method-capi_9fefb8f68bcdf842"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L31195)

  Создать object кодировщика packet

  **Форма вызова [`qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L31195):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать кодировщик packet

  </details>

  **Реализация C:** [qpilotgen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-60)

  Источник: [qpilotgen.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-59) · [liquid.h:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5972) · [LMX adapter: audio.lm2:31187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31187)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14ca1b0a873ea700).

  <a id="reading-method-capi_14ca1b0a873ea700"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28247)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28247):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_destroy(input__q)
  ```

  **Реализация C:** [qpilotgen.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-131)

  Источник: [liquid.h:5984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5984) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241) · [liquid.h:5985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5985) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3864201695c2b91c).

  <a id="reading-method-capi_3864201695c2b91c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L18149)

  Вставьте пилотные символы во входную последовательность

  **Форма вызова [`qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L18149):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_execute(input__q input__payload input__frame)
  ```

  **Реализация C:** [qpilotgen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-159)

  Источник: [liquid.h:5996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5996) · [LMX adapter: audio.lm2:18140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18140) · [liquid.h:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6000) · [LMX adapter: audio.lm2:18140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18140)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_26b5a663d8de8961).

  <a id="reading-method-capi_26b5a663d8de8961"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L28253)

  Распечатать генератор packet на стандартный вывод

  **Форма вызова [`qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L28253):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_print(input__q)
  ```

  **Реализация C:** [qpilotgen.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-143)

  Источник: [liquid.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5990) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241) · [liquid.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5991) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24fb32d15ad93cde).

  <a id="reading-method-capi_24fb32d15ad93cde"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18164)

  Воссоздать object кодировщика packet.

  **Форма вызова [`qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18164):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать кодировщик packet

  </details>

  **Реализация C:** [qpilotgen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-106)

  Источник: [qpilotgen.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-105) · [liquid.h:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5976) · [LMX adapter: audio.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24c8820539cf7679).

  <a id="reading-method-capi_24c8820539cf7679"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L28259)

  Сбросить генератор packet в исходное состояние

  **Форма вызова [`qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L28259):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_reset(input__q)
  ```

  **Реализация C:** [qpilotgen.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=ru#line-138)

  Источник: [liquid.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5987) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241) · [liquid.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5988) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28241)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3557e0dd01abfdf3).

  <a id="reading-method-capi_3557e0dd01abfdf3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L28280)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L28280):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_copy(input__q)
  ```

  **Реализация C:** [qpilotsync.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-121)

  Источник: [qpilotsync.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-120) · [liquid.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6017) · [LMX adapter: audio.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2228b7fb965f03f7).

  <a id="reading-method-capi_2228b7fb965f03f7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L31207)

  Создать синхронизатор packet

  **Форма вызова [`qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L31207):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать кодировщик packet

  </details>

  **Реализация C:** [qpilotsync.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-55)

  Источник: [qpilotsync.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-54) · [liquid.h:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6008) · [LMX adapter: audio.lm2:31199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81549f1e3872716e).

  <a id="reading-method-capi_81549f1e3872716e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28318)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28318):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_destroy(input__q)
  ```

  **Реализация C:** [qpilotsync.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-131)

  Источник: [liquid.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6020) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312) · [liquid.h:6021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6021) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e215fe1580c62a70).

  <a id="reading-method-capi_e215fe1580c62a70"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L18178)

  Восстановить символы frame из полученного frame

  **Форма вызова [`qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L18178):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_execute(input__q input__frame input__payload)
  ```

  **Реализация C:** [qpilotsync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-176)

  Источник: [liquid.h:6032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6032) · [LMX adapter: audio.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18169) · [liquid.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6036) · [LMX adapter: audio.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18169)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a657aa47a9fa7182).

  <a id="reading-method-capi_a657aa47a9fa7182"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28290)

  Получить оценку offset несущей частоты [радианы/выборка]

  **Форма вызова [`qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28290):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_dphi(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить оценки

  </details>

  **Реализация C:** [qpilotsync.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-293)

  Источник: [qpilotsync.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-292) · [liquid.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bfeea50a6807e336).

  <a id="reading-method-capi_bfeea50a6807e336"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L28296)

  получить оценку величины вектора ошибки [dB]

  **Форма вызова [`qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L28296):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_evm(input__q)
  ```

  **Реализация C:** [qpilotsync.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-308)

  Источник: [liquid.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6049) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284) · [liquid.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6050) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a71352b8ed358aa5).

  <a id="reading-method-capi_a71352b8ed358aa5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L28302)

  получить оценку усиления сигнала (линейную)

  **Форма вызова [`qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L28302):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_gain(input__q)
  ```

  **Реализация C:** [qpilotsync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-303)

  Источник: [liquid.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6046) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284) · [liquid.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6047) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76f6bd2c8e2ff9e8).

  <a id="reading-method-capi_76f6bd2c8e2ff9e8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28308)

  Получить оценку offset фазы несущей [радианы]

  **Форма вызова [`qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28308):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_phi(input__q)
  ```

  **Реализация C:** [qpilotsync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-298)

  Источник: [liquid.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6043) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284) · [liquid.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6044) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28284)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f92bb3f426db2998).

  <a id="reading-method-capi_f92bb3f426db2998"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L28324)

  Распечатать генератор packet на стандартный вывод

  **Форма вызова [`qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L28324):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_print(input__q)
  ```

  **Реализация C:** [qpilotsync.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-160)

  Источник: [liquid.h:6026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6026) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312) · [liquid.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6027) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af66e62077e21e08).

  <a id="reading-method-capi_af66e62077e21e08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18193)

  Воссоздать синхронизатор packet

  **Форма вызова [`qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18193):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать кодировщик packet

  </details>

  **Реализация C:** [qpilotsync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-106)

  Источник: [qpilotsync.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-105) · [liquid.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6012) · [LMX adapter: audio.lm2:18183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18183)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_95d25b7c07bcd435).

  <a id="reading-method-capi_95d25b7c07bcd435"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L28330)

  Сбросьте синхронизатор packet в исходное состояние

  **Форма вызова [`qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L28330):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_reset(input__q)
  ```

  **Реализация C:** [qpilotsync.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=ru#line-146)

  Источник: [liquid.h:6023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6023) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312) · [liquid.h:6024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-6024) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28312)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71973c890bb372a1).

  <a id="reading-method-capi_71973c890bb372a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-symsync"></a>
### Время символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_k_out`, `_M` | Входных/выходных отсчётов на символ и число фаз банка синхронизации. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_nx`, `_y`, `_ny` | Входной блок из `_nx` отсчётов, выходной буфер и место для фактического числа выходных отсчётов. |
| `_bt`, `_rate`, `_del` | Полоса контура, отношение частот и поправка временного положения символа. |
| `_type`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |

- [`audio.dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29983)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29983):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_copy(input__q)
  ```

  **Реализация C:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-252)

  Источник: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5487) · [LMX adapter: audio.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29976) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5fd6328507ee31fd).

  <a id="reading-method-capi_5fd6328507ee31fd"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26173)

  Создайте object синхронизатора из внешних коэффициентов

  **Форма вызова [`symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26173):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create(input__k input__M input__h input__h_len)
  ```

  **Реализация C:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-101)

  Источник: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5454) · [LMX adapter: audio.lm2:26162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26162) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:26162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0df90e2ec458f80).

  <a id="reading-method-capi_f0df90e2ec458f80"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26033)

  Создайте symsync с помощью интерполятора фильтра Кайзера. Это полезно, когда к входному сигналу уже применен согласованный фильтр.

  **Форма вызова [`symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26033):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **Реализация C:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-214)

  Источник: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5476) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26021) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bc426ede09d44997).

  <a id="reading-method-capi_bc426ede09d44997"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16055)

  Создайте синхронизатор символов Найквиста с квадратным корнем из прототипа

  **Форма вызова [`symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16055):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **Реализация C:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-175)

  Источник: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5464) · [LMX adapter: audio.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16042) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04aceeb1f5c79230).

  <a id="reading-method-capi_04aceeb1f5c79230"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30019)

  Уничтожить object symsync, освободив всю внутреннюю memory.

  **Форма вызова [`symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30019):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_destroy(input__q)
  ```

  **Реализация C:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-274)

  Источник: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5490) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1c9c2ffa940577eb).

  <a id="reading-method-capi_1c9c2ffa940577eb"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23863)

  Выполнить синхронизатор в array входных данных

  **Форма вызова [`symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23863):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-429)

  Источник: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5536) · [LMX adapter: audio.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23849) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a915c8e9e96f516c).

  <a id="reading-method-capi_a915c8e9e96f516c"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L29994)

  Получить размер внутреннего дельта-шага синхронизатора

  **Форма вызова [`symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L29994):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_del(input__q)
  ```

  **Реализация C:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-409)

  Источник: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5530) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f5b816d9dd9bb61).

  <a id="reading-method-capi_4f5b816d9dd9bb61"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30001)

  Получить внутреннюю частоту передискретизации синхронизатора

  **Форма вызова [`symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30001):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_rate(input__q)
  ```

  <a id="worked-capi_d277b765b94fd27b"></a>
  **Пример на LMX · `symsync_crcf_get_rate`**

  Измерим отклонение результата `symsync_crcf_get_rate` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\symsync_crcf_get_rate(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-394)

  Источник: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5524) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d277b765b94fd27b).

  <a id="reading-method-capi_d277b765b94fd27b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30008)

  Возвратите мгновенную оценку offset дробного времени

  **Форма вызова [`symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30008):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_tau(input__q)
  ```

  **Реализация C:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-388)

  Источник: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5521) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a496f7b8460380b).

  <a id="reading-method-capi_4a496f7b8460380b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30027)

  Проверьте состояние lock контурного управления синхронизатора символов, возвращая 1, если object заблокирован, и 0, если разблокирован.

  **Форма вызова [`symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30027):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_is_locked(input__q)
  ```

  **Реализация C:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-332)

  Источник: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5505) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0846bd16cf44146).

  <a id="reading-method-capi_c0846bd16cf44146"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30034)

  lock управления контуром синхронизатора символов

  **Форма вызова [`symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30034):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_lock(input__q)
  ```

  **Реализация C:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-318)

  Источник: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5499) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd4cf0da7c633dec).

  <a id="reading-method-capi_fd4cf0da7c633dec"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30041)

  Распечатать parameter object symsync на стандартный вывод

  **Форма вызова [`symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30041):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_print(input__q)
  ```

  **Реализация C:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-289)

  Источник: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5493) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17dd0dd29a308893).

  <a id="reading-method-capi_17dd0dd29a308893"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30048)

  Сбросить внутреннее состояние symsync

  **Форма вызова [`symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30048):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_reset(input__q)
  ```

  **Реализация C:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-297)

  Источник: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5496) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e920f615ce2e466).

  <a id="reading-method-capi_6e920f615ce2e466"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23831)

  Установить размер шага внутренней разницы синхронизатора

  **Форма вызова [`symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23831):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_del(input__q input__del)
  ```

  **Реализация C:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-415)

  Источник: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5533) · [LMX adapter: audio.lm2:23822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23822) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:23822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23822)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_725d2ed2417b0e33).

  <a id="reading-method-capi_725d2ed2417b0e33"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23818)

  Установите полосу пропускания контурного фильтра

  **Форма вызова [`symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23818):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_lf_bw(input__q input__bt)
  ```

  **Реализация C:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-358)

  Источник: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5515) · [LMX adapter: audio.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23810) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0cf4221e684a0f5).

  <a id="reading-method-capi_b0cf4221e684a0f5"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23876)

  Установите выходную скорость синхронизатора (выборок/символ)

  **Форма вызова [`symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23876):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_output_rate(input__q input__k_out)
  ```

  **Реализация C:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-340)

  Источник: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5509) · [LMX adapter: audio.lm2:23868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23868) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:23868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac9df4d120f1253f).

  <a id="reading-method-capi_ac9df4d120f1253f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23844)

  Установить внутреннюю частоту передискретизации синхронизатора

  **Форма вызова [`symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23844):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-400)

  Источник: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5527) · [LMX adapter: audio.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23835) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_643e4c482219b823).

  <a id="reading-method-capi_643e4c482219b823"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30055)

  Разблокируйте управление циклом синхронизатора символов

  **Форма вызова [`symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30055):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_unlock(input__q)
  ```

  **Реализация C:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-325)

  Источник: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5502) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3bfc2e3d4af6cc2).

  <a id="reading-method-capi_c3bfc2e3d4af6cc2"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30067)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30067):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_copy(input__q)
  ```

  **Реализация C:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-252)

  Источник: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5487) · [LMX adapter: audio.lm2:30060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30060) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30060)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9da5046ebf1744a).

  <a id="reading-method-capi_e9da5046ebf1744a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26188)

  Создайте object синхронизатора из внешних коэффициентов

  **Форма вызова [`symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26188):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create(input__k input__M input__h input__h_len)
  ```

  **Реализация C:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-101)

  Источник: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5454) · [LMX adapter: audio.lm2:26177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26177) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:26177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26177)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d379217572531598).

  <a id="reading-method-capi_d379217572531598"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26049)

  Создайте symsync с помощью интерполятора фильтра Кайзера. Это полезно, когда к входному сигналу уже применен согласованный фильтр.

  **Форма вызова [`symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26049):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **Реализация C:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-214)

  Источник: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5476) · [LMX adapter: audio.lm2:26037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26037) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:26037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26037)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13759400bdb6d1dc).

  <a id="reading-method-capi_13759400bdb6d1dc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16072)

  Создайте синхронизатор символов Найквиста с квадратным корнем из прототипа

  **Форма вызова [`symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16072):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **Реализация C:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-175)

  Источник: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5464) · [LMX adapter: audio.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16059) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16059)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cea63d6dc62e00a).

  <a id="reading-method-capi_2cea63d6dc62e00a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30103)

  Уничтожить object symsync, освободив всю внутреннюю memory.

  **Форма вызова [`symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30103):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_destroy(input__q)
  ```

  **Реализация C:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-274)

  Источник: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5490) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa86f3d0b7b20206).

  <a id="reading-method-capi_aa86f3d0b7b20206"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23934)

  Выполнить синхронизатор в array входных данных

  **Форма вызова [`symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23934):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-429)

  Источник: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5536) · [LMX adapter: audio.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23920) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23920)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cff88f9637eea4d).

  <a id="reading-method-capi_7cff88f9637eea4d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L30078)

  Получить размер внутреннего дельта-шага синхронизатора

  **Форма вызова [`symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L30078):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_del(input__q)
  ```

  **Реализация C:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-409)

  Источник: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5530) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0e5fd411f0cbb0e).

  <a id="reading-method-capi_f0e5fd411f0cbb0e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30085)

  Получить внутреннюю частоту передискретизации синхронизатора

  **Форма вызова [`symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30085):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_rate(input__q)
  ```

  **Реализация C:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-394)

  Источник: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5524) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e26323ca1c52e97b).

  <a id="reading-method-capi_e26323ca1c52e97b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30092)

  Возвратите мгновенную оценку offset дробного времени

  **Форма вызова [`symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30092):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_tau(input__q)
  ```

  **Реализация C:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-388)

  Источник: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5521) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_029c58a2ab4063cb).

  <a id="reading-method-capi_029c58a2ab4063cb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30111)

  Проверьте состояние lock контурного управления синхронизатора символов, возвращая 1, если object заблокирован, и 0, если разблокирован.

  **Форма вызова [`symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30111):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_is_locked(input__q)
  ```

  **Реализация C:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-332)

  Источник: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5505) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ce4bb49de10eb2d).

  <a id="reading-method-capi_0ce4bb49de10eb2d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30118)

  lock управления контуром синхронизатора символов

  **Форма вызова [`symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30118):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_lock(input__q)
  ```

  **Реализация C:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-318)

  Источник: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5499) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0527c5bbbf301f92).

  <a id="reading-method-capi_0527c5bbbf301f92"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30125)

  Распечатать parameter object symsync на стандартный вывод

  **Форма вызова [`symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30125):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_print(input__q)
  ```

  **Реализация C:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-289)

  Источник: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5493) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_093a7be7cc1c06fe).

  <a id="reading-method-capi_093a7be7cc1c06fe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30132)

  Сбросить внутреннее состояние symsync

  **Форма вызова [`symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30132):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_reset(input__q)
  ```

  **Реализация C:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-297)

  Источник: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5496) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c728062f1862426d).

  <a id="reading-method-capi_c728062f1862426d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23902)

  Установить размер шага внутренней разницы синхронизатора

  **Форма вызова [`symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23902):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_del(input__q input__del)
  ```

  **Реализация C:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-415)

  Источник: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5533) · [LMX adapter: audio.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23893) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23893)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72a4344ee8c98729).

  <a id="reading-method-capi_72a4344ee8c98729"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23889)

  Установите полосу пропускания контурного фильтра

  **Форма вызова [`symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23889):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_lf_bw(input__q input__bt)
  ```

  **Реализация C:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-358)

  Источник: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5515) · [LMX adapter: audio.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23881) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23881)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3932aa71c7d996b8).

  <a id="reading-method-capi_3932aa71c7d996b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23947)

  Установите выходную скорость синхронизатора (выборок/символ)

  **Форма вызова [`symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23947):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_output_rate(input__q input__k_out)
  ```

  **Реализация C:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-340)

  Источник: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5509) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23939) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23939)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14616d772e837ff8).

  <a id="reading-method-capi_14616d772e837ff8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23915)

  Установить внутреннюю частоту передискретизации синхронизатора

  **Форма вызова [`symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23915):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_rate(input__q input__rate)
  ```

  **Реализация C:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-400)

  Источник: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5527) · [LMX adapter: audio.lm2:23906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23906) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:23906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23906)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d15905b96cc6e856).

  <a id="reading-method-capi_d15905b96cc6e856"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30139)

  Разблокируйте управление циклом синхронизатора символов

  **Форма вызова [`symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30139):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_unlock(input__q)
  ```

  **Реализация C:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=ru#line-325)

  Источник: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5502) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55bd595eb52eaa11).

  <a id="reading-method-capi_55bd595eb52eaa11"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-symtrack"></a>
### Отслеживание символов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ftype`, `_k`, `_m`, `_beta` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_ms` | Схема модуляции для слежения за символами. |
| `_x`, `_nx`, `_y`, `_ny` | Входной сигнал, его длина, выходные символы и фактическое число выходов. |
| `_dphi`, `_phi`, `_bw` | Оценки частотной/фазовой ошибки и полоса контура слежения. |

- [`audio.dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L23972)

  Отрегулируйте внутренний NCO по запрошенной частоте.

  **Форма вызова [`symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L23972):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_adjust_frequency(input__q input__dphi)
  ```

  **Реализация C:** [symtrack.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-292)

  Источник: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7743) · [LMX adapter: audio.lm2:23964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23964) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:23964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23964)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51e988408dfa49cd).

  <a id="reading-method-capi_51e988408dfa49cd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L23984)

  Отрегулируйте внутренний NCO по запрошенной фазе.

  **Форма вызова [`symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L23984):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_adjust_phase(input__q input__phi)
  ```

  **Реализация C:** [symtrack.proto.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-299)

  Источник: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7749) · [LMX adapter: audio.lm2:23976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23976) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:23976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9344a52da7aeac5).

  <a id="reading-method-capi_d9344a52da7aeac5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16003)

  Создайте object symtrack, указав parameter для работы.

  **Форма вызова [`symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16003):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_create(input__ftype input__k input__m input__beta input__ms)
  ```

  **Реализация C:** [symtrack.proto.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-88)

  Источник: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7683) · [LMX adapter: audio.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15990) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15990)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d58af8489784f09a).

  <a id="reading-method-capi_d58af8489784f09a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438)

  **Форма вызова `symtrack_cccf_create_default`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [symtrack.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-144)

  Источник: [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [Описание LMX: acoustic_liquid_dsp.lmx:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2744)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b7992053410e7438).

  <a id="reading-method-capi_b7992053410e7438"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30169)

  Уничтожить object symtrack, освободив всю внутреннюю memory.

  **Форма вызова [`symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30169):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_destroy(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-155)

  Источник: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7704) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_210edc8f91629e7e).

  <a id="reading-method-capi_210edc8f91629e7e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24014)

  Выполнить синхронизатор на одной входной выборке

  **Форма вызова [`symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24014):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_execute(input__q input__x input__y input__ny)
  ```

  **Реализация C:** [symtrack.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-331)

  Источник: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7764) · [LMX adapter: audio.lm2:24002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24002) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:24002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24002)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18b5f9f9e3fdf486).

  <a id="reading-method-capi_18b5f9f9e3fdf486"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24033)

  выполнить синхронизатор для array входных данных

  **Форма вызова [`symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24033):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **Реализация C:** [symtrack.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-409)

  Источник: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7774) · [LMX adapter: audio.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24019) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24019)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_537aa08235911273).

  <a id="reading-method-capi_537aa08235911273"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L30151)

  Получить внутреннюю пропускную способность Symtrack

  **Форма вызова [`symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L30151):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_30f0ce05a599554a"></a>
  **Пример на LMX · `symtrack_cccf_get_bandwidth`**

  Измерим отклонение результата `symtrack_cccf_get_bandwidth` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\symtrack_cccf_get_bandwidth(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [symtrack.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-286)

  Источник: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7734) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30144) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30144)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f0ce05a599554a).

  <a id="reading-method-capi_30f0ce05a599554a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L30158)

  Получите коэффициент избыточной пропускной способности фильтра Symtrack

  **Форма вызова [`symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L30158):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_beta(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-228)

  Источник: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7722) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30144) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30144)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54eee20d4aeb28bd).

  <a id="reading-method-capi_54eee20d4aeb28bd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L30176)

  Получить type фильтра symtrack

  **Форма вызова [`symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L30176):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_ftype(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-210)

  Источник: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7713) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb4d0e625ac7cd54).

  <a id="reading-method-capi_cb4d0e625ac7cd54"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L30229)

  Получите образцы симтрека для каждого символа

  **Форма вызова [`symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L30229):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_k(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-216)

  Источник: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7716) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30222) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c2734fc9d6bf3c6).

  <a id="reading-method-capi_2c2734fc9d6bf3c6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L30236)

  Получить полудлину фильтра symtrack [символы]

  **Форма вызова [`symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L30236):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_m(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-222)

  Источник: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7719) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30222) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30222)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaac7b157095ed4c).

  <a id="reading-method-capi_eaac7b157095ed4c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30183)

  Получить схему модуляции symtrack

  **Форма вызова [`symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30183):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_modscheme(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-234)

  Источник: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7725) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86ed11983e9a95f2).

  <a id="reading-method-capi_86ed11983e9a95f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30190)

  Распечатать parameter object symtrack

  **Форма вызова [`symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30190):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_print(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-170)

  Источник: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7707) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5e25144eab215c52).

  <a id="reading-method-capi_5e25144eab215c52"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30197)

  Сброс внутреннего состояния Symtrack

  **Форма вызова [`symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30197):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_reset(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-194)

  Источник: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7710) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e84ea6524921331).

  <a id="reading-method-capi_6e84ea6524921331"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L23960)

  Установить внутреннюю пропускную способность Symtrack

  **Форма вызова [`symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L23960):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_bandwidth(input__q input__bw)
  ```

  **Реализация C:** [symtrack.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-256)

  Источник: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7737) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23952) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23952)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_239d926b047aecdf).

  <a id="reading-method-capi_239d926b047aecdf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L30204)

  Установите стратегию выравнивания symtrack на постоянный модуль (по умолчанию)

  **Форма вызова [`symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L30204):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_cm(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-306)

  Источник: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7755) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b308517de9d115ab).

  <a id="reading-method-capi_b308517de9d115ab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L30211)

  Установите стратегию выравнивания Symtrack в соответствии с решением.

  **Форма вызова [`symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L30211):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_dd(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-313)

  Источник: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7758) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f454fc2eda98aaf).

  <a id="reading-method-capi_8f454fc2eda98aaf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L30218)

  Отключить эквализацию Symtrack

  **Форма вызова [`symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L30218):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_off(input__q)
  ```

  **Реализация C:** [symtrack.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-320)

  Источник: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7761) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30162)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d016bce7e8bf763).

  <a id="reading-method-capi_6d016bce7e8bf763"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L23997)

  Установить схему модуляции symtrack

  **Форма вызова [`symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L23997):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_modscheme(input__q input__ms)
  ```

  **Реализация C:** [symtrack.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=ru#line-240)

  Источник: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7728) · [LMX adapter: audio.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23989) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7792) · [LMX adapter: audio.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c235ae11dd7bdf6).

  <a id="reading-method-capi_9c235ae11dd7bdf6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb)

  Отрегулируйте внутренний NCO по запрошенной частоте.

  **Форма вызова `symtrack_rrrf_adjust_frequency`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7743) · [Описание LMX: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2761) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_013eedb0f79a86bb).

  <a id="reading-method-capi_013eedb0f79a86bb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738)

  Отрегулируйте внутренний NCO по запрошенной фазе.

  **Форма вызова `symtrack_rrrf_adjust_phase`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7749) · [Описание LMX: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2762) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c540e890fb3a738).

  <a id="reading-method-capi_2c540e890fb3a738"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c)

  Создайте object symtrack, указав parameter для работы.

  **Форма вызова `symtrack_rrrf_create`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7683) · [Описание LMX: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2763) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2763)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1b5ec780ece677c).

  <a id="reading-method-capi_b1b5ec780ece677c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2)

  **Форма вызова `symtrack_rrrf_create_default`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке; Объявление f() в C99 не задаёт требования к argument

  Источник: [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2764)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f190add9301b3fa2).

  <a id="reading-method-capi_f190add9301b3fa2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e)

  Уничтожить object symtrack, освободив всю внутреннюю memory.

  **Форма вызова `symtrack_rrrf_destroy`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7704) · [Описание LMX: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2765) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03c689bd644b2f4e).

  <a id="reading-method-capi_03c689bd644b2f4e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96)

  Выполнить синхронизатор на одной входной выборке

  **Форма вызова `symtrack_rrrf_execute`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7764) · [Описание LMX: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2766) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2766)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f228807633edba96).

  <a id="reading-method-capi_f228807633edba96"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11)

  выполнить синхронизатор для array входных данных

  **Форма вызова `symtrack_rrrf_execute_block`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7774) · [Описание LMX: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2767) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2767)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32d68101cf100a11).

  <a id="reading-method-capi_32d68101cf100a11"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f)

  Получить внутреннюю пропускную способность Symtrack

  **Форма вызова `symtrack_rrrf_get_bandwidth`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7734) · [Описание LMX: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2768) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfa33606af8d558f).

  <a id="reading-method-capi_dfa33606af8d558f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c)

  Получите коэффициент избыточной пропускной способности фильтра Symtrack

  **Форма вызова `symtrack_rrrf_get_beta`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7722) · [Описание LMX: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2769) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2769)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eec915961345aa5c).

  <a id="reading-method-capi_eec915961345aa5c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f)

  Получить type фильтра symtrack

  **Форма вызова `symtrack_rrrf_get_ftype`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7713) · [Описание LMX: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2770) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2770)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c035ff596806c80f).

  <a id="reading-method-capi_c035ff596806c80f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631)

  Получите образцы симтрека для каждого символа

  **Форма вызова `symtrack_rrrf_get_k`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7716) · [Описание LMX: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2771) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0aaf2048b5696631).

  <a id="reading-method-capi_0aaf2048b5696631"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107)

  Получить полудлину фильтра symtrack [символы]

  **Форма вызова `symtrack_rrrf_get_m`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7719) · [Описание LMX: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2772) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_645f6a76d355f107).

  <a id="reading-method-capi_645f6a76d355f107"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902)

  Получить схему модуляции symtrack

  **Форма вызова `symtrack_rrrf_get_modscheme`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7725) · [Описание LMX: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2773) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2773)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_460c4778e9c95902).

  <a id="reading-method-capi_460c4778e9c95902"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0)

  Распечатать parameter object symtrack

  **Форма вызова `symtrack_rrrf_print`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7707) · [Описание LMX: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2774) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2774)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e889bd8411cbb7a0).

  <a id="reading-method-capi_e889bd8411cbb7a0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e)

  Сброс внутреннего состояния Symtrack

  **Форма вызова `symtrack_rrrf_reset`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7710) · [Описание LMX: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2775) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2775)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3baf8bfc919497e).

  <a id="reading-method-capi_f3baf8bfc919497e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b)

  Установить внутреннюю пропускную способность Symtrack

  **Форма вызова `symtrack_rrrf_set_bandwidth`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7737) · [Описание LMX: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2776) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2776)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4744ad802839fb0b).

  <a id="reading-method-capi_4744ad802839fb0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300)

  Установите стратегию выравнивания symtrack на постоянный модуль (по умолчанию)

  **Форма вызова `symtrack_rrrf_set_eq_cm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7755) · [Описание LMX: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2777) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2777)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f9fe4faab3eb300).

  <a id="reading-method-capi_5f9fe4faab3eb300"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a)

  Установите стратегию выравнивания Symtrack в соответствии с решением.

  **Форма вызова `symtrack_rrrf_set_eq_dd`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7758) · [Описание LMX: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2778) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2778)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04187354ecb3ee8a).

  <a id="reading-method-capi_04187354ecb3ee8a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5)

  Отключить эквализацию Symtrack

  **Форма вызова `symtrack_rrrf_set_eq_off`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7761) · [Описание LMX: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2779) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2779)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d53b22cc449aad5).

  <a id="reading-method-capi_3d53b22cc449aad5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478)

  Установить схему модуляции symtrack

  **Форма вызова `symtrack_rrrf_set_modscheme`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7728) · [Описание LMX: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2780) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7786) · [Описание LMX: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bf56faadc73a478).

  <a id="reading-method-capi_2bf56faadc73a478"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
