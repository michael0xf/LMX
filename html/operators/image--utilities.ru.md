# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73772) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2235) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64684) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70011) | Декодирование baseline JPEG в буферы библиотеки. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64197) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |

<a id="purpose-utilities"></a>
## Контексты, память и диагностика

Контексты хранят параметры и рабочую память декодеров. Здесь также находятся самостоятельные помощники из того же набора исходников: контейнеры, целочисленные вычисления, шум и синтез сигнала. Они разделены по назначению ниже.

<a id="family-utilities-wave"></a>
### Синтез звуковой волны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `hex` | Состояние генератора волны. |
| `num_samples`, `output`, `freq` | Число выходных отсчётов, массив результата и частота в циклах на один отсчёт. |
| `reflect`, `peak_time`, `half_height`, `zero_wait` | Форма волны: отражение, положение пика, значение в конце полупериода и пауза на нуле. |
| `width`, `oversample`, `user_buffer` | Настройки рабочего фильтра и предоставленная приложением рабочая память. |

- [`image.hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L74543)

  описание см. в документации выше

  **Форма вызова [`hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L74543):**

  ```lm2
  image.stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Reflection тестируется как 0 или ненулевой peak_time привязан к 0..1
  half_height  не закреплен zero_wait зафиксирован к 0..1

  </details>

  **Реализация в заголовке:** [stb_hexwave.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-287) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531)

  Источник: [stb_hexwave.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-242) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531) · [stb_hexwave.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-249) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9ffe55bb7492a493).

  <a id="reading-method-capi_9ffe55bb7492a493"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L74553)

  user_buffer: передать тот же parameter, что и в hexwave_init.

  **Форма вызова [`hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L74553):**

  ```lm2
  image.stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  **Реализация в заголовке:** [stb_hexwave.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-297) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531)

  Источник: [stb_hexwave.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-239) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531) · [stb_hexwave.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-241) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_612c5e95808b5b36).

  <a id="reading-method-capi_612c5e95808b5b36"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L74466)

  buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

  **Форма вызова [`hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L74466):**

  ```lm2
  image.stb\hexwave_init(input_width input_oversample input_user_buffer)
  ```

  **Реализация в заголовке:** [stb_hexwave.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-557) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74457)

  Источник: [stb_hexwave.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-556) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74457) · [stb_hexwave.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-228) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_bb1dbabe2b2e2978).

  <a id="reading-method-capi_bb1dbabe2b2e2978"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L76142)

  ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

  **Форма вызова [`hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L76142):**

  ```lm2
  image.stb\hexwave_shutdown(input_user_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ширина может быть больше, чем 64, если вы зададите для STB_HEXWAVE_MAX_BLEP_LENGTH большее значение.

  </details>

  **Реализация в заголовке:** [stb_hexwave.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-546) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76133)

  Источник: [stb_hexwave.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-229) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76133) · [stb_hexwave.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-238) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_91d4e43789850ccd).

  <a id="reading-method-capi_91d4e43789850ccd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L74924)

  см. документы

  **Форма вызова [`hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L74924):**

  ```lm2
  image.stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
  ```

  <a id="worked-capi_16f4cf6b52e69e2f"></a>
  **Пример на LMX · `hexwave_generate_samples`**

  Посчитаем вызовы `hexwave_generate_samples` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.stb\hexwave_generate_samples(output num_samples hex freq)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [stb_hexwave.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-418) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74912)

  Источник: [stb_hexwave.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-250) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74912) · [stb_hexwave.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-252) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_16f4cf6b52e69e2f).

  <a id="reading-method-capi_16f4cf6b52e69e2f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Делимое и делитель. Суффиксы floor/ceil/trunc выбирают направление округления частного и согласованный с ним остаток. |

- [`image.stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L74013)

  **Форма вызова [`stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L74013):**

  ```lm2
  image.stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-115) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-83) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6da1feb467611d74).

  <a id="reading-method-capi_6da1feb467611d74"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L74019)

  **Форма вызова [`stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L74019):**

  ```lm2
  image.stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-106) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-82) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39ab95dbb7d5c659).

  <a id="reading-method-capi_39ab95dbb7d5c659"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L74025)

  **Форма вызова [`stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L74025):**

  ```lm2
  image.stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-101) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-81) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39e65f8f6d8fb969).

  <a id="reading-method-capi_39e65f8f6d8fb969"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L74031)

  **Форма вызова [`stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L74031):**

  ```lm2
  image.stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  <a id="worked-capi_fb06337e95c622d7"></a>
  **Пример на LMX · `stb_mod_eucl`**

  Сверим ответ `stb_mod_eucl` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image.stb\stb_mod_eucl(value_to_be_divided value_to_divide_by)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [stb_divide.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-138) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-86) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fb06337e95c622d7).

  <a id="reading-method-capi_fb06337e95c622d7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L74037)

  **Форма вызова [`stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L74037):**

  ```lm2
  image.stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-129) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-85) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cf6cf2931639ebc3).

  <a id="reading-method-capi_cf6cf2931639ebc3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L74043)

  **Форма вызова [`stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L74043):**

  ```lm2
  image.stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-124) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  Источник: [stb_divide.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-84) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5b1fcd9f44886e77).

  <a id="reading-method-capi_5b1fcd9f44886e77"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="example-capi_6da1feb467611d74"></a>
#### Пример на LMX · `stb_div_eucl`

Распределим индекс −7 по трём ячейкам кольцевого буфера. При евклидовом делении остаток лежит между нулём и делителем, не включая делитель.

```lm2
PositiveRemainder:
    return: int
    run:
        int:
            dividend := -7
            divisor := 3
            quotient := image.stb\stb_div_eucl(dividend divisor)
        return: dividend - quotient * divisor
```

Частное равно −3. Вычитая произведение −3 × 3 из −7, получаем индекс 2.

