# Декодирование и чтение — 2

Декодирование и чтение — библиотеки MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2788) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7911) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `max_count`, `count`, `min_count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `substream` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6695)

  Считывает начало карты, возвращая количество ее элементов.

  **Форма вызова [`mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6695):**

  ```lm2
  document\binary\mpack\mpack_expect_map(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

  mpack_error_type, если значение не является картой.

  type соединений

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max() с безопасным максимальным размером.

  </details>

  **Реализация C:** [mpack-expect.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-369)

  Источник: [mpack-expect.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-367) · [mpack-expect.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-631) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2695176d71d17b37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:653 (mpack: mpack_expect_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4662)

  Считывает начало карты точного заданного размера.

  **Форма вызова [`mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4662):**

  ```lm2
  document\binary\mpack\mpack_expect_map_match(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

  mpack_error_type, если значение не является картой или его размер не соответствует заданному счетчику.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  </details>

  **Реализация C:** [mpack-expect.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-377)

  Источник: [mpack-expect.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-695) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641) · [mpack-expect.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ebcda0a4de06fc59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:709 (mpack: mpack_expect_map_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641)

- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4689)

  Считывает начало карты с количеством элементов не более `max_count`, возвращая количество элементов.

  **Форма вызова [`mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4689):**

  ```lm2
  document\binary\mpack\mpack_expect_map_max(input_reader input_max_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

  mpack_error_type, если значение не является картой или его размер превышает max_count.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  Ноль возвращается в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4674)

  Источник: [mpack-expect.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-674) · [Адаптер LMX: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4674) · [mpack-expect.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4674)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a9c8835183203dd0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:691 (mpack: mpack_expect_map_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4674)

- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4752)

  Считывает нулевой узел или начало карты с числом элементов не более max_count, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

  **Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4752):**

  ```lm2
  document\binary\mpack\mpack_expect_map_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

  mpack_error_type, если значение не равно нулю или карте.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него. Рассмотрите возможность использования mpack_expect_key_cstr() или mpack_expect_key_uint() для включения ключа; примеры см. в `docs`/expect.md.

  </details>

  **Реализация C:** [mpack-expect.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-399)

  Источник: [mpack-expect.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4728) · [mpack-expect.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4728)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_83f1122d9b0e9f9f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:756 (mpack: mpack_expect_map_max_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4728)

- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4418)

  Считывает нулевой узел или начало карты, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

  **Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4418):**

  ```lm2
  document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_e6daeed1dae0a129"></a>
  **Пример на LMX · `mpack_expect_map_or_nil`**

  Сохраним ответ `mpack_expect_map_or_nil` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_map_or_nil(reader count)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

  mpack_error_type, если значение не равно нулю или карте.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max_or_nil() с безопасным максимальным размером.

  </details>

  **Реализация C:** [mpack-expect.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-382)

  Источник: [mpack-expect.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4397) · [mpack-expect.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4397)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e6daeed1dae0a129).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:736 (mpack: mpack_expect_map_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4397)

- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4774)

  Считывает начало карты с количеством элементов в заданном диапазоне, возвращая количество элементов.

  **Форма вызова [`mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4774):**

  ```lm2
  document\binary\mpack\mpack_expect_map_range(input_reader input_min_count input_max_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

  mpack_error_type, если значение не является картой или ее размер не попадает в заданный диапазон.

  примечание: Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в/из JSON.

  min_count  возвращается в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-303)

  Источник: [mpack-expect.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4757) · [mpack-expect.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4757)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fe34f26774ae497e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:672 (mpack: mpack_expect_map_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4757)

- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8562)

  **Форма вызова [`pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8562):**

  ```lm2
  document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
  ```

  **Реализация C:** [pb_decode.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-386)

  Источник: [pb_decode.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8554)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_1695c2b640333caa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:210 (nanopb: pb_close_string_substream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8554)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `max_value`, `min_value`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6534)

  Читает подписанный int.

  **Форма вызова [`mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6534):**

  ```lm2
  document\binary\mpack\mpack_expect_int(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6528)

  Источник: [mpack-expect.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6528) · [mpack-expect.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6528)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f2bf8284f9403728).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:528 (mpack: mpack_expect_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6528)

- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3944)

  Считывает integer со знаком, гарантируя, что оно точно соответствует заданному значению.

  **Форма вызова [`mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3944):**

  ```lm2
  document\binary\mpack\mpack_expect_int_match(input_reader input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type возникает, если значение не может быть представлено как integer со знаком или если оно не совсем соответствует заданному значению.

  </details>

  **Реализация C:** [mpack-expect.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-314)

  Источник: [mpack-expect.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3937) · [mpack-expect.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3937)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a081dd9a25a06bbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:564 (mpack: mpack_expect_int_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3937)

- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3866)

  Считывает int, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3866):**

  ```lm2
  document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3858)

  Источник: [mpack-expect.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3858) · [mpack-expect.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3858)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_25ec711bdab9964b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:456 (mpack: mpack_expect_int_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3858)

- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3999)

  Считывает integer со знаком, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3999):**

  ```lm2
  document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3990)

  Источник: [mpack-expect.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:3990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3990) · [mpack-expect.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3990)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_00ca852fbe767f76).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:388 (mpack: mpack_expect_int_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3990)

- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L4120)

  Ожидает unsigned integer ключ сопоставления между 0 и count-1, помечая его как найденный в заданном array bool и возвращая его.

  **Форма вызова [`mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L4120):**

  ```lm2
  document\binary\mpack\mpack_expect_key_uint(input_reader input_found input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это помощник для переключения между ключами int на карте. Обычно он используется с перечислением для определения значений ключей. Его следует вызывать в выражении оператора switch(). Пример см. в @ref docs/expect.md.

  Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

  Если ключ не является неотрицательным integer или ключ имеет значение `count` или больше, возвращается `count` и ошибка не помечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

  см.: `docs`/expect.md

  </details>

  **Реализация C:** [mpack-expect.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-827)

  Источник: [mpack-expect.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4109) · [mpack-expect.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1443) · [Адаптер LMX: document.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4109)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ffe428eb0d09b6d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1443 (mpack: mpack_expect_key_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1443) · [Адаптер LMX: document.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4109)

- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6723)

  Считывает double как необработанный uint64_t. Базовое значение должно быть double, а не float или integer.

  **Форма вызова [`mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6723):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_double(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не double.

  </details>

  **Реализация C:** [mpack-expect.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-250)

  Источник: [mpack-expect.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717) · [mpack-expect.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2d6645d0c452875a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:212 (mpack: mpack_expect_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717)

- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6701)

  Считывает float как необработанный uint32_t. Базовое значение должно быть float, а не double или integer.

  **Форма вызова [`mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6701):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_float(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не float.

  </details>

  **Реализация C:** [mpack-expect.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-240)

  Источник: [mpack-expect.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677) · [mpack-expect.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a4c9af48cacde3dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:202 (mpack: mpack_expect_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6673)

  Считывает 16-битное integer без знака.

  **Форма вызова [`mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6673):**

  ```lm2
  document\binary\mpack\mpack_expect_u16(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-89)

  Источник: [mpack-expect.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:6667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6667) · [mpack-expect.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:6667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6667)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_09bab1f53ec43ac3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:87 (mpack: mpack_expect_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:6667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6667)

- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4622)

  Считывает 16-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

  **Форма вызова [`mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4622):**

  ```lm2
  document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

  Источник: [mpack-expect.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_47fd46011a639476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:300 (mpack: mpack_expect_u16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4636)

  Считывает 16-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4636):**

  ```lm2
  document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-287)

  Источник: [mpack-expect.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:4627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4627) · [mpack-expect.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:4627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4627)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4bac13dc6229960b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:242 (mpack: mpack_expect_u16_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:4627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4627)

- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6713)

  Считывает 32-битное integer без знака.

  **Форма вызова [`mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6713):**

  ```lm2
  document\binary\mpack\mpack_expect_u32(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-102)

  Источник: [mpack-expect.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677) · [mpack-expect.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_75d3b006576e23e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:97 (mpack: mpack_expect_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4701)

  Считывает 32-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

  **Форма вызова [`mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4701):**

  ```lm2
  document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4693)

  Источник: [mpack-expect.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4693) · [mpack-expect.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4693)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_84737ce81f332b69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:312 (mpack: mpack_expect_u32_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4693)

- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4787)

  Считывает 32-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4787):**

  ```lm2
  document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-288)

  Источник: [mpack-expect.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:4778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4778) · [mpack-expect.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:4778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f72275830625a29c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:252 (mpack: mpack_expect_u32_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:4778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4778)

- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6729)

  Считывает 64-битное integer без знака.

  **Форма вызова [`mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6729):**

  ```lm2
  document\binary\mpack\mpack_expect_u64(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-115)

  Источник: [mpack-expect.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717) · [mpack-expect.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a84ea7f7ebec7c62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:107 (mpack: mpack_expect_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:6717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6717)

- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4800)

  Считывает 64-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

  **Форма вызова [`mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4800):**

  ```lm2
  document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4792)

  Источник: [mpack-expect.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4792) · [mpack-expect.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b750c55b3350c29e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:324 (mpack: mpack_expect_u64_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4792)

- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4825)

  Считывает 64-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4825):**

  ```lm2
  document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-289)

  Источник: [mpack-expect.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4816) · [mpack-expect.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4816)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f7491fc550158fc5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:262 (mpack: mpack_expect_u64_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4816)

- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6739)

  Считывает 8-битное unsigned integer.

  **Форма вызова [`mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6739):**

  ```lm2
  document\binary\mpack\mpack_expect_u8(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

  Возвращает ноль в случае возникновения ошибки.

  Основные числовые function

  </details>

  **Реализация C:** [mpack-expect.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-76)

  Источник: [mpack-expect.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-74) · [mpack-expect.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6733)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d570d5884efe3c5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:77 (mpack: mpack_expect_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6733)

- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4838)

  Считывает 8-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

  **Форма вызова [`mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4838):**

  ```lm2
  document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4830)

  Источник: [mpack-expect.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4830) · [mpack-expect.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4830)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6403a3d0fc9843b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:288 (mpack: mpack_expect_u8_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4830)

- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4852)

  Считывает 8-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4852):**

  ```lm2
  document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-286)

  Источник: [mpack-expect.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4843) · [mpack-expect.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4843)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9054a6c98d5921b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:232 (mpack: mpack_expect_u8_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4843)

- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6663)

  Считывает unsigned int.

  **Форма вызова [`mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6663):**

  ```lm2
  document\binary\mpack\mpack_expect_uint(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6657)

  Источник: [mpack-expect.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6657) · [mpack-expect.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6657)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc299a26c547ba2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:509 (mpack: mpack_expect_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6657)

- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4811)

  Считывает integer без знака, гарантируя, что оно точно соответствует заданному значению.

  **Форма вызова [`mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4811):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type возникает, если значение не может быть представлено как integer без знака или если оно не совсем соответствует заданному значению.

  function сопоставления чисел

  </details>

  **Реализация C:** [mpack-expect.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-309)

  Источник: [mpack-expect.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-307) · [mpack-expect.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:4804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4804)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_628b53b4d678f805).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:556 (mpack: mpack_expect_uint_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-556) · [Адаптер LMX: document.lm2:4804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4804)

- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4609)

  Считывает unsigned integer, гарантируя, что оно не превышает `max_value.`.

  **Форма вызова [`mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4609):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4601)

  Источник: [mpack-expect.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4601) · [mpack-expect.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4601)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_02a4967853584783).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:336 (mpack: mpack_expect_uint_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4601)

- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4866)

  Считывает integer без знака, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4866):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4857)

  Источник: [mpack-expect.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4857) · [mpack-expect.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4857)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9304db0c9d430523).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:272 (mpack: mpack_expect_uint_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4857)

- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2824)

  **Форма вызова [`mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2824):**

  ```lm2
  document\binary\mpack\mpack_load_double(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2819)

  Источник: [mpack-common.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2819)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ac084f2e86f8c33d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:961 (mpack: mpack_load_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2819)

- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2833)

  **Форма вызова [`mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2833):**

  ```lm2
  document\binary\mpack\mpack_load_float(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2828)

  Источник: [mpack-common.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2828)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d6ad5b8b18ae7ae7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:948 (mpack: mpack_load_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2828)

- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2878)

  **Форма вызова [`mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2878):**

  ```lm2
  document\binary\mpack\mpack_load_u16(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2873)

  Источник: [mpack-common.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2873)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ee5b3617036a9f8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:851 (mpack: mpack_load_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2873)

- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2887)

  **Форма вызова [`mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2887):**

  ```lm2
  document\binary\mpack\mpack_load_u32(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2882)

  Источник: [mpack-common.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2882)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fabc9d138d370636).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:862 (mpack: mpack_load_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2882)

- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2896)

  **Форма вызова [`mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2896):**

  ```lm2
  document\binary\mpack\mpack_load_u64(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2891)

  Источник: [mpack-common.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2891)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ea2de03725d4048e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:875 (mpack: mpack_load_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2891)

- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2907)

  Помощники для выполнения невыровненных сетевых загрузок и сохранений по произвольным address. Встроенные функции подкачки byte используются, если они доступны и повышают производительность.

  **Форма вызова [`mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2907):**

  ```lm2
  document\binary\mpack\mpack_load_u8(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Они останутся общедоступными в API, поэтому не стесняйтесь использовать их для других целей, но они недокументированы.

  </details>

  **Реализация в заголовке:** [mpack-common.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2900)

  Источник: [mpack-common.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-838) · [Адаптер LMX: document.lm2:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2900) · [mpack-common.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2900)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_64e6d84257f9a2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:847 (mpack: mpack_load_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2900)

- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/document.lm2#L3005)

  Устарело.

  **Форма вызова [`mpack_print`](../../docs/core_catalog/bindings/document.lm2#L3005):**

  ```lm2
  document\binary\mpack\mpack_print(input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_print_data_to_stdout().

  </details>

  **Реализация в заголовке:** [mpack-reader.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-879) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998)

  Источник: [mpack-reader.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998) · [mpack-reader.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-879) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5adc8578eaba33c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3086)

  Преобразует большой двоичный объект MessagePack в string псевдо-JSON для целей отладки, помещая результат в заданный buffer с нулевым завершающим элементом.

  **Форма вызова [`mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3086):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_buffer(input_data input_data_size input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-reader.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1221)

  Источник: [mpack-reader.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-830) · [Адаптер LMX: document.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3074) · [mpack-reader.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3074)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0dfc6ec159c6765e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3055)

  Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

  **Форма вызова [`mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3055):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Никакой нуль-терминатор или конечная новая строка не будут записаны.

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-reader.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1240)

  Источник: [mpack-reader.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-842) · [Адаптер LMX: document.lm2:3043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3043) · [mpack-reader.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:3043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e4ff647658d9177c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L3069)

  Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно печатает его в заданный файл.

  **Форма вызова [`mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L3069):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
  ```

  **Реализация C:** [mpack-reader.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1252)

  Источник: [mpack-reader.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-853) · [Адаптер LMX: document.lm2:3060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3060) · [mpack-reader.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-857) · [Адаптер LMX: document.lm2:3060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3060)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ec8e994b6b825516).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L3012)

  Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

  **Форма вызова [`mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L3012):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
  ```

  **Реализация в заголовке:** [mpack-reader.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-863) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998)

  Источник: [mpack-reader.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-859) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998) · [mpack-reader.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-863) · [Адаптер LMX: document.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2998)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1f760cb728faa6ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3519)

  Преобразует MessagePack, содержащийся в заданном `FILE*`, в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

  **Форма вызова [`mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3519):**

  ```lm2
  document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
  ```

  **Реализация C:** [mpack-reader.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1269)

  Источник: [mpack-reader.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-867) · [Адаптер LMX: document.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3509) · [mpack-reader.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-872) · [Адаптер LMX: document.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3509)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_de464fa28dbcde42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L8157)

  Декодируйте значение bool в format varint.

  **Форма вызова [`pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L8157):**

  ```lm2
  document\binary\nanopb\pb_decode_bool(input_stream input_dest)
  ```

  <a id="worked-capi_d09f8c7bad46bb3c"></a>
  **Пример на LMX · `pb_decode_bool`**

  Сохраним ответ `pb_decode_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\nanopb\pb_decode_bool(stream dest)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полевые декодеры

  </details>

  **Реализация C:** [pb_decode.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1450)

  Источник: [pb_decode.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1448) · [pb_decode.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:8148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_d09f8c7bad46bb3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:183 (nanopb: pb_decode_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:8148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8148)

- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L8129)

  Декодируйте значение double в переменную float.

  **Форма вызова [`pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L8129):**

  ```lm2
  document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1767)

  Источник: [pb_decode.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120) · [pb_decode.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_ec49aebf299e2229).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:205 (nanopb: pb_decode_double_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120)

- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8143)

  Декодируйте integer в format зигзагообразного сваринта. Это работает для sint32 и sint64.

  **Форма вызова [`pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8143):**

  ```lm2
  document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1460)

  Источник: [pb_decode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:8134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134) · [pb_decode.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:8134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_d9aadb871499d889).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:188 (nanopb: pb_decode_svarint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:8134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)

- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L8235)

  Декодируйте integer в format varint. Это работает для type field enum, int32, int64, uint32 и uint64.

  **Форма вызова [`pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L8235):**

  ```lm2
  document\binary\nanopb\pb_decode_varint(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-246)

  Источник: [pb_decode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8226) · [pb_decode.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_d4b0434a59cbbe38).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:173 (nanopb: pb_decode_varint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8226)

- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L8221)

  Декодируйте integer в format varint. Это работает для type field enum, int32 и uint32.

  **Форма вызова [`pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L8221):**

  ```lm2
  document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-240)

  Источник: [pb_decode.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8212) · [pb_decode.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8212)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_332269acbc6c4581).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:180 (nanopb: pb_decode_varint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8212)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `substream`, `wire_type`, `eof` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3755)

  Ожидает ключ сопоставления string, соответствующий одной из string в заданном списке ключей, помечая его как найденный в заданном array bool и возвращая его index.

  **Форма вызова [`mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3755):**

  ```lm2
  document\binary\mpack\mpack_expect_key_cstr(input_reader input_keys input_found input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это помощник для переключения между строковыми ключами на карте. Обычно он используется с перечислением, имена которого соответствуют string в array, для определения ключевых index. Его следует вызывать в выражении оператора switch(). См. пример `docs`/expect.md.

  Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

  Если ключ не распознан, возвращается счетчик и ошибка не отмечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

  Максимальная длина ключа равна размеру buffer (ключи считываются на месте).

  см.: `docs`/expect.md

  </details>

  **Реализация C:** [mpack-expect.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-863)

  Источник: [mpack-expect.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1445) · [Адаптер LMX: document.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3742) · [mpack-expect.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3742)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_728bef234dd6cd2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1471 (mpack: mpack_expect_key_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3742)

- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6791)

  Считывает ноль, повышая `mpack_error_type`, если значение не равно нулю.

  **Форма вызова [`mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6791):**

  ```lm2
  document\binary\mpack\mpack_expect_nil(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Другие основные type

  </details>

  **Реализация C:** [mpack-expect.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-322)

  Источник: [mpack-expect.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-320) · [mpack-expect.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6743)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8e8b572be8ba15ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:578 (mpack: mpack_expect_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-578) · [Адаптер LMX: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6743)

- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6707)

  Считывает начало string, возвращая ее размер в byte.

  **Форма вызова [`mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6707):**

  ```lm2
  document\binary\mpack\mpack_expect_str(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). mpack_done_str() , который должен вызываться после того, как все byte будут прочитаны.

  В string разрешены byte NUL, проверки кодировки не выполняются.

  mpack_error_type возникает, если значение не является string.

  function Str, Bin и Ext

  </details>

  **Реализация C:** [mpack-expect.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-491)

  Источник: [mpack-expect.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-489) · [mpack-expect.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_53a88264dfa354b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:936 (mpack: mpack_expect_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6677)

- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L4163)

  Считывает string не более заданного размера, записывает ее в заданный buffer и возвращает ее размер в byte.

  **Форма вызова [`mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L4163):**

  ```lm2
  document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не добавляет нулевой терминатор! Используйте mpack_expect_cstr(), чтобы добавить нулевой терминатор.

  В string разрешены byte NUL, проверки кодировки не выполняются.

  </details>

  **Реализация C:** [mpack-expect.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-522)

  Источник: [mpack-expect.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153) · [mpack-expect.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-947) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_af21388162d283a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:947 (mpack: mpack_expect_str_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-947) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153)

- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4670)

  Считывает начало string, вызывая ошибку, если ее длина не равна точно заданному количеству byte (без учета null terminator-терминатора).

  **Форма вызова [`mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4670):**

  ```lm2
  document\binary\mpack\mpack_expect_str_length(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является string или если его длина не совпадает.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641)

  Источник: [mpack-expect.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641) · [mpack-expect.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b74af754eae42b81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:997 (mpack: mpack_expect_str_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4641)

- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3823)

  Считывает string, гарантируя, что она точно соответствует заданной string.

  **Форма вызова [`mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3823):**

  ```lm2
  document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

  </details>

  **Реализация C:** [mpack-expect.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-688)

  Источник: [mpack-expect.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1002) · [Адаптер LMX: document.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3814) · [mpack-expect.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1008) · [Адаптер LMX: document.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3814)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bae4a17def543ac5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1008 (mpack: mpack_expect_str_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1008) · [Адаптер LMX: document.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3814)

- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4723)

  Считывает начало string, вызывая ошибку, если ее длина не превышает заданного количества byte (не включая нуль-терминатор).

  **Форма вызова [`mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4723):**

  ```lm2
  document\binary\mpack\mpack_expect_str_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type Если значение не является string.
  mpack_error_too_big Если длина string в byte превышает заданный максимальный размер.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4705)

  Источник: [mpack-expect.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4705) · [mpack-expect.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4705)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_566153917c9bf9ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:977 (mpack: mpack_expect_str_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4705)

- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L4092)

  Считывает заголовок object MessagePack (тег MPack), ожидая, что он точно соответствует данному тегу.

  **Форма вызова [`mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L4092):**

  ```lm2
  document\binary\mpack\mpack_expect_tag(input_reader input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

  mpack_error_type, если тег не соответствует

  см.: mpack_read_bytes()
  см.: mpack_done_array()
  см.: mpack_done_map()
  см.: mpack_done_str()
  см.: mpack_done_bin()
  см.: mpack_done_ext()

  </details>

  **Реализация C:** [mpack-expect.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-710)

  Источник: [mpack-expect.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1330) · [Адаптер LMX: document.lm2:4085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4085) · [mpack-expect.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:4085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4085)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5fa7a2d8d2b5f434).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1347 (mpack: mpack_expect_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:4085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4085)

- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4210)

  Считывает string в заданный buffer, проверяет, является ли она допустимой string UTF-8  без символов NUL, и добавляет в конец нулевой знак завершения.

  **Форма вызова [`mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4210):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

  Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
  Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

  </details>

  **Реализация C:** [mpack-expect.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-626)

  Источник: [mpack-expect.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1019) · [Адаптер LMX: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4190) · [mpack-expect.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4190)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fe8a49510e768682).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1030 (mpack: mpack_expect_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4190)

- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4533)

  Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет ее правильность UTF-8  без null terminator и добавляет нулевой терминатор в конец. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

  **Форма вызова [`mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4533):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8_cstr_alloc(input_reader input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Длина string в byte, не включая нулевой знак-терминатор, будет записана в размер.

  Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

  Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен). Если вам нужен нулевой терминатор.

  mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
  mpack_error_type Если значение не является string или содержит недопустимый UTF-8  или null terminator.

  </details>

  **Реализация C:** [mpack-expect.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-674)

  Источник: [mpack-expect.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1047) · [Адаптер LMX: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4512) · [mpack-expect.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1069) · [Адаптер LMX: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4512)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_56d5a1ef07d611bb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1069 (mpack: mpack_expect_utf8_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1069) · [Адаптер LMX: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4512)

- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6617)

  Анализирует следующий заголовок object MessagePack (тег MPack), не перемещая средство чтения.

  **Форма вызова [`mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6617):**

  ```lm2
  document\binary\mpack\mpack_peek_tag(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  см.: mpack_read_tag()
  см.: mpack_discard()

  </details>

  **Реализация C:** [mpack-reader.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-976)

  Источник: [mpack-reader.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6611) · [mpack-reader.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6611)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_863d677abecce32f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4236)

  Считывает byte из string, двоичного object или object расширения, копируя их в заданный buffer.

  **Форма вызова [`mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4236):**

  ```lm2
  document\binary\mpack\mpack_read_bytes(input_reader input_p input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

  В случае возникновения ошибки содержимое buffer не определено.

  Это можно вызывать несколько раз для одной строки, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

  </details>

  **Реализация C:** [mpack-reader.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-441)

  Источник: [mpack-reader.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227) · [mpack-reader.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_675fd5820161b808).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4496)

  Считывает byte из string, двоичного object большого двоичного object или object расширения, выделяя для них память и возвращая выделенный pointer.

  **Форма вызова [`mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4496):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
  ```

  <a id="worked-capi_a1ec6f051041eb91"></a>
  **Пример на LMX · `mpack_read_bytes_alloc`**

  Сохраним адрес, возвращённый `mpack_read_bytes_alloc`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := document\binary\mpack\mpack_read_bytes_alloc(reader count)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  Возвращает NULL, если возникает какая-либо ошибка или счетчик равен нулю.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:4487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4487)

  Источник: [mpack-reader.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:4487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4487) · [mpack-reader.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:4487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4487)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a1ec6f051041eb91).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4561)

  При этом можно дополнительно добавить нулевой терминатор, но при этом не проверяется, содержат ли данные null terminator. Это необходимо сделать отдельно в function чтения cstring (возможно, как часть проверки UTF-8 ).

  **Форма вызова [`mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4561):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
  ```

  **Реализация C:** [mpack-reader.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-508)

  Источник: [mpack-reader.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4550) · [mpack-reader.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-609) · [Адаптер LMX: document.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4550)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a4699eac5684a223).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4432)

  Считывает byte из string, двоичного object или object расширения прямо в buffer. Это можно использовать, чтобы избежать копирования данных.

  **Форма вызова [`mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4432):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_inplace(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

  Если byte взяты из string, string не завершается нулем! Используйте mpack_read_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

  Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

  При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли небольшой размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

  Это можно вызывать несколько раз для одной string, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

  NULL возвращается, если считыватель находится в состоянии ошибки.

  mpack_error_too_big, если запрошенный размер больше размера buffer

  см.: mpack_should_read_bytes_inplace()

  </details>

  **Реализация C:** [mpack-reader.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-564)

  Источник: [mpack-reader.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4423) · [mpack-reader.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-656) · [Адаптер LMX: document.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4423)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b39737ed81988f2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4270)

  Считывает byte из string, проверяет, что string не содержит byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

  **Форма вызова [`mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4270):**

  ```lm2
  document\binary\mpack\mpack_read_cstr(input_reader input_buf input_buffer_size input_byte_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

  Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

  Если произойдет ошибка, buffer будет содержать пустую string.

  mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит null terminator.

  Примечание. Если вы знаете, что object будет string до его чтения, настоятельно рекомендуется вместо этого использовать mpack_expect_cstr().
  В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_cstr(), если это string.

  см.: mpack_peek_tag()
  см.: mpack_expect_cstr()
  см.: mpack_expect_utf8_cstr()

  </details>

  **Реализация C:** [mpack-reader.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-476)

  Источник: [mpack-reader.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:4258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4258) · [mpack-reader.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:4258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9615a53f959fe922).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4253)

  Считывает счетчик byte в p. Используется, когда в buffer осталось недостаточно byte для чтения.

  **Форма вызова [`mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4253):**

  ```lm2
  document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
  ```

  **Реализация C:** [mpack-reader.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-294)

  Источник: [mpack-reader.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-292) · [mpack-reader.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41edf4a40ada7cae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6623)

  Считывает заголовок object MessagePack (тег MPack).

  **Форма вызова [`mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6623):**

  ```lm2
  document\binary\mpack\mpack_read_tag(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

  Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

  Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

  см.: mpack_read_bytes()
  см.: mpack_done_array()
  см.: mpack_done_map()
  см.: mpack_done_str()
  см.: mpack_done_bin()
  см.: mpack_done_ext()

  </details>

  **Реализация C:** [mpack-reader.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-933)

  Источник: [mpack-reader.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6611) · [mpack-reader.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6611)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_927f3a2034dcf784).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4281)

  Считывает byte из string, проверяет, что string действительна UTF-8  без byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

  **Форма вызова [`mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4281):**

  ```lm2
  document\binary\mpack\mpack_read_utf8_cstr(input_reader input_buf input_buffer_size input_byte_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

  Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

  Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с null terminator.

  Если произойдет ошибка, buffer будет содержать пустую string.

  mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит недопустимый UTF-8  или null terminator.

  Примечание. Если вы знаете, что object будет string, прежде чем читать его, настоятельно рекомендуется вместо этого использовать mpack_expect_utf8_cstr().
  В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_utf8_cstr(), если это string.

  см.: mpack_peek_tag()
  см.: mpack_expect_utf8_cstr()

  </details>

  **Реализация C:** [mpack-reader.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-486)

  Источник: [mpack-reader.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:4258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4258) · [mpack-reader.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:4258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7bb9e3119a3a22ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6653)

  Возвращает пользовательский context для callback чтения.

  **Форма вызова [`mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6653):**

  ```lm2
  document\binary\mpack\mpack_reader_context(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_reader_set_context
  см.: mpack_reader_set_fill
  см.: mpack_reader_set_skip

  </details>

  **Реализация в заголовке:** [mpack-reader.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6647)

  Источник: [mpack-reader.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:6647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6647) · [mpack-reader.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6647)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d54be581eb873cb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6591)

  Очищает программу чтения MPack, гарантируя, что все составные элементы будут полностью прочитаны. Возвращает окончательное состояние ошибки считывателя.

  **Форма вызова [`mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6591):**

  ```lm2
  document\binary\mpack\mpack_reader_destroy(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет подтверждено в режиме отслеживания, если считыватель не находится в состоянии ошибки и имеет какие-либо незавершенные чтения. Если вы хотите отменить чтение в середине документа, вам необходимо пометить ошибку в считывателе перед его уничтожением (например, mpack_error_data).

  см.: mpack_read_tag()
  см.: mpack_reader_flag_error()
  см.: mpack_error_data

  </details>

  **Реализация C:** [mpack-reader.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-185)

  Источник: [mpack-reader.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584) · [mpack-reader.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f0a8fe877c8a9bdb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4476)

  **Форма вызова [`mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4476):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
  ```

  Источник: [mpack-reader.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_455c9ae42eac5e70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L4132)

  Устанавливает пользовательский pointer для передачи в callback средства чтения, такие как заполнение или удаление.

  **Форма вызова [`mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L4132):**

  ```lm2
  document\binary\mpack\mpack_reader_set_context(input_reader input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_reader_context()

  </details>

  **Реализация в заголовке:** [mpack-reader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4125)

  Источник: [mpack-reader.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4125) · [mpack-reader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4125)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8e4db64feb283ff9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4451)

  **Форма вызова [`mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4451):**

  ```lm2
  document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
  ```

  **Реализация в заголовке:** [mpack-reader.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4444)

  Источник: [mpack-reader.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4444)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4de283f9ad930ecc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4457)

  **Форма вызова [`mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4457):**

  ```lm2
  document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
  ```

  **Реализация в заголовке:** [mpack-reader.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4444)

  Источник: [mpack-reader.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4444)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c31a2eef012734fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4483)

  Возвращает true, если прочитать заданное количество byte на месте — хорошая идея.

  **Форма вызова [`mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4483):**

  ```lm2
  document\binary\mpack\mpack_should_read_bytes_inplace(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если чтение будет больше, чем некоторая небольшая часть размера buffer, это вернет false, чтобы избежать перетасовки слишком большого количества данных туда и обратно в buffer.

  Используйте это, если вы ожидаете данные произвольного размера и хотите, чтобы чтение на месте было максимально эффективным, когда это возможно, но вернетесь к обычному чтению, если данные слишком велики.

  см.: mpack_read_bytes_inplace()

  </details>

  **Реализация в заголовке:** [mpack-reader.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461)

  Источник: [mpack-reader.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-694) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461) · [mpack-reader.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c61408ee6c15329f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4508)

  Пропускает byte из базового stream. Используется только для пропуска содержимого string, двоичного object или object расширения.

  **Форма вызова [`mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4508):**

  ```lm2
  document\binary\mpack\mpack_skip_bytes(input_reader input_count)
  ```

  **Реализация C:** [mpack-reader.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-395)

  Источник: [mpack-reader.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4500) · [mpack-reader.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-497) · [Адаптер LMX: document.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4500)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8a3379c356e9cefb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L8207)

  Раскодируйте тег для следующего field в stream. Указывает type провода и тег field. В конце сообщения возвращает false и присваивает eof значение true.

  **Форма вызова [`pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L8207):**

  ```lm2
  document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
  ```

  **Реализация C:** [pb_decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-294)

  Источник: [pb_decode.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:8193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8193) · [pb_decode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8193)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_bc02e1b443fd3ecf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:165 (nanopb: pb_decode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8193)

- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7933)

  Создайте input stream для чтения из buffer memory.

  **Форма вызова [`pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7933):**

  ```lm2
  document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  msglen должна быть фактической длиной сообщения, а не полным размером выделенного buffer.

  В качестве альтернативы вы можете использовать собственный stream, который читается непосредственно, например.
  файл или сетевой socket.

  </details>

  **Реализация C:** [pb_decode.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-143)

  Источник: [pb_decode.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:7925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7925) · [pb_decode.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:7925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7925)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_749724f6a09cbfc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:151 (nanopb: pb_istream_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:7925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7925)

- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8570)

  Создайте подпоток ограниченной длины для чтения field PB_WT_STRING.

  **Форма вызова [`pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8570):**

  ```lm2
  document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Декодировать длину string из stream и вернуть подпоток ограниченной длины.
  Не забудьте закрыть подпоток с помощью pb_close_string_substream().

  </details>

  **Реализация C:** [pb_decode.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-365)

  Источник: [pb_decode.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-362) · [pb_decode.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8554)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_310818ad93097060).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:209 (nanopb: pb_make_string_substream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8554)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6633)

  Считывает метку времени.

  **Форма вызова [`mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6633):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-expect.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-345)

  Источник: [mpack-expect.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-607) · [Адаптер LMX: document.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6627) · [mpack-expect.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6627)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e1b2d28b4599b0a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:612 (mpack: mpack_expect_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6627)

- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6570)

  Считывает метку времени в секундах, усекая наносекунды (если есть).

  **Форма вызова [`mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6570):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-expect.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-361)

  Источник: [mpack-expect.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6558) · [mpack-expect.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6558)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3fc710510143c7a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:619 (mpack: mpack_expect_timestamp_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6558)

- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6797)

  Считывает boolean значение, повышая `mpack_error_type`, если его значение не `true.`.

  **Форма вызова [`mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6797):**

  ```lm2
  document\binary\mpack\mpack_expect_true(input_reader)
  ```

  **Реализация C:** [mpack-expect.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-334)

  Источник: [mpack-expect.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-587) · [Адаптер LMX: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6743) · [mpack-expect.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6743)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_79f2e7587c7af157).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:590 (mpack: mpack_expect_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6743)

- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L4171)

  Считывает string в заданный buffer, проверяя, что она является допустимой string UTF-8 , и возвращает ее размер в byte.

  **Форма вызова [`mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L4171):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8(input_reader input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не добавляет нулевой терминатор! Используйте mpack_expect_utf8_cstr(), чтобы добавить нулевой терминатор.

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  В string разрешены byte NUL (как и в UTF-8.)

  . Поднимает mpack_error_too_big, если для string недостаточно места.
  Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

  </details>

  **Реализация C:** [mpack-expect.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-542)

  Источник: [mpack-expect.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153) · [mpack-expect.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d6ca39c32a2b0212).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:964 (mpack: mpack_expect_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4153)

- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2842)

  **Форма вызова [`mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2842):**

  ```lm2
  document\binary\mpack\mpack_load_i16(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2837)

  Источник: [mpack-common.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2837)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ea1d35da5185199d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:939 (mpack: mpack_load_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2837)

- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2851)

  **Форма вызова [`mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2851):**

  ```lm2
  document\binary\mpack\mpack_load_i32(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2846)

  Источник: [mpack-common.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2846)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_81dc0dbe66d1c079).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:940 (mpack: mpack_load_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2846)

- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2860)

  **Форма вызова [`mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2860):**

  ```lm2
  document\binary\mpack\mpack_load_i64(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2855)

  Источник: [mpack-common.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2855)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_807438a07dbf2212).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:941 (mpack: mpack_load_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2855)

- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2869)

  **Форма вызова [`mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2869):**

  ```lm2
  document\binary\mpack\mpack_load_i8(input_p)
  ```

  **Реализация в заголовке:** [mpack-common.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2864)

  Источник: [mpack-common.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2864)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_596d455ce88dd80c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:938 (mpack: mpack_load_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2864)

- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4245)

  Считывает счетчик byte в p, откладывая выполнение mpack_read_native_straddle(), если требуется больше byte, чем доступно в buffer.

  **Форма вызова [`mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4245):**

  ```lm2
  document\binary\mpack\mpack_read_native(input_reader input_p input_count)
  ```

  **Реализация в заголовке:** [mpack-reader.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-918) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227)

  Источник: [mpack-reader.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-916) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227) · [mpack-reader.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-918) · [Адаптер LMX: document.lm2:4227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f6cc7b7f97944949).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4545)

  Считывает метку времени, содержащуюся в object ext заданного размера, закрывая type ext.

  **Форма вызова [`mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4545):**

  ```lm2
  document\binary\mpack\mpack_read_timestamp(input_reader input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object ext типа ext `MPACK_EXTTYPE_TIMESTAMP` должен быть открыт вызовом, например. mpack_read_tag() или mpack_expect_ext().

  Вы не должны вызывать mpack_done_ext() после этого вызова. object ext timestamp может содержать только одно значение timestamp, поэтому он автоматически вызывает mpack_done_ext().

  mpack_error_invalid, если размер не входит в число поддерживаемых размеров метки времени или если наносекунды выходят за пределы допустимого диапазона.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-reader.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1035)

  Источник: [mpack-reader.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-713) · [Адаптер LMX: document.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4537) · [mpack-reader.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-729) · [Адаптер LMX: document.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fdf53eb3fd9766f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4223)

  Считывает byte из string, проверяет правильность string UTF-8,  и копирует byte в заданный buffer.

  **Форма вызова [`mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4223):**

  ```lm2
  document\binary\mpack\mpack_read_utf8(input_reader input_p input_byte_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

  Указанное количество byte должно соответствовать полному размеру string, возвращаемой тегом или function ожидания. Вы должны убедиться, что buffer соответствует данным.

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  В случае возникновения ошибки содержимое buffer не определено.

  В отличие от mpack_read_bytes(), его нельзя использовать для чтения данных частями (поскольку это может разделить byte UTF-8  символа, и программа чтения не отслеживает состояние декодирования UTF-8  между чтениями).

  mpack_error_type, если string содержит недопустимый UTF-8..

  </details>

  **Реализация C:** [mpack-reader.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-447)

  Источник: [mpack-reader.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4214) · [mpack-reader.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cf8a083eca503f7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4440)

  Считывает byte из string в buffer и проверяет их корректность. UTF-8. Это можно использовать, чтобы избежать копирования данных.

  **Форма вызова [`mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4440):**

  ```lm2
  document\binary\mpack\mpack_read_utf8_inplace(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

  string не заканчивается нулем! Используйте mpack_read_utf8_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

  Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

  При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли малый размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  В отличие от mpack_read_bytes_inplace(), его нельзя использовать для чтения данных по частям (поскольку это может разделить byte UTF-8  символа, и средство чтения не отслеживает состояние декодирования UTF-8  между чтениями).

  NULL возвращается, если считыватель находится в состоянии ошибки.

  mpack_error_type, если string содержит недопустимый UTF-8
  mpack_error_too_big , если запрошенный размер больше размера buffer

  см.: mpack_should_read_bytes_inplace()

  </details>

  **Реализация C:** [mpack-reader.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-569)

  Источник: [mpack-reader.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-658) · [Адаптер LMX: document.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4423) · [mpack-reader.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-692) · [Адаптер LMX: document.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4423)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ee785aa1eca1d1da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4470)

  Гарантирует, что в данных осталось не менее `count` byte, выдает ошибку и возвращает false, если дополнительные данные не могут быть доступны.

  **Форма вызова [`mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4470):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure(input_reader input_count)
  ```

  **Реализация в заголовке:** [mpack-reader.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-905) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461)

  Источник: [mpack-reader.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-900) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461) · [mpack-reader.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-905) · [Адаптер LMX: document.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4461)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_02d8d75f5a0de138).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6597)

  Запрашивает состояние ошибки устройства чтения MPack.

  **Форма вызова [`mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6597):**

  ```lm2
  document\binary\mpack\mpack_reader_error(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если считыватель находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  Источник: [mpack-reader.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584) · [mpack-reader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f54528396792673e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4024)

  Переводит считыватель в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4024):**

  ```lm2
  document\binary\mpack\mpack_reader_flag_error(input_reader input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

  Если считыватель уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

  </details>

  **Реализация C:** [mpack-reader.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-213)

  Источник: [mpack-reader.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4017) · [mpack-reader.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4017)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a251d440ae43e8b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L4013)

  Переводит устройство чтения в заданное состояние ошибки, если данная ошибка не mpack_ok, возвращая результирующее состояние ошибки устройства чтения.

  **Форма вызова [`mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L4013):**

  ```lm2
  document\binary\mpack\mpack_reader_flag_if_error(input_reader input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

  Если задана ошибка mpack_ok или считыватель уже находится в состоянии ошибки, этот вызов игнорируется и возвращается фактическое состояние ошибки считывателя.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:4004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4004)

  Источник: [mpack-reader.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:4004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4004) · [mpack-reader.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:4004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4004)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c5c353a24a8ce9ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4296)

  Инициализирует программу чтения MPack с заданным buffer. Считыватель не принимает на себя владение buffer, но buffer должен быть доступен для записи, если для его пополнения будет использоваться function заполнения.

  **Форма вызова [`mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4296):**

  ```lm2
  document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
  ```

  **Реализация C:** [mpack-reader.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-32)

  Источник: [mpack-reader.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4285) · [mpack-reader.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2e6b4f7e3f7d3a65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3810)

  Инициализирует средство чтения MPack для анализа предварительно загруженного непрерывного фрагмента данных. Читатель не берет на себя ответственность за данные.

  **Форма вызова [`mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3810):**

  ```lm2
  document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
  ```

  **Реализация C:** [mpack-reader.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-57)

  Источник: [mpack-reader.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:3800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3800) · [mpack-reader.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:3800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3800)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e21b7ebab4e06978).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L4032)

  Инициализирует устройство чтения MPack непосредственно в состоянии ошибки. Используйте это, если вы пишете оболочку для mpack_reader_init(), которая может привести к сбою при настройке.

  **Форма вызова [`mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L4032):**

  ```lm2
  document\binary\mpack\mpack_reader_init_error(input_reader input_error)
  ```

  **Реализация C:** [mpack-reader.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-49)

  Источник: [mpack-reader.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4017) · [mpack-reader.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4017)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1d1b2b0177d3cd17).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3730)

  Устарело.

  **Форма вызова [`mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3730):**

  ```lm2
  document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_reader_init_filename().

  </details>

  **Реализация в заголовке:** [mpack-reader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

  Источник: [mpack-reader.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-reader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ddea6cdbba07c56b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3737)

  Инициализирует программу чтения MPack, которая читает из файла.

  **Форма вызова [`mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3737):**

  ```lm2
  document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файл будет автоматически открыт и закрыт программой чтения.

  </details>

  **Реализация C:** [mpack-reader.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-172)

  Источник: [mpack-reader.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-reader.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a09420e7a56f0e54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4148)

  Инициализирует программу чтения MPack, которая читает из библиотеки libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

  **Форма вызова [`mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4148):**

  ```lm2
  document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: считыватель находится в буфере. Он будет считывать данные перед их анализом и может прочитать больше данных, чем было проанализировано. См. mpack_reader_remaining() для доступа к дополнительным данным.

  </details>

  **Реализация C:** [mpack-reader.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-150)

  Источник: [mpack-reader.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:4137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4137) · [mpack-reader.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:4137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_eb42b1da50ca6f79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3795)

  Возвращает byte, оставшиеся в buffer читателя.

  **Результат:** Количество byte, оставшихся в buffer.

  **Форма вызова [`mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3795):**

  ```lm2
  document\binary\mpack\mpack_reader_remaining(input_reader input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы закончили чтение данных MessagePack, но после них есть другие интересные данные, возможно, программа чтения буферизовала слишком много данных. Здесь можно запросить количество byte, оставшихся в buffer, и pointer на положение этих byte.

  Если вы заранее знаете длину фрагмента MPack, лучше вместо этого использовать function заполнения, ограничивающую считываемые данные, чтобы у читателя не было лишних данных. В этом случае вы можете просто проверить, что это возвращает ноль.

  Возвращает 0, если устройство чтения находится в состоянии ошибки.

  </details>

  **Реализация C:** [mpack-reader.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-199)

  Источник: [mpack-reader.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3786) · [mpack-reader.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3786)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2ecef6c77da38e70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4044)

  Устанавливает function ошибки, которая будет вызываться при обнаружении ошибки на считывателе.

  **Форма вызова [`mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4044):**

  ```lm2
  document\binary\mpack\mpack_reader_set_error_handler(input_reader input_error_fn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function ошибки.

  См. определение mpack_reader_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

  см.: mpack_reader_error_t

  </details>

  **Реализация в заголовке:** [mpack-reader.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4037)

  Источник: [mpack-reader.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-346) · [Адаптер LMX: document.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4037) · [mpack-reader.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4037)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_87144ef21b8a653b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L4056)

  Устанавливает function заполнения для пополнения buffer данных, когда в нем заканчиваются данные.

  **Форма вызова [`mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L4056):**

  ```lm2
  document\binary\mpack\mpack_reader_set_fill(input_reader input_fill)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если function заполнения не используется, усеченные данные MessagePack приводят к mpack_error_invalid (поскольку предполагается, что buffer содержит полный object MessagePack).

  Если используется function заполнения, усеченные данные MessagePack обычно приводят к mpack_error_io (поскольку function заполнения не может получить недостающие данные).

  Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи в function заполнения.

  </details>

  **Реализация C:** [mpack-reader.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-72)

  Источник: [mpack-reader.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4049) · [mpack-reader.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_03394e2272c173ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L4068)

  Устанавливает function пропуска для удаления byte из исходного stream.

  **Форма вызова [`mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L4068):**

  ```lm2
  document\binary\mpack\mpack_reader_set_skip(input_reader input_skip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нет необходимости реализовывать эту function. Если stream недоступен для поиска, не устанавливайте callback пропуска. Вместо этого читатель вернется к использованию function заполнения.

  Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для перехода к function пропуска.

  function пропуска игнорируется в сборках, оптимизированных по размеру, чтобы уменьшить размер кода. При необходимости данные будут пропущены с помощью function заполнения.

  </details>

  **Реализация C:** [mpack-reader.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-92)

  Источник: [mpack-reader.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4061) · [mpack-reader.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4061)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c2ba0969be333332).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4080)

  Устанавливает function удаления, которая будет вызываться при уничтожении устройства чтения.

  **Форма вызова [`mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4080):**

  ```lm2
  document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function удаления.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4073)

  Источник: [mpack-reader.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4073) · [mpack-reader.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4073)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4809df38bfd0bd91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6602)

  **Форма вызова [`mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6602):**

  ```lm2
  document\binary\mpack\mpack_reader_track_element(input_reader)
  ```

  **Реализация в заголовке:** [mpack-reader.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  Источник: [mpack-reader.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ba9f4684e5afe6a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6607)

  **Форма вызова [`mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6607):**

  ```lm2
  document\binary\mpack\mpack_reader_track_peek_element(input_reader)
  ```

  **Реализация в заголовке:** [mpack-reader.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  Источник: [mpack-reader.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_61a9de2112d48bf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/document.lm2#L8094)

  Декодируйте сообщение buffer одного протокола из input stream в structure C. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает dest, должна соответствовать описанию в field. field callback целевой structure должны быть инициализированы вызывающей стороной. Все остальные field будут инициализированы этой function.

  **Форма вызова [`pb_decode`](../../docs/core_catalog/bindings/document.lm2#L8094):**

  ```lm2
  document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример использования:
  MyMessage msg = {};
  uint8_t buffer[64];
  pb_istream_t stream;

  // ... read some data into buffer ...

  stream = pb_istream_from_buffer(buffer, count);
  pb_decode(&stream, MyMessage_fields, &msg);

  </details>

  **Реализация C:** [pb_decode.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1280)

  Источник: [pb_decode.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8079) · [pb_decode.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8079)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_eacca447bf380600).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:97 (nanopb: pb_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8079)

- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L8115)

  Расширенная версия pb_decode, с несколькими опциями управления процессом декодирования:

  **Форма вызова [`pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L8115):**

  ```lm2
  document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PB_DECODE_NOINIT: Не инициализируйте field значениями по умолчанию.
  Это будет немного быстрее, если вам не нужны значения по умолчанию и вместо этого инициализируете structure 0, используя, например, memset(). Это также можно использовать для объединения двух сообщений, т. е. объединения уже существующих данных с новыми значениями.

  PB_DECODE_DELIMITED: Входное сообщение начинается с размера сообщения как varint.
  Соответствует parseDelimitedFrom() в protobuf Google API.

  PB_DECODE_NULLTERMINATED: Остановить чтение, когда тег field читается как 0. Это позволяет читать сообщения с нулевым завершением.
  примечание: до тех пор, пока nanopb-0.4.0, pb_decode()  также не разрешит нулевое завершение. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_DECODE_DELIMITED — лучший вариант для совместимости.

  Несколько flag можно комбинировать с помощью побитового operator или (|).

  </details>

  **Реализация C:** [pb_decode.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1252)

  Источник: [pb_decode.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8099) · [pb_decode.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8099)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_fa118257211c9d67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:125 (nanopb: pb_decode_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8099)

- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8066)

  Декодировать значение fixed32, sfixed32 или float. Нужно передать pointer на C variable размером 4 byte.

  **Форма вызова [`pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8066):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1474)

  Источник: [pb_decode.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057) · [pb_decode.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_442a0972c3731f98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:195 (nanopb: pb_decode_fixed32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057)

- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8074)

  Декодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на переменную C размером 8 bytes.

  **Форма вызова [`pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8074):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
  ```

  **Реализация C:** [pb_decode.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1497)

  Источник: [pb_decode.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057) · [pb_decode.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_840a79ecd2f52735).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:200 (nanopb: pb_decode_fixed64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:8057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8057)

- [`document\binary\pb_read`](../../docs/core_catalog/bindings/document.lm2#L8174)

  function для чтения из pb_istream_t. Вы можете использовать это, если вам нужно прочитать некоторые данные пользовательского заголовка или прочитать данные в callback field.

  **Форма вызова [`pb_read`](../../docs/core_catalog/bindings/document.lm2#L8174):**

  ```lm2
  document\binary\nanopb\pb_read(input_stream input_buf input_count)
  ```

  **Реализация C:** [pb_decode.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-82)

  Источник: [pb_decode.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8162) · [pb_decode.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8162)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_82670cb00e26698b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:156 (nanopb: pb_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8162)

- [`document\binary\pb_release`](../../docs/core_catalog/bindings/document.lm2#L7948)

  Освободите все выделенные field pointer. Если вы используете динамическое размещение, вам следует вызывать это для любого успешно декодированного сообщения, когда вы закончите с ним. Если pb_decode() возвращает ошибку, сообщение уже выпущено.

  **Форма вызова [`pb_release`](../../docs/core_catalog/bindings/document.lm2#L7948):**

  ```lm2
  document\binary\nanopb\pb_release(input_fields input_dest_struct)
  ```

  **Реализация C — варианты исходников:** [pb_decode.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1424) · [pb_decode.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1440)

  Источник: [pb_decode.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:7938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7938) · [pb_decode.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:7938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7938)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_e214601120be9049).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:137 (nanopb: pb_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:7938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7938)

- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L8052)

  Пропустите данные payload field, учитывая type провода.

  **Форма вызова [`pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L8052):**

  ```lm2
  document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
  ```

  <a id="worked-capi_ce05218773a74065"></a>
  **Пример на LMX · `pb_skip_field`**

  Сохраним ответ `pb_skip_field` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\nanopb\pb_skip_field(stream wire_type)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pb_decode.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-311)

  Источник: [pb_decode.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:8043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8043) · [pb_decode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:8043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_ce05218773a74065).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:168 (nanopb: pb_skip_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:8043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8043)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
