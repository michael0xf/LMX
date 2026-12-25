# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

AGC оценивает уровень входного сигнала и изменяет усиление. Сначала задайте параметры реакции, затем передавайте отсчёты или блоки. Оценки уровня, состояние squelch и текущее усиление можно читать из того же объекта.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-gain"></a>
## Усиление и автоматическая регулировка


<a id="family-dsp-agc"></a>
### Автоматическая регулировка усиления

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_bt` | Постоянная bandwidth–time контура регулирования. |
| `_gain`, `_scale`, `_x2` | Линейное усиление, масштаб выхода и оценка уровня входа. |
| `_rssi`, `_thresh` | RSSI и порог squelch в dB. |
| `_timeout` | Число отсчётов до срабатывания timeout squelch. |

- [`audio.dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4880)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4880):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  **Реализация C:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-92)

  Источник: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-689) · [LMX adapter: audio.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4873) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ca5f54760385aab).

  <a id="reading-method-capi_9ca5f54760385aab"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27415)

  Создайте object автоматической регулировки усиления.

  **Форма вызова [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27415):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_create()
  ```

  **Реализация C:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-68)

  Источник: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-686) · [LMX adapter: audio.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27409) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40b8c998b630a923).

  <a id="reading-method-capi_40b8c998b630a923"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4938)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4938):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  **Реализация C:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-105)

  Источник: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-692) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11e6ab65d53b29ff).

  <a id="reading-method-capi_11e6ab65d53b29ff"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9761)

  Выполните автоматическую регулировку усиления на одном входном отсчете

  **Форма вызова [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9761):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-148)

  Источник: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-707) · [LMX adapter: audio.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9751) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9751)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85e6fd8b2f54beaf).

  <a id="reading-method-capi_85e6fd8b2f54beaf"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9794)

  Выполните автоматическую регулировку усиления для блока выборок, на который указывает _x, и сохраните результат в array той же длины _y.

  **Форма вызова [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9794):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-186)

  Источник: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-715) · [LMX adapter: audio.lm2:9781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9781) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a05cad31cc69bc2).

  <a id="reading-method-capi_9a05cad31cc69bc2"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4891)

  Получите полосу пропускания контурного фильтра object agc.

  **Форма вызова [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4891):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_df1fb95fb188e1e6"></a>
  **Пример на LMX · `agc_crcf_get_bandwidth`**

  Измерим отклонение результата `agc_crcf_get_bandwidth` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\agc_crcf_get_bandwidth(_q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-222)

  Источник: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-745) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df1fb95fb188e1e6).

  <a id="reading-method-capi_df1fb95fb188e1e6"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4898)

  Получите значение усиления, которое в данный момент применяется к входному сигналу (линейное).

  **Форма вызова [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4898):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  **Реализация C:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-294)

  Источник: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-773) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f768fc4ff0ebaec).

  <a id="reading-method-capi_5f768fc4ff0ebaec"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4906)

  Получите индикацию предполагаемого уровня принятого сигнала object agc (RSSI) на входном сигнале. Это похоже на получение уровня сигнала (см. выше), но возвращает результат в формате dB, а не в линейном масштабе.

  **Форма вызова [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4906):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  **Реализация C:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-272)

  Источник: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-761) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8997eba977e187f).

  <a id="reading-method-capi_f8997eba977e187f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4913)

  Получите выходное масштабирование, примененное к каждому образцу (линейное).

  **Форма вызова [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4913):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  **Реализация C:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-314)

  Источник: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-784) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1f9906791e0610c).

  <a id="reading-method-capi_c1f9906791e0610c"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4920)

  Получите предполагаемый уровень энергии входного сигнала относительно единицы. Результатом является линейное значение.

  **Форма вызова [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4920):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  **Реализация C:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-249)

  Источник: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-748) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27f309d936d2560d).

  <a id="reading-method-capi_27f309d936d2560d"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9776)

  Оцените уровень сигнала и инициализируйте внутреннее усиление во входном array.

  **Форма вызова [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9776):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  **Реализация C:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-336)

  Источник: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-794) · [LMX adapter: audio.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9766) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9766)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c15cd95a849daef).

  <a id="reading-method-capi_2c15cd95a849daef"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4945)

  Получить состояние lock object agc

  **Форма вызова [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4945):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  **Реализация C:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-216)

  Источник: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-737) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb1c2ddb97c57bc3).

  <a id="reading-method-capi_bb1c2ddb97c57bc3"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4954)

  Заблокировать object agc. В заблокированном состоянии object agc по-прежнему оценивает уровень сигнала, но настройка усиления фиксирована и не изменяется. Это полезно для обеспечения грубой коррекции уровня входного сигнала и быстрого обнаружения packet packet, но без искажения сигналов изменением амплитуды из-за модуляции.

  **Форма вызова [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4954):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  **Реализация C:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-201)

  Источник: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-726) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5f2124a74db8a01).

  <a id="reading-method-capi_f5f2124a74db8a01"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4962)

  Вывод свойств object на стандартный вывод, включая индикацию уровня полученного сигнала (RSSI), полосу пропускания контура, состояние lock и состояние шумоподавления.

  **Форма вызова [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4962):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  **Реализация C:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-114)

  Источник: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-695) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86bdfebf23e2c25c).

  <a id="reading-method-capi_86bdfebf23e2c25c"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4971)

  Сброс внутреннего состояния object agc, включая оценку усиления, оценку уровня входного сигнала, состояние lock и режим шумоподавления. Если режим шумоподавления отключен, он остается отключенным, но все включенные режимы (например, LIQUID_AGC_SQUELCH_TIMEOUT) сбрасываются только на LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4971):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  **Реализация C:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-126)

  Источник: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-700) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ec3c20db2188275).

  <a id="reading-method-capi_5ec3c20db2188275"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9683)

  Установите полосу пропускания контурного фильтра: время атаки/восстановления.

  **Форма вызова [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9683):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  **Реализация C:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-230)

  Источник: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-740) · [LMX adapter: audio.lm2:9675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9675) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9675)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01ebd02dde14d98b).

  <a id="reading-method-capi_01ebd02dde14d98b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9695)

  Установите внутреннее усиление object agc, указав явное линейное значение.

  **Форма вызова [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9695):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  **Реализация C:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-300)

  Источник: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-777) · [LMX adapter: audio.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9687) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9687)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e3603bfc0069e58).

  <a id="reading-method-capi_8e3603bfc0069e58"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9708)

  Установите индикацию предполагаемого уровня полученного сигнала object agc (RSSI) для входного сигнала, указав явное значение в dB.

  **Форма вызова [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9708):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  **Реализация C:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-278)

  Источник: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-767) · [LMX adapter: audio.lm2:9699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9699) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20f7f6ede1f05376).

  <a id="reading-method-capi_20f7f6ede1f05376"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9721)

  Установите масштабирование вывода object agc (линейное). Обратите внимание, что это влияет на ответ AGC. _gain: усиление, применяемое к входному сигналу, _gain > 0

  **Форма вызова [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9721):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-320)

  Источник: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-787) · [LMX adapter: audio.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9712) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5adbf072f03bc616).

  <a id="reading-method-capi_5adbf072f03bc616"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9746)

  Установите оценку object agc входного сигнала путем указания явного линейного значения. Это полезно для инициализации object agc с предварительной оценкой уровня сигнала, чтобы помочь добиться сходимости.

  **Форма вызова [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9746):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  **Реализация C:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-255)

  Источник: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-752) · [LMX adapter: audio.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9737) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c43d94fced8c2486).

  <a id="reading-method-capi_c43d94fced8c2486"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4978)

  Отключите режим шумоподавления.

  **Форма вызова [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4978):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  **Реализация C:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-367)

  Источник: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-806) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_063c2255aa873812).

  <a id="reading-method-capi_063c2255aa873812"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4985)

  Включите режим шумоподавления.

  **Форма вызова [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4985):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  **Реализация C:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-360)

  Источник: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-803) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e0ef05e99043dfe).

  <a id="reading-method-capi_3e0ef05e99043dfe"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4992)

  Получить статус шумоподавления (например, LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4992):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  **Реализация C:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-412)

  Источник: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-830) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_96a39eb96a164f91).

  <a id="reading-method-capi_96a39eb96a164f91"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4927)

  Получить порог шумоподавления (значение в dB)

  **Форма вызова [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4927):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  **Реализация C:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-390)

  Источник: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-818) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4884)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3b9d64fe31821b9).

  <a id="reading-method-capi_a3b9d64fe31821b9"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5017)

  Получить timeout шумоподавления (количество выборок)

  **Форма вызова [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5017):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  **Реализация C:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-406)

  Источник: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-827) · [LMX adapter: audio.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5010) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5010)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef1fd705c3d6ff35).

  <a id="reading-method-capi_ef1fd705c3d6ff35"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4999)

  Возвращаемый flag, указывающий, включено ли шумоподавление или нет.

  **Форма вызова [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4999):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  **Реализация C:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-374)

  Источник: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-809) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee2544981259552e).

  <a id="reading-method-capi_ee2544981259552e"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9733)

  Установите порог включения/выключения шумоподавления.

  **Форма вызова [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9733):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  **Реализация C:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-382)

  Источник: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-812) · [LMX adapter: audio.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9725) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e5ba5ce25e252e0).

  <a id="reading-method-capi_1e5ba5ce25e252e0"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9807)

  Установите timeout перед включением шумоподавителя.

  **Форма вызова [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9807):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  **Реализация C:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-398)

  Источник: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-821) · [LMX adapter: audio.lm2:9799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9799) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:9799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9799)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20bd48464f866837).

  <a id="reading-method-capi_20bd48464f866837"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5006)

  Разблокируйте object agc и возобновите коррекцию амплитуды.

  **Форма вызова [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5006):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  **Реализация C:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-209)

  Источник: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-734) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4931)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac92c8c2b6c8b15a).

  <a id="reading-method-capi_ac92c8c2b6c8b15a"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5029)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5029):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  **Реализация C:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-92)

  Источник: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-689) · [LMX adapter: audio.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5022) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5022)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_392c44362f3118b2).

  <a id="reading-method-capi_392c44362f3118b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27424)

  Создайте object автоматической регулировки усиления.

  **Форма вызова [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27424):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_create()
  ```

  **Реализация C:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-68)

  Источник: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-686) · [LMX adapter: audio.lm2:27418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27418) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:27418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67b76d002ef4dc5b).

  <a id="reading-method-capi_67b76d002ef4dc5b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5087)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5087):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  **Реализация C:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-105)

  Источник: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-692) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bd657efed8f0b6b).

  <a id="reading-method-capi_9bd657efed8f0b6b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9898)

  Выполните автоматическую регулировку усиления на одном входном отсчете

  **Форма вызова [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9898):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-148)

  Источник: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-707) · [LMX adapter: audio.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9888) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9888)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_777e1a4b14159a51).

  <a id="reading-method-capi_777e1a4b14159a51"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9931)

  Выполните автоматическую регулировку усиления для блока выборок, на который указывает _x, и сохраните результат в array той же длины _y.

  **Форма вызова [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9931):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-186)

  Источник: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-715) · [LMX adapter: audio.lm2:9918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9918) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9918)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fa00595c4b82095).

  <a id="reading-method-capi_9fa00595c4b82095"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5040)

  Получите полосу пропускания контурного фильтра object agc.

  **Форма вызова [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5040):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  **Реализация C:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-222)

  Источник: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-745) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9973611e945840e).

  <a id="reading-method-capi_a9973611e945840e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5047)

  Получите значение усиления, которое в данный момент применяется к входному сигналу (линейное).

  **Форма вызова [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5047):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  **Реализация C:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-294)

  Источник: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-773) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8b2a7b291e4d852).

  <a id="reading-method-capi_f8b2a7b291e4d852"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5055)

  Получите индикацию предполагаемого уровня принятого сигнала object agc (RSSI) на входном сигнале. Это похоже на получение уровня сигнала (см. выше), но возвращает результат в формате dB, а не в линейном масштабе.

  **Форма вызова [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5055):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  **Реализация C:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-272)

  Источник: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-761) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e0e9f57da12e033).

  <a id="reading-method-capi_2e0e9f57da12e033"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5062)

  Получите выходное масштабирование, примененное к каждому образцу (линейное).

  **Форма вызова [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5062):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  **Реализация C:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-314)

  Источник: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-784) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d45d3234ec90860).

  <a id="reading-method-capi_2d45d3234ec90860"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5069)

  Получите предполагаемый уровень энергии входного сигнала относительно единицы. Результатом является линейное значение.

  **Форма вызова [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5069):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  **Реализация C:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-249)

  Источник: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-748) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a423c9fdfcdffed8).

  <a id="reading-method-capi_a423c9fdfcdffed8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9913)

  Оцените уровень сигнала и инициализируйте внутреннее усиление во входном array.

  **Форма вызова [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9913):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  **Реализация C:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-336)

  Источник: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-794) · [LMX adapter: audio.lm2:9903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9903) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9af7e08852c96a5a).

  <a id="reading-method-capi_9af7e08852c96a5a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5094)

  Получить состояние lock object agc

  **Форма вызова [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5094):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  **Реализация C:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-216)

  Источник: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-737) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14695f2f068ee4ad).

  <a id="reading-method-capi_14695f2f068ee4ad"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5103)

  Заблокировать object agc. В заблокированном состоянии object agc по-прежнему оценивает уровень сигнала, но настройка усиления фиксирована и не изменяется. Это полезно для обеспечения грубой коррекции уровня входного сигнала и быстрого обнаружения packet packet, но без искажения сигналов изменением амплитуды из-за модуляции.

  **Форма вызова [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5103):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  **Реализация C:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-201)

  Источник: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-726) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dc10dcd24e93941d).

  <a id="reading-method-capi_dc10dcd24e93941d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5111)

  Вывод свойств object на стандартный вывод, включая индикацию уровня полученного сигнала (RSSI), полосу пропускания контура, состояние lock и состояние шумоподавления.

  **Форма вызова [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5111):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  **Реализация C:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-114)

  Источник: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-695) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3dd8ec60d301727).

  <a id="reading-method-capi_e3dd8ec60d301727"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5120)

  Сброс внутреннего состояния object agc, включая оценку усиления, оценку уровня входного сигнала, состояние lock и режим шумоподавления. Если режим шумоподавления отключен, он остается отключенным, но все включенные режимы (например, LIQUID_AGC_SQUELCH_TIMEOUT) сбрасываются только на LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5120):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  **Реализация C:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-126)

  Источник: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-700) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ccf1e930300b6bb8).

  <a id="reading-method-capi_ccf1e930300b6bb8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9820)

  Установите полосу пропускания контурного фильтра: время атаки/восстановления.

  **Форма вызова [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9820):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  **Реализация C:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-230)

  Источник: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-740) · [LMX adapter: audio.lm2:9812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9812) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9812)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0fe37082d49eda7f).

  <a id="reading-method-capi_0fe37082d49eda7f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9832)

  Установите внутреннее усиление object agc, указав явное линейное значение.

  **Форма вызова [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9832):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  **Реализация C:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-300)

  Источник: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-777) · [LMX adapter: audio.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9824) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b484c644064579ab).

  <a id="reading-method-capi_b484c644064579ab"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9845)

  Установите индикацию предполагаемого уровня полученного сигнала object agc (RSSI) для входного сигнала, указав явное значение в dB.

  **Форма вызова [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9845):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  **Реализация C:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-278)

  Источник: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-767) · [LMX adapter: audio.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9836) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32ba7fe768e33f7c).

  <a id="reading-method-capi_32ba7fe768e33f7c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9858)

  Установите масштабирование вывода object agc (линейное). Обратите внимание, что это влияет на ответ AGC. _gain: усиление, применяемое к входному сигналу, _gain > 0

  **Форма вызова [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9858):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  **Реализация C:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-320)

  Источник: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-787) · [LMX adapter: audio.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9849) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f1e84fd68142d9a0).

  <a id="reading-method-capi_f1e84fd68142d9a0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9883)

  Установите оценку object agc входного сигнала путем указания явного линейного значения. Это полезно для инициализации object agc с предварительной оценкой уровня сигнала, чтобы помочь добиться сходимости.

  **Форма вызова [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9883):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  **Реализация C:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-255)

  Источник: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-752) · [LMX adapter: audio.lm2:9874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9874) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9874)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e997616d6cbb8a4f).

  <a id="reading-method-capi_e997616d6cbb8a4f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5127)

  Отключите режим шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5127):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  **Реализация C:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-367)

  Источник: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-806) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74970463b67504b9).

  <a id="reading-method-capi_74970463b67504b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5134)

  Включите режим шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5134):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  **Реализация C:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-360)

  Источник: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-803) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2e18ec32ee035df).

  <a id="reading-method-capi_d2e18ec32ee035df"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5141)

  Получить статус шумоподавления (например, LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5141):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  **Реализация C:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-412)

  Источник: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-830) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad0d7a66bf21d06a).

  <a id="reading-method-capi_ad0d7a66bf21d06a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5076)

  Получить порог шумоподавления (значение в dB)

  **Форма вызова [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5076):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  **Реализация C:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-390)

  Источник: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-818) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5033)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11bac9c61c2d598e).

  <a id="reading-method-capi_11bac9c61c2d598e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5166)

  Получить timeout шумоподавления (количество выборок)

  **Форма вызова [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5166):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  **Реализация C:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-406)

  Источник: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-827) · [LMX adapter: audio.lm2:5159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5159) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5159)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a6bc5958137d657).

  <a id="reading-method-capi_1a6bc5958137d657"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5148)

  Возвращаемый flag, указывающий, включено ли шумоподавление или нет.

  **Форма вызова [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5148):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  **Реализация C:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-374)

  Источник: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-809) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c14ddc5668e61563).

  <a id="reading-method-capi_c14ddc5668e61563"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9870)

  Установите порог включения/выключения шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9870):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  **Реализация C:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-382)

  Источник: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-812) · [LMX adapter: audio.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9862) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9862)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50ad8a0705f6f857).

  <a id="reading-method-capi_50ad8a0705f6f857"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9944)

  Установите timeout перед включением шумоподавителя.

  **Форма вызова [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9944):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  **Реализация C:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-398)

  Источник: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-821) · [LMX adapter: audio.lm2:9936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9936) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:9936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9936)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1634f84769b59f14).

  <a id="reading-method-capi_1634f84769b59f14"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5155)

  Разблокируйте object agc и возобновите коррекцию амплитуды.

  **Форма вызова [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5155):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  **Реализация C:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=ru#line-209)

  Источник: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-734) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5080)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0daa6ddfafebe3e0).

  <a id="reading-method-capi_0daa6ddfafebe3e0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-dsp-compand"></a>