[`stb_div_eucl`](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6da1feb467611d74) · [Исходные данные](../../docs/core_catalog/bindings/base_stb.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/base_stb.help.lm2#L68)

**Практические примеры**

- [Уложить прямоугольники в атлас текстур](../../docs/core_catalog/bindings/help/base_stb.ru.md#scenario-stb-pack-atlas)

<a id="family-utilities-errors"></a>
### Сообщения об ошибках

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `err` | Код ошибки для spng_strerror. stbi_failure_reason не принимает аргументов и возвращает описание последнего отказа декодера. |

- [`image.spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L64693)

  **Фрагмент исходного примера:**

  ```c
  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

  if(ret)
  {
      printf("spng_encode_image() error: %s\n", spng_strerror(ret));
      goto encode_error;
  }

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L64693):**

  ```lm2
  image.libspng\spng_strerror(input_err)
  ```

  <a id="worked-capi_62a2bb3ea6e3219e"></a>
  **Пример на LMX · `spng_strerror`**

  Сохраним адрес, возвращённый `spng_strerror`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char image.libspng\spng_strerror(err)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [spng.c:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6041)

  Источник: [spng.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [LMX adapter: image.lm2:64688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64688) · [example.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_62a2bb3ea6e3219e).

  <a id="reading-method-capi_62a2bb3ea6e3219e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L76012)

  **Форма вызова [`stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L76012):**

  ```lm2
  image.stb\stbi_failure_reason()
  ```

  **Реализация в заголовке:** [stb_image.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1033) · [LMX adapter: image.lm2:76001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76001)

  Источник: [stb_image.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-530) · [LMX adapter: image.lm2:76001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9faf0fed717456d1).

  <a id="reading-method-capi_9faf0fed717456d1"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-utilities-memory"></a>
### Память и завершение работы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Завершаемый контекст или описание изображения. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Выделенная память для освобождения соответствующей библиотекой. |
| `size`, `sz`, `nelem` | Размер выделяемого блока или число элементов. |
| `file`, `line` | Место вызова для учёта выделений памяти. |

- [`image.WebPFree`](../../docs/core_catalog/bindings/image.lm2#L67992)

  Освобождает memory, возвращаемую function WebPDecode*() (из decode.h).

  **Фрагмент исходного примера:**

  ```c
  }

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
      }
      ResetCommandLineArguments(0, NULL, args);
    }
  }

  #define MAX_ARGC 16384
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPFree`](../../docs/core_catalog/bindings/image.lm2#L67992):**

  ```lm2
  image.libwebp\WebPFree(input_ptr)
  ```

  <a id="worked-capi_3cb9e938104f69fa"></a>
  **Пример на LMX · `WebPFree`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      image.libwebp\WebPFree(ptr)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `WebPFree`.

  **Реализация C:** [utils.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-230)

  Источник: [types.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-86) · [LMX adapter: image.lm2:67987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67987) · [types.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-87) · [LMX adapter: image.lm2:67987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67987)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3cb9e938104f69fa).

  <a id="reading-method-capi_3cb9e938104f69fa"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L68393)

  Выделяет 'size' byte memory. Возвращает NULL в случае ошибки. memory необходимо освободить, вызвав WebPFree(). Эта function доступна в базовой библиотеке 'libwebp'.

  **Фрагмент исходного примера:**

  ```c

  if (!ExUtilReadFileToWebPData(argv[0], &args->argv_data)) {
    return 0;
  }
  args->own_argv = 1;
  args->argv = (const char**)WebPMalloc(MAX_ARGC * sizeof(*args->argv));
  if (args->argv == NULL) {
    ExUtilDeleteCommandLineArguments(args);
    return 0;
  }

  argc = 0;
  for (cur = strtok((char*)args->argv_data.bytes, sep);
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L68393):**

  ```lm2
  image.libwebp\WebPMalloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичные function API.

  </details>

  **Реализация C:** [utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-226)

  Источник: [utils.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-224) · [types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-81) · [LMX adapter: image.lm2:68386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68386)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_07bd0548b060a900).

  <a id="reading-method-capi_07bd0548b060a900"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L64336)

  Завершите BMP перед уничтожением.

  **Форма вызова [`bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L64336):**

  ```lm2
  image.libnsbmp\bmp_finalise(input_bmp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1378)

  Источник: [libnsbmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1377) · [libnsbmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-234) · [LMX adapter: image.lm2:64331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64331)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_ddb85dd0680666f7).

  <a id="reading-method-capi_ddb85dd0680666f7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2430)

  **Форма вызова [`cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2430):**

  ```lm2
  image.cute_png\cp_free_indexed_png(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1544) · [LMX adapter: image.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2426)

  Источник: [cute_png.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-183) · [LMX adapter: image.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2426)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_abf6533300e25000).

  <a id="reading-method-capi_abf6533300e25000"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2404)

  **Форма вызова [`cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2404):**

  ```lm2
  image.cute_png\cp_free_png(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1352) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

  Источник: [cute_png.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-172) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_4f6ded70ef9f9e9e).

  <a id="reading-method-capi_4f6ded70ef9f9e9e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L64346)

  Завершите ICO перед уничтожением.

  **Форма вызова [`ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L64346):**

  ```lm2
  image.libnsbmp\ico_finalise(input_ico)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1390)

  Источник: [libnsbmp.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1389) · [libnsbmp.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-241) · [LMX adapter: image.lm2:64341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_84657458d9a27d69).

  <a id="reading-method-capi_84657458d9a27d69"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69615)

  разрушает LodePNGInfo и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

  **Форма вызова [`lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69615):**

  ```lm2
  image.lodepng\lodepng_info_cleanup(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3404)

  Источник: [lodepng.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-774) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ca76d96009c1d12e).

  <a id="reading-method-capi_ca76d96009c1d12e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69631)

  разрушает LodePNGState и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

  **Фрагмент исходного примера:**

  ```c
    free(png);

    /*use image here*/
    /*state contains extra information about the PNG such as text chunks, ...*/

    lodepng_state_cleanup(&state);
    free(image);
  }

  int main(int argc, char *argv[]) {
    const char* filename = argc > 1 ? argv[1] : "test.png";

    decodeOneStep(filename);
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69631):**

  ```lm2
  image.lodepng\lodepng_state_cleanup(input_state)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5656)

  Источник: [lodepng.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-973) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69626) · [lodepng.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-974) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69626)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_6d79e94d0697cc07).

  <a id="reading-method-capi_6d79e94d0697cc07"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.njDone`](../../docs/core_catalog/bindings/image.lm2#L70078)

  njDone: Деинициализировать NanoJPEG. Сбрасывает внутреннее состояние NanoJPEG и освобождает всю memory, выделенную NanoJPEG во время выполнения. После вызова njDone() все еще возможно декодировать другое изображение.

  **Форма вызова [`njDone`](../../docs/core_catalog/bindings/image.lm2#L70078):**

  ```lm2
  image.nanojpeg\njDone()
  ```

  **Реализация C:** [nanojpeg.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-873)

  Источник: [nanojpeg.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-167) · [nanojpeg.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-171)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_7ebc52cc054eafed).

  <a id="reading-method-capi_7ebc52cc054eafed"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L65400)

  **Фрагмент исходного примера:**

  ```c
      /* User owns the buffer after a successful call */
      free(png_buf);

  encode_error:

      spng_ctx_free(ctx);

      return ret;
  }

  const char *color_type_str(enum spng_color_type color_type)
  {
      switch(color_type)
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L65400):**

  ```lm2
  image.libspng\spng_ctx_free(input_ctx)
  ```

  **Реализация C:** [spng.c:4949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4949)

  Источник: [spng.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-444) · [LMX adapter: image.lm2:65396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65396) · [example.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c6d7dccb26ef706d).

  <a id="reading-method-capi_c6d7dccb26ef706d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L76128)

  Бесплатные возвратные значения stb_include_xxx

  **Форма вызова [`stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L76128):**

  ```lm2
  image.stb\stb_include_free(input_p)
  ```

  **Реализация в заголовке:** [stb_include.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-108) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76123)

  Источник: [stb_include.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-80) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76123) · [stb_include.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-81) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2fc037672ca2e91b).

  <a id="reading-method-capi_2fc037672ca2e91b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L75997)

  **Форма вызова [`stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L75997):**

  ```lm2
  image.stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987)

  Источник: [stb_leakcheck.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-158) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987) · [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a84a54298b712ddd).

  <a id="reading-method-capi_a84a54298b712ddd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L76051)

  **Форма вызова [`stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L76051):**

  ```lm2
  image.stb\stb_leakcheck_dumpmem()
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-128) · [LMX adapter: image.lm2:76047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76047)

  Источник: [stb_leakcheck.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-161) · [LMX adapter: image.lm2:76047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3cbc31fd45903c4e).

  <a id="reading-method-capi_3cbc31fd45903c4e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L76060)

  **Форма вызова [`stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L76060):**

  ```lm2
  image.stb\stb_leakcheck_free(input_ptr)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76056)

  Источник: [stb_leakcheck.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-160) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76056) · [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2ebc08b984b8042).

  <a id="reading-method-capi_c2ebc08b984b8042"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L75982)

  **Форма вызова [`stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L75982):**

  ```lm2
  image.stb\stb_leakcheck_malloc(input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75973)

  Источник: [stb_leakcheck.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-157) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75973) · [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_07a8956af23d230e).

  <a id="reading-method-capi_07a8956af23d230e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L74845)

  **Форма вызова [`stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L74845):**

  ```lm2
  image.stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74834)

  Источник: [stb_leakcheck.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-159) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74834) · [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74834)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe7effb7d0d8e951).

  <a id="reading-method-capi_fe7effb7d0d8e951"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L76069)

  освободите загруженное изображение -- это всего лишь free()

  **Форма вызова [`stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L76069):**

  ```lm2
  image.stb\stbi_image_free(input_retval_from_stbi_load)
  ```

  **Реализация в заголовке:** [stb_image.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1164) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76064)

  Источник: [stb_image.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-532) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76064) · [stb_image.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76064)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9f0f827715e7044d).

  <a id="reading-method-capi_9f0f827715e7044d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-utilities-contexts"></a>
### Контексты и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `lexer` | Действующий контекст PNG, изображения или сканирования текста. |
| `alloc`, `callbacks`, `rw_func`, `user` | Аллокатор, обработчики работы с изображением/потоком и пользовательские данные. |
| `in`, `insize`, `buf`, `len`, `file`, `input_stream`, `input_stream_end`, `store_length`, `string_store` | Входная память/поток и рабочее хранилище сканера. Передаваемые границы определяют доступный диапазон. |
| `option`, `flags`, `value`, `ancillary`, `critical`, `error` | Выбранная настройка, её значение и политика обработки ошибок частей PNG. |
| `w`, `h`, `width`, `height`, `ihdr`, `plte`, `profile`, `profile_size`, `row_info`, `info` | Размеры и описания изображения, палитры, профиля и текущей строки. |
| `name`, `loc`, `offs`, `size`, `where` | Имя, позиция и границы запрашиваемого или устанавливаемого элемента. |

- [`image.bmp_create`](../../docs/core_catalog/bindings/image.lm2#L64240)

  Инициализирует растровое изображение, готовое к его анализу.

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`bmp_create`](../../docs/core_catalog/bindings/image.lm2#L64240):**

  ```lm2
  image.libnsbmp\bmp_create(input_bmp input_callbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1215)

  Источник: [libnsbmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1213) · [libnsbmp.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-142) · [LMX adapter: image.lm2:64231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64231)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_34ba4595c35d5d30).

  <a id="reading-method-capi_34ba4595c35d5d30"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L64285)

  Инициализирует значок, готовый к анализу значка

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L64285):**

  ```lm2
  image.libnsbmp\ico_collection_create(input_ico input_callbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1227)

  Источник: [libnsbmp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1225) · [libnsbmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-151) · [LMX adapter: image.lm2:64276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64276)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f46fc262fa2a4665).

  <a id="reading-method-capi_f46fc262fa2a4665"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L69597)

  используйте это, чтобы снова очистить профиль после его заполнения

  **Форма вызова [`lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L69597):**

  ```lm2
  image.lodepng\lodepng_clear_icc(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3326)

  Источник: [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_d39ce62e93cd2cf2).

  <a id="reading-method-capi_d39ce62e93cd2cf2"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L68945)

  Вычислить CRC32 buffer

  **Форма вызова [`lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L68945):**

  ```lm2
  image.lodepng\lodepng_crc32(input_buf input_len)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2650)

  Источник: [lodepng.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1111) · [LMX adapter: image.lm2:68937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68937) · [lodepng.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [LMX adapter: image.lm2:68937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68937)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4cc25f757019495a).

  <a id="reading-method-capi_4cc25f757019495a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L69621)

  function инициализации, очистки и копирования для использования с этой структурой

  **Форма вызова [`lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L69621):**

  ```lm2
  image.lodepng\lodepng_info_init(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3357)

  Источник: [lodepng.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-772) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ba40e23a73f71ee1).

  <a id="reading-method-capi_ba40e23a73f71ee1"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L69502)

  Прочтите заголовок PNG, но не сами данные. Это возвращает только ту информацию, которая находится в фрагменте IHDR PNG, например ширину, высоту и type цвета. Информация помещается в field info_png LodePNGState.

  **Форма вызова [`lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L69502):**

  ```lm2
  image.lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4403)

  Источник: [lodepng.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-988) · [LMX adapter: image.lm2:69488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69488) · [lodepng.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [LMX adapter: image.lm2:69488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69488)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3b6e607ec23b22e4).

  <a id="reading-method-capi_3b6e607ec23b22e4"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L69057)

  заменяет, если существует

  **Форма вызова [`lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L69057):**

  ```lm2
  image.lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3298)

  Источник: [lodepng.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-787) · [LMX adapter: image.lm2:69045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69045) · [lodepng.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [LMX adapter: image.lm2:69045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69045)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a2bd5d6cc416f4a3).

  <a id="reading-method-capi_a2bd5d6cc416f4a3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L69637)

  function инициализации, очистки и копирования для использования с этой структурой

  **Фрагмент исходного примера:**

  ```c
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L69637):**

  ```lm2
  image.lodepng\lodepng_state_init(input_state)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5644)

  Источник: [lodepng.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-971) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69626) · [lodepng.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-972) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69626)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_30e20f4112017807).

  <a id="reading-method-capi_30e20f4112017807"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L70036)

  njGetHeight: Возвращает высоту (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetHeight() не определен.

  **Форма вызова [`njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L70036):**

  ```lm2
  image.nanojpeg\njGetHeight()
  ```

  <a id="worked-capi_37f50cffca86a3bb"></a>
  **Пример на LMX · `njGetHeight`**

  Сравним результат `njGetHeight` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := image.nanojpeg\njGetHeight(), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nanojpeg.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-912)

  Источник: [nanojpeg.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-144) · [nanojpeg.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-146)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_37f50cffca86a3bb).

  <a id="reading-method-capi_37f50cffca86a3bb"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.njGetImage`](../../docs/core_catalog/bindings/image.lm2#L70069)

  njGetImage: возвращает декодированные данные изображения. Возвращает pointer на последнее изображение. Расположение memory побайтовое, сверху вниз, без каких-либо дополнений между строками. Пиксели цветных изображений будут храниться в виде трех последовательных byte для красного, зеленого и синего каналов. Таким образом, этот format данных совместим с format файлов PGM или PPM и texture format OpenGL GL_LUMINANCE8 или GL_RGB8. Если njDecode() завершился неудачно, результат njGetImage() не определен.

  **Форма вызова [`njGetImage`](../../docs/core_catalog/bindings/image.lm2#L70069):**

  ```lm2
  image.nanojpeg\njGetImage()
  ```

  **Реализация C:** [nanojpeg.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-914)

  Источник: [nanojpeg.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-153) · [nanojpeg.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_837502caa5cd4d3b).

  <a id="reading-method-capi_837502caa5cd4d3b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L70050)

  njGetWidth: Возвращает ширину (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

  **Форма вызова [`njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L70050):**

  ```lm2
  image.nanojpeg\njGetWidth()
  ```

  **Реализация C:** [nanojpeg.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-911)

  Источник: [nanojpeg.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-140) · [nanojpeg.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_ce856e10ad48ded1).

  <a id="reading-method-capi_ce856e10ad48ded1"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.njInit`](../../docs/core_catalog/bindings/image.lm2#L70085)

  njInit: инициализировать NanoJPEG. По соображениям безопасности ее следует вызывать хотя бы один раз перед использованием любой другой function NanoJPEG.

  **Форма вызова [`njInit`](../../docs/core_catalog/bindings/image.lm2#L70085):**

  ```lm2
  image.nanojpeg\njInit()
  ```

  **Реализация C:** [nanojpeg.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-869)

  Источник: [nanojpeg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-127) · [nanojpeg.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_c0e83c8c0708b7a8).

  <a id="reading-method-capi_c0e83c8c0708b7a8"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

  <a id="scenario-more_systems_jpeg_gray"></a>
  **Декодировать серое изображение JPEG**

  Откроем из памяти JPEG размером 8 × 8 с постоянной яркостью 128. Для серого изображения декодер выдаёт один байт на пиксель.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_nanojpeg.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsJpegGray:
      return: int
      run:
          image.nanojpeg\njInit()
          standard.assert(image.nanojpeg\njDecode(@(more_systems_media.SystemsFixtures\jpeg[0]) length(more_systems_media.SystemsFixtures\jpeg)) = graphics_nanojpeg.NJ_OK())
          standard.assert(image.nanojpeg\njGetWidth() = 8 && image.nanojpeg\njGetHeight() = 8 && image.nanojpeg\njIsColor() = 0)
          standard.assert(image.nanojpeg\njGetImageSize() = 64)
          pixels :@uchar image.nanojpeg\njGetImage()
          standard.assert(pixels != 0)
          i :int 0
          while: i < 64
              standard.assert(pixels[i] = 128)
              i += 1
          image.nanojpeg\njDone()
          standard.puts("JPEG: 8x8 grey, all pixels = 128")
          return: 0
  ```

  Размер результата — 64 байта, каждый равен 128. Завершение работы освобождает внутреннее изображение декодера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.lm3&lang=ru&ref=main#line-1)

