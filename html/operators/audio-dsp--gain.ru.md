# Усиление и автоматическая регулировка

Усиление и автоматическая регулировка — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

AGC оценивает уровень входного сигнала и изменяет усиление. Сначала задайте параметры реакции, затем передавайте отсчёты или блоки. Оценки уровня, состояние squelch и текущее усиление можно читать из того же объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4616) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4636)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4636):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:689](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L689) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ca5f54760385aab).

- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29064)

  Создайте object автоматической регулировки усиления.

  **Форма вызова [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29064):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_create()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:686](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L686) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40b8c998b630a923).

- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4694)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4694):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:692](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L692) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11e6ab65d53b29ff).

- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10772)

  Выполните автоматическую регулировку усиления на одном входном отсчете

  **Форма вызова [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10772):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L707) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85e6fd8b2f54beaf).

- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10805)

  Выполните автоматическую регулировку усиления для блока выборок, на который указывает _x, и сохраните результат в array той же длины _y.

  **Форма вызова [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10805):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:715](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L715) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a05cad31cc69bc2).

- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4647)

  Получите полосу пропускания контурного фильтра object agc.

  **Форма вызова [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4647):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L745) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df1fb95fb188e1e6).

- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4654)

  Получите значение усиления, которое в данный момент применяется к входному сигналу (линейное).

  **Форма вызова [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4654):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:773](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L773) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f768fc4ff0ebaec).

- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4662)

  Получите индикацию предполагаемого уровня принятого сигнала object agc (RSSI) на входном сигнале. Это похоже на получение уровня сигнала (см. выше), но возвращает результат в формате dB, а не в линейном масштабе.

  **Форма вызова [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4662):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L761) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8997eba977e187f).

- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4669)

  Получите выходное масштабирование, примененное к каждому образцу (линейное).

  **Форма вызова [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4669):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L784) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1f9906791e0610c).

- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4676)

  Получите предполагаемый уровень энергии входного сигнала относительно единицы. Результатом является линейное значение.

  **Форма вызова [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4676):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L748) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_27f309d936d2560d).

- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L10787)

  Оцените уровень сигнала и инициализируйте внутреннее усиление во входном array.

  **Форма вызова [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L10787):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:794](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L794) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2c15cd95a849daef).

- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4701)

  Получить состояние lock object agc

  **Форма вызова [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4701):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L737) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb1c2ddb97c57bc3).

- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4710)

  Заблокировать object agc. В заблокированном состоянии object agc по-прежнему оценивает уровень сигнала, но настройка усиления фиксирована и не изменяется. Это полезно для обеспечения грубой коррекции уровня входного сигнала и быстрого обнаружения packet packet, но без искажения сигналов изменением амплитуды из-за модуляции.

  **Форма вызова [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4710):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L726) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5f2124a74db8a01).

- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4718)

  Вывод свойств object на стандартный вывод, включая индикацию уровня полученного сигнала (RSSI), полосу пропускания контура, состояние lock и состояние шумоподавления.

  **Форма вызова [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4718):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L695) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86bdfebf23e2c25c).

- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4727)

  Сброс внутреннего состояния object agc, включая оценку усиления, оценку уровня входного сигнала, состояние lock и режим шумоподавления. Если режим шумоподавления отключен, он остается отключенным, но все включенные режимы (например, LIQUID_AGC_SQUELCH_TIMEOUT) сбрасываются только на LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4727):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L700) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ec3c20db2188275).

- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10694)

  Установите полосу пропускания контурного фильтра: время атаки/восстановления.

  **Форма вызова [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10694):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L740) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01ebd02dde14d98b).

- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10706)

  Установите внутреннее усиление object agc, указав явное линейное значение.

  **Форма вызова [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10706):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:777](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L777) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e3603bfc0069e58).

- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10719)

  Установите индикацию предполагаемого уровня полученного сигнала object agc (RSSI) для входного сигнала, указав явное значение в dB.

  **Форма вызова [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10719):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:767](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L767) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20f7f6ede1f05376).

- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10732)

  Установите масштабирование вывода object agc (линейное). Обратите внимание, что это влияет на ответ AGC. _gain: усиление, применяемое к входному сигналу, _gain > 0

  **Форма вызова [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10732):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:787](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L787) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5adbf072f03bc616).

- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10757)

  Установите оценку object agc входного сигнала путем указания явного линейного значения. Это полезно для инициализации object agc с предварительной оценкой уровня сигнала, чтобы помочь добиться сходимости.

  **Форма вызова [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10757):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L752) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c43d94fced8c2486).

- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4734)

  Отключите режим шумоподавления.

  **Форма вызова [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4734):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:806](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L806) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_063c2255aa873812).

- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4741)

  Включите режим шумоподавления.

  **Форма вызова [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4741):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:803](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L803) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e0ef05e99043dfe).

- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4748)

  Получить статус шумоподавления (например, LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4748):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L830) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_96a39eb96a164f91).

- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4683)

  Получить порог шумоподавления (значение в dB)

  **Форма вызова [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4683):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L818) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3b9d64fe31821b9).

- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4773)

  Получить timeout шумоподавления (количество выборок)

  **Форма вызова [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4773):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L827) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef1fd705c3d6ff35).

- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4755)

  Возвращаемый flag, указывающий, включено ли шумоподавление или нет.

  **Форма вызова [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4755):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:809](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L809) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee2544981259552e).

- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10744)

  Установите порог включения/выключения шумоподавления.

  **Форма вызова [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10744):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L812) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e5ba5ce25e252e0).

- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10818)

  Установите timeout перед включением шумоподавителя.

  **Форма вызова [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10818):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:821](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L821) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_20bd48464f866837).

- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4762)

  Разблокируйте object agc и возобновите коррекцию амплитуды.

  **Форма вызова [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4762):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L734) · [liquid.h:834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac92c8c2b6c8b15a).

- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4795)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4795):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:689](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L689) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_392c44362f3118b2).

- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29073)

  Создайте object автоматической регулировки усиления.

  **Форма вызова [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29073):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_create()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:686](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L686) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67b76d002ef4dc5b).

- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4853)

  Уничтожить object, освободив всю внутренне выделенную memory.

  **Форма вызова [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4853):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:692](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L692) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bd657efed8f0b6b).

- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10909)

  Выполните автоматическую регулировку усиления на одном входном отсчете

  **Форма вызова [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10909):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L707) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_777e1a4b14159a51).

- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10942)

  Выполните автоматическую регулировку усиления для блока выборок, на который указывает _x, и сохраните результат в array той же длины _y.

  **Форма вызова [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10942):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:715](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L715) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9fa00595c4b82095).

- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4806)

  Получите полосу пропускания контурного фильтра object agc.

  **Форма вызова [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4806):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L745) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9973611e945840e).

- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4813)

  Получите значение усиления, которое в данный момент применяется к входному сигналу (линейное).

  **Форма вызова [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4813):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:773](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L773) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8b2a7b291e4d852).

- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4821)

  Получите индикацию предполагаемого уровня принятого сигнала object agc (RSSI) на входном сигнале. Это похоже на получение уровня сигнала (см. выше), но возвращает результат в формате dB, а не в линейном масштабе.

  **Форма вызова [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4821):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L761) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e0e9f57da12e033).

- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4828)

  Получите выходное масштабирование, примененное к каждому образцу (линейное).

  **Форма вызова [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4828):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L784) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d45d3234ec90860).

- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4835)

  Получите предполагаемый уровень энергии входного сигнала относительно единицы. Результатом является линейное значение.

  **Форма вызова [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4835):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L748) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a423c9fdfcdffed8).

- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L10924)

  Оцените уровень сигнала и инициализируйте внутреннее усиление во входном array.

  **Форма вызова [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L10924):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:794](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L794) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9af7e08852c96a5a).

- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4860)

  Получить состояние lock object agc

  **Форма вызова [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4860):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L737) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_14695f2f068ee4ad).

- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4869)

  Заблокировать object agc. В заблокированном состоянии object agc по-прежнему оценивает уровень сигнала, но настройка усиления фиксирована и не изменяется. Это полезно для обеспечения грубой коррекции уровня входного сигнала и быстрого обнаружения packet packet, но без искажения сигналов изменением амплитуды из-за модуляции.

  **Форма вызова [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4869):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L726) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dc10dcd24e93941d).

- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L4877)

  Вывод свойств object на стандартный вывод, включая индикацию уровня полученного сигнала (RSSI), полосу пропускания контура, состояние lock и состояние шумоподавления.

  **Форма вызова [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L4877):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:695](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L695) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3dd8ec60d301727).

- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4886)

  Сброс внутреннего состояния object agc, включая оценку усиления, оценку уровня входного сигнала, состояние lock и режим шумоподавления. Если режим шумоподавления отключен, он остается отключенным, но все включенные режимы (например, LIQUID_AGC_SQUELCH_TIMEOUT) сбрасываются только на LIQUID_AGC_SQUELCH_ENABLED.

  **Форма вызова [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4886):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L700) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ccf1e930300b6bb8).

- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10831)

  Установите полосу пропускания контурного фильтра: время атаки/восстановления.

  **Форма вызова [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10831):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L740) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0fe37082d49eda7f).

- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10843)

  Установите внутреннее усиление object agc, указав явное линейное значение.

  **Форма вызова [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10843):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:777](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L777) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b484c644064579ab).

- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10856)

  Установите индикацию предполагаемого уровня полученного сигнала object agc (RSSI) для входного сигнала, указав явное значение в dB.

  **Форма вызова [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10856):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:767](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L767) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32ba7fe768e33f7c).

- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10869)

  Установите масштабирование вывода object agc (линейное). Обратите внимание, что это влияет на ответ AGC. _gain: усиление, применяемое к входному сигналу, _gain > 0

  **Форма вызова [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10869):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:787](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L787) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f1e84fd68142d9a0).

- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10894)

  Установите оценку object agc входного сигнала путем указания явного линейного значения. Это полезно для инициализации object agc с предварительной оценкой уровня сигнала, чтобы помочь добиться сходимости.

  **Форма вызова [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10894):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L752) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e997616d6cbb8a4f).

- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4893)

  Отключите режим шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4893):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:806](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L806) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74970463b67504b9).

- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4900)

  Включите режим шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4900):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:803](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L803) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2e18ec32ee035df).

- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4907)

  Получить статус шумоподавления (например, LIQUID_AGC_SQUELCH_TIMEOUT)

  **Форма вызова [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4907):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L830) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad0d7a66bf21d06a).

- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4842)

  Получить порог шумоподавления (значение в dB)

  **Форма вызова [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4842):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L818) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_11bac9c61c2d598e).

- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4932)

  Получить timeout шумоподавления (количество выборок)

  **Форма вызова [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4932):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L827) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1a6bc5958137d657).

- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4914)

  Возвращаемый flag, указывающий, включено ли шумоподавление или нет.

  **Форма вызова [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4914):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:809](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L809) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c14ddc5668e61563).

- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10881)

  Установите порог включения/выключения шумоподавления.

  **Форма вызова [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10881):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L812) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50ad8a0705f6f857).

- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10955)

  Установите timeout перед включением шумоподавителя.

  **Форма вызова [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10955):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:821](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L821) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1634f84769b59f14).

- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4921)

  Разблокируйте object agc и возобновите коррекцию амплитуды.

  **Форма вызова [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4921):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L734) · [liquid.h:835](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0daa6ddfafebe3e0).

<a id="family-dsp-compand"></a>
### Компрессия и экспандирование μ-law

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y` | Входное значение и место для комплексного результата; вещественные формы возвращают результат значением. |
| `_mu` | Параметр μ compander: определяет нелинейность компрессии/экспандирования. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17504)

  **Форма вызова [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17504):**

  ```lm2
  audio\dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:10408](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10408)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2410bc30ed192fc0).

- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8865)

  MODULE : квантование

  **Форма вызова [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8865):**

  ```lm2
  audio\dsp\liquid_dsp\compress_mulaw(input__x input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:10401](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10401) · [liquid.h:10405](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10405)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf76420926511032).

- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17517)

  **Форма вызова [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17517):**

  ```lm2
  audio\dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:10409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6142dbba148af47c).

- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8871)

  **Форма вызова [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8871):**

  ```lm2
  audio\dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:10406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5067ee5f67e17c2d).

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_m`, `_k` | Число множителей при построении полинома. Для `(1+x)^_m(1−x)^_k` степень равна `_m+_k`. |
| `_r`, `_a`, `_b` | Корни либо коэффициенты множителей `x×_b[i]−_a[i]`. |
| `_p` | Выходные коэффициенты по возрастанию степени; их на один больше степени полинома. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26491)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26491):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial(input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65c9d73b858c37f4).

- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27559)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27559):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf31fcc409ae8deb).

- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19806)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19806):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2912f5c7a38aea1d).

- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19711)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19711):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9aeb8e442ba028e8).

- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26772)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26772):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8c49fca7860a932c).

- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27693)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27693):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b74d266d1865e67).

- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21604)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21604):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3202440e92879b4c).

- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21514)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21514):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46f522c4d41695c9).

- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26786)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26786):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3833e64c650c9ba2).

- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27709)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27709):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d9cf475e4b6015cb).

- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22635)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22635):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0d20a0fecb7d73b).

- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22204)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22204):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59d942ac2f4f6003).

- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26505)

  Выполните биномиальное разложение многочлена \( P_n(x) = (1+x)^n \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n (коэффициенты имеют длину n+1)

  **Форма вызова [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26505):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8065) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1d5b5ac77b5e85c).

- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27575)

  Выполните положительное/отрицательное биномиальное разложение многочлена \( P_n(x) = (1+x)^m (1-x)^k \) как \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) примечание: _p имеет порядок n=m+k (array is length n+1)

  **Форма вызова [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27575):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8075](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8075) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b889dc0fa3eae69a).

- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20768)

  Выполните разложение корня многочлена \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) как \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) где \( r[0],r[1],...,r[n-1]\) — корни \( P_n(x) \). примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20768):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8087) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dd83397f7fa8c02).

- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20358)

  Выполните разложение корня полинома \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) примечание: _p имеет порядок _n (array is length _n+1)

  **Форма вызова [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20358):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8100) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dc05b6d59a6e1fde).

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

**Аргументы:** `_q` — Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31181)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31181):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print_expanded(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6196b710f0dd35ce).

- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31247)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31247):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd854f18266a9ebf).

- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31313)

  Вывести разреженную матрицу в развернутом виде на стандартный вывод

  **Форма вызова [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31313):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8617](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8617) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0c1be50d5c8e567).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