### Компрессия и экспандирование μ-law

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y` | Входное значение и место для комплексного результата; вещественные формы возвращают результат значением. |
| `_mu` | Параметр μ compander: определяет нелинейность компрессии/экспандирования. |

- [`audio.dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16370)

  **Форма вызова [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16370):**

  ```lm2
  audio.dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  **Реализация C:** [compand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=ru#line-59)

  Источник: [liquid.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10408) · [LMX adapter: audio.lm2:16361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16361)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2410bc30ed192fc0).

  <a id="reading-method-capi_2410bc30ed192fc0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8380)

  MODULE : квантование

  **Форма вызова [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8380):**

  ```lm2
  audio.dsp\liquid_dsp\compress_mulaw(input__x input__mu)
  ```

  <a id="worked-capi_bf76420926511032"></a>
  **Пример на LMX · `compress_mulaw`**

  Измерим отклонение результата `compress_mulaw` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\compress_mulaw(_x _mu)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [compand.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=ru#line-35)

  Источник: [liquid.h:10401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10401) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8373) · [liquid.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10405) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8373)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf76420926511032).

  <a id="reading-method-capi_bf76420926511032"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16383)

  **Форма вызова [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16383):**

  ```lm2
  audio.dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  **Реализация C:** [compand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=ru#line-69)

  Источник: [liquid.h:10409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10409) · [LMX adapter: audio.lm2:16374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16374)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6142dbba148af47c).

  <a id="reading-method-capi_6142dbba148af47c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8386)

  **Форма вызова [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8386):**

  ```lm2
  audio.dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  **Реализация C:** [compand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=ru#line-47)

  Источник: [liquid.h:10406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10406) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8373)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5067ee5f67e17c2d).

  <a id="reading-method-capi_5067ee5f67e17c2d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_m`, `_k` | Число множителей при построении полинома. Для `(1+x)^_m(1−x)^_k` степень равна `_m+_k`. |