- [`image.spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L64702)

  **Фрагмент исходного примера:**

  ```c
  int ret = 0;
  spng_ctx *ctx = NULL;
  struct spng_ihdr ihdr = {0}; /* zero-initialize to set valid defaults */

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L64702):**

  ```lm2
  image.libspng\spng_ctx_new(input_flags)
  ```

  **Реализация C:** [spng.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4878)

  Источник: [spng.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [LMX adapter: image.lm2:64697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64697) · [example.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_392bf2aedb4d1f23).

  <a id="reading-method-capi_392bf2aedb4d1f23"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

  <a id="scenario-more_systems_spng_decode"></a>
  **Рассчитать буфер и декодировать PNG через libspng**

  Привяжем к контексту PNG из двух пикселей и запросим размер результата в RGBA8. Число 8 в RGBA8 означает восемь бит на канал.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_libspng.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsSpngDecode:
      return: int
      run:
          context :@image.libspng\spng_ctx image.libspng\spng_ctx_new(0)
          standard.assert(context != 0)
          standard.assert(image.libspng\spng_set_png_buffer(context @(more_systems_media.SystemsFixtures\png[0]) length(more_systems_media.SystemsFixtures\png)) = 0)
          size :size_t 0
          standard.assert(image.libspng\spng_decoded_image_size(context graphics_libspng.SPNG_FMT_RGBA8() @size) = 0 && size = 8)
          pixels :[8]uchar
          expected :[]uchar [255 0 0 255 0 255 0 128]
          standard.assert(image.libspng\spng_decode_image(context @pixels[0] 8 graphics_libspng.SPNG_FMT_RGBA8() 0) = 0)
          standard.assert(standard.memcmp(@pixels[0] @expected[0] 8) = 0)
          image.libspng\spng_ctx_free(context)
          standard.puts("libspng: 8 RGBA bytes decoded")
          return: 0
  ```

  Нужно восемь байтов. Декодирование сохраняет прозрачность зелёного пикселя и все остальные каналы; контекст освобождается отдельно от буфера приложения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.lm3&lang=ru&ref=main#line-1)

- [`image.spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L65368)

  **Форма вызова [`spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L65368):**

  ```lm2
  image.libspng\spng_ctx_new2(input_alloc input_flags)
  ```

  **Реализация C:** [spng.c:4891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4891)

  Источник: [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [LMX adapter: image.lm2:65361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65361) · [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [LMX adapter: image.lm2:65361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65361)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_88061e21f91406c0).

  <a id="reading-method-capi_88061e21f91406c0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65055)

  **Фрагмент исходного примера:**

  ```c

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65055):**

  ```lm2
  image.libspng\spng_get_ihdr(input_ctx input_ihdr)
  ```

  **Реализация C:** [spng.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5373)

  Источник: [spng.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [LMX adapter: image.lm2:65048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65048) · [example.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4a54a57ee691bae0).

  <a id="reading-method-capi_4a54a57ee691bae0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65294)

  **Форма вызова [`spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65294):**

  ```lm2
  image.libspng\spng_get_image_limits(input_ctx input_width input_height)
  ```

  **Реализация C:** [spng.c:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5150)

  Источник: [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [LMX adapter: image.lm2:65286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65286) · [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [LMX adapter: image.lm2:65286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cec89e3e64ed8afe).

  <a id="reading-method-capi_cec89e3e64ed8afe"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L65074)

  Официальные расширения

  **Форма вызова [`spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L65074):**

  ```lm2
  image.libspng\spng_get_offs(input_ctx input_offs)
  ```

  **Реализация C:** [spng.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5586)

  Источник: [spng.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-502) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65066) · [spng.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65066)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4215e13185174e81).

  <a id="reading-method-capi_4215e13185174e81"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L64801)

  **Форма вызова [`spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L64801):**

  ```lm2
  image.libspng\spng_get_option(input_ctx input_option input_value)
  ```

  **Реализация C:** [spng.c:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5285)

  Источник: [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [LMX adapter: image.lm2:64792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64792) · [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [LMX adapter: image.lm2:64792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64792)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_628c2043a9864fdc).

  <a id="reading-method-capi_628c2043a9864fdc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L65111)

  **Фрагмент исходного примера:**

  ```c
         "filter method: %u\n"
         "interlace method: %u\n",
         ihdr.compression_method, ihdr.filter_method, ihdr.interlace_method);

  struct spng_plte plte = {0};
  ret = spng_get_plte(ctx, &plte);

  if(ret && ret != SPNG_ECHUNKAVAIL)
  {
      printf("spng_get_plte() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L65111):**

  ```lm2
  image.libspng\spng_get_plte(input_ctx input_plte)
  ```

  **Реализация C:** [spng.c:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5385)

  Источник: [spng.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65104) · [example.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea9cdf54a47dfa65).

  <a id="reading-method-capi_ea9cdf54a47dfa65"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64906)

  **Фрагмент исходного примера:**

  ```c

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  png_buf = spng_get_png_buffer(ctx, &png_size, &ret);

  if(png_buf == NULL)
  {
      printf("spng_get_png_buffer() error: %s\n", spng_strerror(ret));
  }

  /* User owns the buffer after a successful call */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64906):**

  ```lm2
  image.libspng\spng_get_png_buffer(input_ctx input_len input_error)
  ```

  **Реализация C:** [spng.c:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5113)

  Источник: [spng.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [LMX adapter: image.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64897) · [example.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c452e85c0ac33785).

  <a id="reading-method-capi_c452e85c0ac33785"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L65130)

  Кодировать/декодировать

  **Фрагмент исходного примера:**

  ```c

  struct spng_row_info row_info = {0};

  do
  {
      ret = spng_get_row_info(ctx, &row_info);
      if(ret) break;

      ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
  }
  while(!ret);

  if(ret != SPNG_EOI)
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L65130):**

  ```lm2
  image.libspng\spng_get_row_info(input_ctx input_row_info)
  ```

  **Реализация C:** [spng.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4009)

  Источник: [spng.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-473) · [LMX adapter: image.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65122) · [spng.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [LMX adapter: image.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65122)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e04feba715e4063b).

  <a id="reading-method-capi_e04feba715e4063b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L64814)

  **Фрагмент исходного примера:**

  ```c
      printf("spng_ctx_new() failed\n");
      goto error;
  }

  /* Ignore and don't calculate chunk CRC's */
  spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

  /* Set memory usage limits for storing standard and unknown chunks,
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L64814):**

  ```lm2
  image.libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
  ```

  **Реализация C:** [spng.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5182)

  Источник: [spng.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [LMX adapter: image.lm2:64806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64806) · [example.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_3dbde7db46bafc02).

  <a id="reading-method-capi_3dbde7db46bafc02"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65061)

  **Фрагмент исходного примера:**

  ```c
  ihdr.height = height;
  ihdr.color_type = color_type;
  ihdr.bit_depth = bit_depth;
  /* Valid color type, bit depth combinations: https://www.w3.org/TR/2003/REC-PNG-20031110/#table111 */

  spng_set_ihdr(ctx, &ihdr);

  /* When encoding fmt is the source format */
  /* SPNG_FMT_PNG is a special value that matches the format in ihdr */
  fmt = SPNG_FMT_PNG;

  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65061):**

  ```lm2
  image.libspng\spng_set_ihdr(input_ctx input_ihdr)
  ```

  **Реализация C:** [spng.c:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5604)

  Источник: [spng.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [LMX adapter: image.lm2:65048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65048) · [example.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f0c3d40e83d63d10).

  <a id="reading-method-capi_f0c3d40e83d63d10"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65344)

  **Форма вызова [`spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65344):**

  ```lm2
  image.libspng\spng_set_image_limits(input_ctx input_width input_height)
  ```

  **Реализация C:** [spng.c:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5138)

  Источник: [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [LMX adapter: image.lm2:65336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65336) · [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [LMX adapter: image.lm2:65336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65336)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cce390d3e476e845).

  <a id="reading-method-capi_cce390d3e476e845"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L65081)

  Официальные расширения

  **Форма вызова [`spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L65081):**

  ```lm2
  image.libspng\spng_set_offs(input_ctx input_offs)
  ```

  **Реализация C:** [spng.c:6011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6011)

  Источник: [spng.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-525) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65066) · [spng.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65066)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_1faf385647f51d00).

  <a id="reading-method-capi_1faf385647f51d00"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L64787)

  **Фрагмент исходного примера:**

  ```c

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ihdr.width = width;
  ihdr.height = height;
  ihdr.color_type = color_type;
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L64787):**

  ```lm2
  image.libspng\spng_set_option(input_ctx input_option input_value)
  ```

  **Реализация C:** [spng.c:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5198)

  Источник: [spng.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [LMX adapter: image.lm2:64778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64778) · [example.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9f4f202d67e4017f).

  <a id="reading-method-capi_9f4f202d67e4017f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L65117)

  **Форма вызова [`spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L65117):**

  ```lm2
  image.libspng\spng_set_plte(input_ctx input_plte)
  ```

  **Реализация C:** [spng.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5621)

  Источник: [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65104) · [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65104)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_67e9e850aeea4636).

  <a id="reading-method-capi_67e9e850aeea4636"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64716)

  **Форма вызова [`spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64716):**

  ```lm2
  image.libspng\spng_set_png_buffer(input_ctx input_buf input_size)
  ```

  **Реализация C:** [spng.c:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5048)

  Источник: [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [LMX adapter: image.lm2:64707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64707) · [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [LMX adapter: image.lm2:64707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64707)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_552c6bea3d2b8eb0).

  <a id="reading-method-capi_552c6bea3d2b8eb0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L64840)

  **Фрагмент исходного примера:**

  ```c
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L64840):**

  ```lm2
  image.libspng\spng_set_png_file(input_ctx input_file)
  ```

  **Реализация C:** [spng.c:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5104)

  Источник: [spng.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-448) · [LMX adapter: image.lm2:64833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64833) · [example.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_134d31867d5e71c0).

  <a id="reading-method-capi_134d31867d5e71c0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L64933)

  **Форма вызова [`spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L64933):**

  ```lm2
  image.libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
  ```

  **Реализация C:** [spng.c:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5068)

  Источник: [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [LMX adapter: image.lm2:64924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64924) · [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [LMX adapter: image.lm2:64924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e907cbd398cc104f).

  <a id="reading-method-capi_e907cbd398cc104f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L65377)

  **Форма вызова [`spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L65377):**

  ```lm2
  image.libspng\spng_version_string()
  ```

  **Реализация C:** [spng.c:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6137)

  Источник: [spng.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-531) · [LMX adapter: image.lm2:65372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65372)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d9df1417cdd8fcdb).

  <a id="reading-method-capi_d9df1417cdd8fcdb"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L74907)

  эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF.

  **Форма вызова [`stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L74907):**

  ```lm2
  image.stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

  </details>

  **Реализация в заголовке:** [stb_c_lexer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-308) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74895)

  Источник: [stb_c_lexer.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-164) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74895) · [stb_c_lexer.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-172) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74895)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4b76c15cc15e2fe9).

  <a id="reading-method-capi_4b76c15cc15e2fe9"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L76155)

  эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

  **Форма вызова [`stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L76155):**

  ```lm2
  image.stb\stb_c_lexer_get_token(input_lexer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: если input_stream_end — это NULL, то входная string должна заканчиваться NUL, и разрешено использовать STB_C_LEX_USE_STDLIB для анализа чисел. Если вы хотите использовать не-NULL input_stream_end, STB_C_LEX_USE_STDLIB , необходимо установить значение N, иначе библиотека просто вернет ошибки синтаксического анализа.

  </details>

  **Реализация в заголовке:** [stb_c_lexer.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-599) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76147)

  Источник: [stb_c_lexer.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-151) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76147) · [stb_c_lexer.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-163) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1afa0594bb19df85).

  <a id="reading-method-capi_1afa0594bb19df85"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L74941)

  function API

  **Форма вызова [`stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L74941):**

  ```lm2
  image.stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
  ```

  **Реализация в заголовке:** [stb_c_lexer.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-298) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74929)

  Источник: [stb_c_lexer.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-297) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74929) · [stb_c_lexer.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-150) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_66dcdec71640afa6).

  <a id="reading-method-capi_66dcdec71640afa6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Пример на LMX · `njGetWidth`

После `njInit` успешно прочитаем JPEG размером 16 × 8. Найдём горизонтальную координату границы между половинами изображения.

```lm2
ImageCentre:
    return: int
    run:
        width :int image.nanojpeg\njGetWidth()
        return: width / 2
```

Декодер сообщает ширину 16. Правая половина начинается со столбца 8 при отсчёте от нуля.

[`njGetWidth`](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_ce856e10ad48ded1) · [Исходные данные](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L43) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L55)

**Практические примеры**

- [Декодировать серое изображение JPEG](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#scenario-more_systems_jpeg_gray)

<a id="family-utilities-source"></a>
### Сборка текста из включаемых фрагментов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Входной текст, массив фрагментов с их количеством или исходный файл. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Вставляемый текст, каталог включаемых файлов и имя исходника для директив строк. |
| `error` | Буфер сообщения об ошибке. |

- [`image.stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L74074)

  Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L74074):**

  ```lm2
  image.stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
  ```

  **Реализация в заголовке:** [stb_include.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-361) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74063)

  Источник: [stb_include.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-76) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74063) · [stb_include.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-78) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74063)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_10bb9e9335d8c255).

  <a id="reading-method-capi_10bb9e9335d8c255"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L74090)

  Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L74090):**

  ```lm2
  image.stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  <a id="worked-capi_c5643ba4d958ca38"></a>
  **Пример на LMX · `stb_include_string`**

  Сохраним адрес, возвращённый `stb_include_string`, и проверим его перед обращением к данным.

  ```lm2
  address :@char image.stb\stb_include_string(str inject path_to_includes filename_for_line_directive givenError)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [stb_include.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-266) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74079)

  Источник: [stb_include.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-70) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74079) · [stb_include.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-71) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c5643ba4d958ca38).

  <a id="reading-method-capi_c5643ba4d958ca38"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`image.stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L74299)

  Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L74299):**

  ```lm2
  image.stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  **Реализация в заголовке:** [stb_include.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-342) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74284)

  Источник: [stb_include.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-73) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74284) · [stb_include.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-74) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8d28245e2bee953e).

  <a id="reading-method-capi_8d28245e2bee953e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="family-utilities-info"></a>
### Формат изображения и выбор значка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Источник изображения: файл, ограниченный буфер или обработчики чтения с пользовательскими данными. |
| `x`, `y`, `comp` | Выходные ширина, высота и число каналов при чтении сведений об изображении. |
| `ico`, `width`, `height` | Контейнер значков и требуемый размер для выбора подходящего изображения. |

- [`image.ico_find`](../../docs/core_catalog/bindings/image.lm2#L64315)

  Находит ближайший BMP в коллекции ICO.

  **Форма вызова [`ico_find`](../../docs/core_catalog/bindings/image.lm2#L64315):**

  ```lm2
  image.libnsbmp\ico_find(input_ico input_width input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function находит BMP с размерами, максимально близкими к указанному набору, среди изображений в коллекции.

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1352)

  Источник: [libnsbmp.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1351) · [libnsbmp.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-222) · [LMX adapter: image.lm2:64306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f7586062245cbde5).

  <a id="reading-method-capi_f7586062245cbde5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info`](../../docs/core_catalog/bindings/image.lm2#L74313)

  **Форма вызова [`stbi_info`](../../docs/core_catalog/bindings/image.lm2#L74313):**

  ```lm2
  image.stb\stbi_info(input_filename input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7449) · [LMX adapter: image.lm2:74304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74304)

  Источник: [stb_image.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-564) · [LMX adapter: image.lm2:74304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74304)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_924ba7fe92dcc409).

  <a id="reading-method-capi_924ba7fe92dcc409"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L73885)

  **Форма вызова [`stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L73885):**

  ```lm2
  image.stb\stbi_info2(input_filename)
  ```

  **Реализация в заголовке:** [stb_image.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7470) · [LMX adapter: image.lm2:73880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73880)

  Источник: [stb_image.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-553) · [LMX adapter: image.lm2:73880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8ffb8d0cef572122).

  <a id="reading-method-capi_8ffb8d0cef572122"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75113)

  **Форма вызова [`stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75113):**

  ```lm2
  image.stb\stbi_info2_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7542) · [LMX adapter: image.lm2:75106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75106)

  Источник: [stb_image.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-550) · [LMX adapter: image.lm2:75106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ed6f87da2f145640).

  <a id="reading-method-capi_ed6f87da2f145640"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L76093)

  **Форма вызова [`stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L76093):**

  ```lm2
  image.stb\stbi_info2_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7484) · [LMX adapter: image.lm2:76088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76088)

  Источник: [stb_image.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-554) · [LMX adapter: image.lm2:76088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76088)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0965de590fb48fb2).

  <a id="reading-method-capi_0965de590fb48fb2"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75210)

  **Форма вызова [`stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75210):**

  ```lm2
  image.stb\stbi_info2_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7535) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75203)

  Источник: [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75203) · [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75203)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_208e4a6c1cac3d19).

  <a id="reading-method-capi_208e4a6c1cac3d19"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75129)

  **Форма вызова [`stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75129):**

  ```lm2
  image.stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7525) · [LMX adapter: image.lm2:75118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75118)

  Источник: [stb_image.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-559) · [LMX adapter: image.lm2:75118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9c7079c3f82437d7).

  <a id="reading-method-capi_9c7079c3f82437d7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L74480)

  **Форма вызова [`stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L74480):**

  ```lm2
  image.stb\stbi_info_from_file(input_f input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7459) · [LMX adapter: image.lm2:74471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74471)

  Источник: [stb_image.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-565) · [LMX adapter: image.lm2:74471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_70315afc7cd80d80).

  <a id="reading-method-capi_70315afc7cd80d80"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75227)

  получить размеры и компоненты изображения без полного декодирования (старый API)

  **Форма вызова [`stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75227):**

  ```lm2
  image.stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7518) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75215)

  Источник: [stb_image.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-557) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75215) · [stb_image.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_12797a4bed6a8c3c).

  <a id="reading-method-capi_12797a4bed6a8c3c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L73871)

  **Форма вызова [`stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L73871):**

  ```lm2
  image.stb\stbi_is_16_bit(input_filename)
  ```

  **Реализация в заголовке:** [stb_image.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7495) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73866)

  Источник: [stb_image.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-566) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3889ece2565c1dea).

  <a id="reading-method-capi_3889ece2565c1dea"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75096)

  **Форма вызова [`stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75096):**

  ```lm2
  image.stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7558) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75089)

  Источник: [stb_image.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-561) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d373e22fe50229ee).

  <a id="reading-method-capi_d373e22fe50229ee"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L76079)

  **Форма вызова [`stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L76079):**

  ```lm2
  image.stb\stbi_is_16_bit_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7505) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76074)

  Источник: [stb_image.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-567) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76074)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6360e5466c592f45).

  <a id="reading-method-capi_6360e5466c592f45"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75193)

  **Форма вызова [`stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75193):**

  ```lm2
  image.stb\stbi_is_16_bit_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7549) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186)

  Источник: [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186) · [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8bff1819179428f3).

  <a id="reading-method-capi_8bff1819179428f3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L73876)

  **Форма вызова [`stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L73876):**

  ```lm2
  image.stb\stbi_is_hdr(input_filename)
  ```

  <a id="worked-capi_5957a98128561320"></a>
  **Пример на LMX · `stbi_is_hdr`**

  Сохраним ответ `stbi_is_hdr` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := image.stb\stbi_is_hdr(filename)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [stb_image.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1592) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73866)

  Источник: [stb_image.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-523) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5957a98128561320).

  <a id="reading-method-capi_5957a98128561320"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75102)

  **Форма вызова [`stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75102):**

  ```lm2
  image.stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1619) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75089)

  Источник: [stb_image.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-520) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b9b91bed27dff0c).

  <a id="reading-method-capi_8b9b91bed27dff0c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L76084)

  **Форма вызова [`stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L76084):**

  ```lm2
  image.stb\stbi_is_hdr_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1603) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76074)

  Источник: [stb_image.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-524) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76074)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_aab5484293591037).

  <a id="reading-method-capi_aab5484293591037"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75199)

  **Форма вызова [`stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75199):**

  ```lm2
  image.stb\stbi_is_hdr_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1578) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186)

  Источник: [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186) · [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b38869fa315f23e).

  <a id="reading-method-capi_8b38869fa315f23e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="example-capi_f7586062245cbde5"></a>