| `_r`, `_a`, `_b` | Корни либо коэффициенты множителей `x×_b[i]−_a[i]`. |
| `_p` | Выходные коэффициенты по возрастанию степени; их на один больше степени полинома. |

- [`audio.dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25057)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25057):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandbinomial(input__n input__p)
  ```

  <a id="worked-capi_65c9d73b858c37f4"></a>
  **Пример на LMX · `poly_expandbinomial`**

  Сверим ответ `poly_expandbinomial` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\poly_expandbinomial(_n _p)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8065) · [LMX adapter: audio.lm2:25048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25048) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:25048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25048)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65c9d73b858c37f4).

  <a id="reading-method-capi_65c9d73b858c37f4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26080)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26080):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-66)

  Источник: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8075) · [LMX adapter: audio.lm2:26070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26070) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:26070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26070)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf31fcc409ae8deb).

  <a id="reading-method-capi_cf31fcc409ae8deb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18625)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18625):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-152)

  Источник: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8087) · [LMX adapter: audio.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18613) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18613)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2912f5c7a38aea1d).

  <a id="reading-method-capi_2912f5c7a38aea1d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18532)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18532):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8100) · [LMX adapter: audio.lm2:18520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18520) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9aeb8e442ba028e8).

  <a id="reading-method-capi_9aeb8e442ba028e8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25335)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25335):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8065) · [LMX adapter: audio.lm2:25326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25326) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:25326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8c49fca7860a932c).

  <a id="reading-method-capi_8c49fca7860a932c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26203)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26203):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-66)

  Источник: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8075) · [LMX adapter: audio.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26193) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b74d266d1865e67).

  <a id="reading-method-capi_3b74d266d1865e67"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20347)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20347):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-152)

  Источник: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8087) · [LMX adapter: audio.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20335) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3202440e92879b4c).

  <a id="reading-method-capi_3202440e92879b4c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20258)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20258):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8100) · [LMX adapter: audio.lm2:20246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20246) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20246)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46f522c4d41695c9).

  <a id="reading-method-capi_46f522c4d41695c9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25349)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25349):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8065) · [LMX adapter: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25340) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25340)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3833e64c650c9ba2).

  <a id="reading-method-capi_3833e64c650c9ba2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26218)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26218):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-66)

  Источник: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8075) · [LMX adapter: audio.lm2:26208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26208) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:26208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9cf475e4b6015cb).

  <a id="reading-method-capi_d9cf475e4b6015cb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21336)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21336):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-152)

  Источник: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8087) · [LMX adapter: audio.lm2:21324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21324) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:21324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21324)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0d20a0fecb7d73b).

  <a id="reading-method-capi_c0d20a0fecb7d73b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20909)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20909):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8100) · [LMX adapter: audio.lm2:20897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20897) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:20897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20897)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59d942ac2f4f6003).

  <a id="reading-method-capi_59d942ac2f4f6003"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25071)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25071):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8065) · [LMX adapter: audio.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25062) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1d5b5ac77b5e85c).

  <a id="reading-method-capi_d1d5b5ac77b5e85c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26095)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26095):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-66)

  Источник: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8075) · [LMX adapter: audio.lm2:26085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26085) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:26085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26085)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b889dc0fa3eae69a).

  <a id="reading-method-capi_b889dc0fa3eae69a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19549)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19549):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-152)

  Источник: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8087) · [LMX adapter: audio.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19537) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19537)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dd83397f7fa8c02).

  <a id="reading-method-capi_5dd83397f7fa8c02"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19143)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19143):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  **Реализация C:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8100) · [LMX adapter: audio.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19131) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19131)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dc05b6d59a6e1fde).

  <a id="reading-method-capi_dc05b6d59a6e1fde"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio.dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29241)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29241):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_print_expanded(input__q)
  ```

  <a id="worked-capi_6196b710f0dd35ce"></a>
  **Пример на LMX · `smatrixb_print_expanded`**

  Сверим ответ `smatrixb_print_expanded` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\smatrixb_print_expanded(_q)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-221)

  Источник: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8617) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6196b710f0dd35ce).

  <a id="reading-method-capi_6196b710f0dd35ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29295)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29295):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-221)

  Источник: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8617) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd854f18266a9ebf).

  <a id="reading-method-capi_cd854f18266a9ebf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29349)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29349):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-221)

  Источник: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8617) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0c1be50d5c8e567).

  <a id="reading-method-capi_c0c1be50d5c8e567"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