#### Пример на LMX · `ico_find`

Файл значков ICO содержит изображения 16 × 16 и 32 × 32. Выберем значок для области 32 × 32.

```lm2
SelectIcon:
    icons :@image.libnsbmp\ico_collection
    return: @image.libnsbmp\bmp_image
    run:
        uint16_t:
            width := 32, height := 32
        return: image.libnsbmp\ico_find(icons width height)
```

Функция возвращает указатель на подходящее изображение внутри коллекции. Оставьте коллекцию и исходные байты доступными до конца работы со значком.

[`ico_find`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f7586062245cbde5) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L62) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L88)

**Практические примеры**

- [Декодировать пиксель BMP в RGBA](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#scenario-more_data_nsbmp_pixel)

<a id="family-utilities-keys"></a>
### Ключи строк

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `n` | Число, из которого строится строка test_<n>. Результат лежит в общей памяти функции и заменяется следующим вызовом. |

- [`image.strkey`](../../docs/core_catalog/bindings/image.lm2#L74003)

  **Форма вызова [`strkey`](../../docs/core_catalog/bindings/image.lm2#L74003):**

  ```lm2
  image.stb\strkey(input_n)
  ```

  <a id="worked-capi_106a58ff7d7712fd"></a>
  **Пример на LMX · `strkey`**

  Сохраним адрес, возвращённый `strkey`, и проверим его перед обращением к данным.

  ```lm2
  address :@char image.stb\strkey(n)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73998)

  Источник: [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73998) · [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_106a58ff7d7712fd).

  <a id="reading-method-capi_106a58ff7d7712fd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
