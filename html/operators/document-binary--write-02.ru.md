# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L652) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2788) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7911) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `size`, `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L2003)

  Записывает карту в бэкэнд.

  **Форма вызова [`cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L2003):**

  ```lm2
  document\binary\cmp\cmp_write_map(input_ctx input_size)
  ```

  <a id="worked-capi_587d1535266d2638"></a>
  **Пример на LMX · `cmp_write_map`**

  Сохраним ответ `cmp_write_map` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_map(ctx size)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1335)

  Источник: [cmp.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961) · [cmp.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_587d1535266d2638).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:224 (cmp: cmp_write_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1936)

  **Форма вызова [`cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1936):**

  ```lm2
  document\binary\cmp\cmp_write_map16(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1309)

  Источник: [cmp.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_24493c349a6ed228).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:443 (cmp: cmp_write_map16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L2010)

  **Форма вызова [`cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L2010):**

  ```lm2
  document\binary\cmp\cmp_write_map32(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1322)

  Источник: [cmp.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_dd7be8ae41042fa6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:444 (cmp: cmp_write_map32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L7058)

  Завершает запись array.

  **Форма вызова [`mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L7058):**

  ```lm2
  document\binary\mpack\mpack_finish_array(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать только после соответствующего вызова mpack_start_array() и после записи содержимого array.

  В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

  см.: mpack_start_array()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d71cbb29de71125c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L7076)

  Заканчивает писать карту.

  **Форма вызова [`mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L7076):**

  ```lm2
  document\binary\mpack\mpack_finish_map(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать только после соответствующего вызова mpack_start_map() и после записи содержимого карты.

  В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

  см.: mpack_start_map()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-747) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9e61dcedef2fc997).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5651)

  Открывает array.

  **Форма вызова [`mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5651):**

  ```lm2
  document\binary\mpack\mpack_start_array(input_writer input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После этого должны следовать элементы `count`, и после завершения необходимо вызвать mpack_finish_array().

  Если вы не знаете заранее количество записываемых элементов, вместо этого вызовите mpack_build_array().

  см.: mpack_finish_array()
  см.: mpack_build_array() для автоматического подсчета количества элементов.

  </details>

  **Реализация C:** [mpack-writer.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1143)

  Источник: [mpack-writer.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644) · [mpack-writer.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-688) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb45552f692c8c72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5666)

  Открывает карту.

  **Форма вызова [`mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5666):**

  ```lm2
  document\binary\mpack\mpack_start_map(input_writer input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После этого должны следовать элементы `count * 2`, и после завершения необходимо вызвать mpack_finish_map().

  Если вы не знаете заранее количество записываемых элементов, вызовите вместо этого mpack_build_map().

  Помните, что хотя элементы карты в MessagePack упорядочены неявно, в JSON они не упорядочены. Если вам нужно, чтобы элементы считывались обратно в том порядке, в котором они записаны, рассмотрите возможность использования вместо этого array.

  см.: mpack_finish_map()
  см.: mpack_build_map() для автоматического подсчета количества пар ключ/значение.

  </details>

  **Реализация C:** [mpack-writer.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1150)

  Источник: [mpack-writer.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-690) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644) · [mpack-writer.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bd2f290699c30e4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `writer`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `b`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L882)

  **Форма вызова [`cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L882):**

  ```lm2
  document\binary\cmp\cmp_write_float(input_ctx input_f)
  ```

  **Реализация C:** [cmp.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-941)

  Источник: [cmp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-874)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_03a5dad719bd7c3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:418 (cmp: cmp_write_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-874)

- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L922)

  Записывает integer со знаком в серверную часть

  **Форма вызова [`cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L922):**

  ```lm2
  document\binary\cmp\cmp_write_integer(input_ctx input_d)
  ```

  <a id="worked-capi_c92bc0c0b3b53402"></a>
  **Пример на LMX · `cmp_write_integer`**

  Сохраним ответ `cmp_write_integer` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_integer(ctx d)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-874)

  Источник: [cmp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-913) · [cmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c92bc0c0b3b53402).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:151 (cmp: cmp_write_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-913)

- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L895)

  **Форма вызова [`cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L895):**

  ```lm2
  document\binary\cmp\cmp_write_s16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-847)

  Источник: [cmp.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-887)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1fbec8cea52790c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:407 (cmp: cmp_write_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-887)

- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L908)

  **Форма вызова [`cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L908):**

  ```lm2
  document\binary\cmp\cmp_write_s32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-856)

  Источник: [cmp.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-900)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_25953c1b0b0d750b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:408 (cmp: cmp_write_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-900)

- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L934)

  **Форма вызова [`cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L934):**

  ```lm2
  document\binary\cmp\cmp_write_s64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-865)

  Источник: [cmp.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-926)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3d24718fc35f3030).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:409 (cmp: cmp_write_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-926)

- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L954)

  **Форма вызова [`cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L954):**

  ```lm2
  document\binary\cmp\cmp_write_s8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-840)

  Источник: [cmp.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_50867ca57f36e0f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:406 (cmp: cmp_write_s8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1909)

  **Форма вызова [`cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1909):**

  ```lm2
  document\binary\cmp\cmp_write_u16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-900)

  Источник: [cmp.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1901)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_58d3858325613e12).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:413 (cmp: cmp_write_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1901)

- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1957)

  **Форма вызова [`cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1957):**

  ```lm2
  document\binary\cmp\cmp_write_u32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-909)

  Источник: [cmp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-414) · [Адаптер LMX: document.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1949)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_21fdd4ba2f3b4552).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:414 (cmp: cmp_write_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-414) · [Адаптер LMX: document.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1949)

- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L2052)

  **Форма вызова [`cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L2052):**

  ```lm2
  document\binary\cmp\cmp_write_u64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-918)

  Источник: [cmp.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2044)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_043abc8fada47c4b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:415 (cmp: cmp_write_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2044)

- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L2099)

  **Форма вызова [`cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L2099):**

  ```lm2
  document\binary\cmp\cmp_write_u8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-893)

  Источник: [cmp.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cb8543a1759378ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:412 (cmp: cmp_write_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2080)

  Записывает unsigned значение char на серверную часть как boolean значение. Это полезно, если вы используете в своем приложении другой boolean type.

  **Форма вызова [`cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2080):**

  ```lm2
  document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
  ```

  **Реализация C:** [cmp.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1013)

  Источник: [cmp.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2070) · [cmp.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2070)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ddda511c45fb181c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:180 (cmp: cmp_write_u8_as_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2070)

- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2065)

  Записывает integer без знака на серверную часть

  **Форма вызова [`cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2065):**

  ```lm2
  document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
  ```

  **Реализация C:** [cmp.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-927)

  Источник: [cmp.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2056) · [cmp.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5ad8b72c153de5cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:154 (cmp: cmp_write_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2056)

- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3707)

  **Форма вызова [`mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3707):**

  ```lm2
  document\binary\mpack\mpack_print_append(input_print input_data input_count)
  ```

  **Реализация C:** [mpack-common.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-708)

  Источник: [mpack-common.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-728) · [Адаптер LMX: document.lm2:3699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_09c5fbd06acc061d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:728 (mpack: mpack_print_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-728) · [Адаптер LMX: document.lm2:3699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3699)

- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3694)

  **Форма вызова [`mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3694):**

  ```lm2
  document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
  ```

  **Реализация в заголовке:** [mpack-common.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3688)

  Источник: [mpack-common.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3688)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_efe7902cc6c20e57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:730 (mpack: mpack_print_append_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3688)

- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3584)

  **Форма вызова [`mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3584):**

  ```lm2
  document\binary\mpack\mpack_store_double(input_p input_value)
  ```

  **Реализация в заголовке:** [mpack-common.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3578)

  Источник: [mpack-common.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3578)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_29274a4e3c6cc227).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:986 (mpack: mpack_store_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3578)

- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3595)

  **Форма вызова [`mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3595):**

  ```lm2
  document\binary\mpack\mpack_store_float(input_p input_value)
  ```

  **Реализация в заголовке:** [mpack-common.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3589)

  Источник: [mpack-common.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3589)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_25aa60895af49d20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:974 (mpack: mpack_store_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3589)

- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3650)

  **Форма вызова [`mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3650):**

  ```lm2
  document\binary\mpack\mpack_store_u16(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3644)

  Источник: [mpack-common.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3644)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ba6a49ea38e2fdb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:897 (mpack: mpack_store_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3644)

- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3661)

  **Форма вызова [`mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3661):**

  ```lm2
  document\binary\mpack\mpack_store_u32(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3655)

  Источник: [mpack-common.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3655)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4a1f90953d74d6e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:908 (mpack: mpack_store_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3655)

- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3672)

  **Форма вызова [`mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3672):**

  ```lm2
  document\binary\mpack\mpack_store_u64(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3666)

  Источник: [mpack-common.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3666)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e1353552cf7bf3d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:921 (mpack: mpack_store_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3666)

- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3683)

  **Форма вызова [`mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3683):**

  ```lm2
  document\binary\mpack\mpack_store_u8(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3677)

  Источник: [mpack-common.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2020525d38ffc6af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:892 (mpack: mpack_store_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3677)

- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5560)

  Записывает boolean значение.

  **Форма вызова [`mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5560):**

  ```lm2
  document\binary\mpack\mpack_write_bool(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-648)

  Источник: [mpack-writer.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-618) · [Адаптер LMX: document.lm2:5553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5553) · [mpack-writer.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5553)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_835683f852b2a7d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5278)

  Пишет double.

  **Форма вызова [`mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5278):**

  ```lm2
  document\binary\mpack\mpack_write_double(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1084)

  Источник: [mpack-writer.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-611) · [Адаптер LMX: document.lm2:5271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5271) · [mpack-writer.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:5271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7442950fa35fd528).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5290)

  Пишет float.

  **Форма вызова [`mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5290):**

  ```lm2
  document\binary\mpack\mpack_write_float(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1072)

  Источник: [mpack-writer.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5283) · [mpack-writer.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3e6baab94dd58df6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5344)

  Записывает integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5344):**

  ```lm2
  document\binary\mpack\mpack_write_int(input_writer input_value)
  ```

  **Реализация в заголовке:** [mpack-writer.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5330)

  Источник: [mpack-writer.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-571) · [Адаптер LMX: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5330) · [mpack-writer.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5330)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0bd2ec2bd48cd56d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5708)

  Записывает double из необработанного uint64_t.

  **Форма вызова [`mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5708):**

  ```lm2
  document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
  ```

  **Реализация C:** [mpack-writer.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1089)

  Источник: [mpack-writer.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5701) · [mpack-writer.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-615) · [Адаптер LMX: document.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5701)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c7f5cd4217023529).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5685)

  Записывает float из необработанного uint32_t.

  **Форма вызова [`mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5685):**

  ```lm2
  document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
  ```

  **Реализация C:** [mpack-writer.c:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1077)

  Источник: [mpack-writer.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5678) · [mpack-writer.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-607) · [Адаптер LMX: document.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5678)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cfb729cd54ec5cb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5639)

  Записывает 16-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5639):**

  ```lm2
  document\binary\mpack\mpack_write_u16(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-924)

  Источник: [mpack-writer.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5632) · [mpack-writer.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5632)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d89ddcc75333315a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5696)

  Записывает 32-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5696):**

  ```lm2
  document\binary\mpack\mpack_write_u32(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-939)

  Источник: [mpack-writer.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-582) · [Адаптер LMX: document.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5689) · [mpack-writer.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5689)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b697484f272de59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5719)

  Записывает 64-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5719):**

  ```lm2
  document\binary\mpack\mpack_write_u64(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-956)

  Источник: [mpack-writer.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5712) · [mpack-writer.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-586) · [Адаптер LMX: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5712)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b40115b7786d8fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5738)

  Записывает 8-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5738):**

  ```lm2
  document\binary\mpack\mpack_write_u8(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-911)

  Источник: [mpack-writer.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-576) · [Адаптер LMX: document.lm2:5731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5731) · [mpack-writer.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:5731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b442bbd42e269639).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5726)

  Записывает integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5726):**

  ```lm2
  document\binary\mpack\mpack_write_uint(input_writer input_value)
  ```

  **Реализация в заголовке:** [mpack-writer.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5712)

  Источник: [mpack-writer.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-588) · [Адаптер LMX: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5712) · [mpack-writer.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5712)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93efe0fac0270d80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L8271)

  Закодируйте значение float, чтобы оно выглядело в закодированном сообщении как double.

  **Форма вызова [`pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L8271):**

  ```lm2
  document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
  ```

  **Реализация C:** [pb_encode.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-964)

  Источник: [pb_encode.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8262) · [pb_encode.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8262)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_4d8e57d91903814f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:181 (nanopb: pb_encode_float_as_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8262)

- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8285)

  Закодируйте integer в зигзагообразном format сварта. Это работает для sint32 и sint64.

  **Форма вызова [`pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8285):**

  ```lm2
  document\binary\nanopb\pb_encode_svarint(input_stream input_value)
  ```

  **Реализация C:** [pb_encode.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-634)

  Источник: [pb_encode.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8276) · [pb_encode.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8276)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_80b46ca6f04d3e98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:160 (nanopb: pb_encode_svarint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8276)

- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8416)

  Закодируйте integer в format varint. Это работает для type field bool, enum, int32, int64, uint32 и uint64.

  **Форма вызова [`pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8416):**

  ```lm2
  document\binary\nanopb\pb_encode_varint(input_stream input_value)
  ```

  **Реализация C:** [pb_encode.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-616)

  Источник: [pb_encode.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8407) · [pb_encode.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_c147d1fb808842eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:152 (nanopb: pb_encode_varint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8407)

<a id="example-capi_c147d1fb808842eb"></a>
#### Пример на LMX · `pb_encode_varint`

Сохраним счётчик 150 в формате Protocol Buffers. Создадим поток `stream` поверх двух доступных для записи байтов функцией `pb_ostream_from_buffer`.

```lm2
WriteCounter:
    @document\binary\nanopb\pb_ostream_t: stream
    return: native_bool
    run:
        uint64_t: counter := 150
        return: document\binary\nanopb\pb_encode_varint(stream counter)
```

При успехе в буфере окажутся байты `96 01` в шестнадцатеричной записи. Старший бит первого байта сообщает, что число продолжается.

[`pb_encode_varint`](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_c147d1fb808842eb) · [Исходные данные](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L94)

**Практические примеры**

- [Записать поле Protocol Buffers вручную](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#scenario-more_data_nanopb_varint)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `buffer` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L973)

  **Форма вызова [`cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L973):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1432)

  Источник: [cmp.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b4e503628c013b0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:454 (cmp: cmp_write_fixext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L980)

  **Форма вызова [`cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L980):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1344)

  Источник: [cmp.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ba41197947096747).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:446 (cmp: cmp_write_fixext1_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1032)

  **Форма вызова [`cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1032):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1377)

  Источник: [cmp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2a800ce247d9cbdc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:449 (cmp: cmp_write_fixext2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L987)

  **Форма вызова [`cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L987):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1366)

  Источник: [cmp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7af59ec3d236ee05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:448 (cmp: cmp_write_fixext2_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1040)

  **Форма вызова [`cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1040):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1399)

  Источник: [cmp.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_bbaa73d8af176a04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:451 (cmp: cmp_write_fixext4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L994)

  **Форма вызова [`cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L994):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1388)

  Источник: [cmp.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f799e18d25c89f2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:450 (cmp: cmp_write_fixext4_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1048)

  **Форма вызова [`cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1048):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1421)

  Источник: [cmp.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d4609ac2e34c47af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:453 (cmp: cmp_write_fixext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1001)

  **Форма вызова [`cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1001):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1410)

  Источник: [cmp.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1a28b87a4ad856e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:452 (cmp: cmp_write_fixext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-965)

- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L781)

  **Форма вызова [`cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L781):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1028)

  Источник: [cmp.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-770)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_4d65966295a18e77).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:423 (cmp: cmp_write_fixstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-770)

- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L2141)

  **Форма вызова [`cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L2141):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1020)

  Источник: [cmp.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cee901a9b04e0b15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:422 (cmp: cmp_write_fixstr_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2406)

  Записывает NULL на серверную часть.

  **Форма вызова [`cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2406):**

  ```lm2
  document\binary\cmp\cmp_write_nil(input_ctx)
  ```

  <a id="worked-capi_8a6b8dfd0594c33f"></a>
  **Пример на LMX · `cmp_write_nil`**

  Сохраним ответ `cmp_write_nil` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_nil(ctx)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-994)

  Источник: [cmp.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378) · [cmp.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a6b8dfd0594c33f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:165 (cmp: cmp_write_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L744)

  Записывает string в серверную часть; согласно спецификации MessagePack, это должно быть закодировано с использованием UTF-8, , но CMP оставляет эту работу программисту.

  **Форма вызова [`cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L744):**

  ```lm2
  document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1141)

  Источник: [cmp.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731) · [cmp.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d98cbbd83f8b4c6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:186 (cmp: cmp_write_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L726)

  **Форма вызова [`cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L726):**

  ```lm2
  document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1080)

  Источник: [cmp.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-715)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_82f40d3ba4b38e2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:427 (cmp: cmp_write_str16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-715)

- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1944)

  **Форма вызова [`cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1944):**

  ```lm2
  document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1067)

  Источник: [cmp.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9345929c8d49aee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:426 (cmp: cmp_write_str16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L753)

  **Форма вызова [`cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L753):**

  ```lm2
  document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1107)

  Источник: [cmp.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3313000eb1c39f14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:429 (cmp: cmp_write_str32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L2018)

  **Форма вызова [`cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L2018):**

  ```lm2
  document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1094)

  Источник: [cmp.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-428) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9b05a96305eddb4b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:428 (cmp: cmp_write_str32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-428) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L790)

  **Форма вызова [`cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L790):**

  ```lm2
  document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1053)

  Источник: [cmp.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-770)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c63e11c28651fd46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:425 (cmp: cmp_write_str8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-770)

- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L2149)

  **Форма вызова [`cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L2149):**

  ```lm2
  document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1042)

  Источник: [cmp.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8096cbc1ca38e988).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:424 (cmp: cmp_write_str8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L2028)

  Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

  **Форма вызова [`cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L2028):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1121)

  Источник: [cmp.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961) · [cmp.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_43010949c1792447).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:200 (cmp: cmp_write_str_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L2039)

  Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

  **Форма вызова [`cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L2039):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1132)

  Источник: [cmp.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961) · [cmp.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1eeba44b5b193d99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:209 (cmp: cmp_write_str_marker_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L765)

  Записывает string в серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

  **Форма вызова [`cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L765):**

  ```lm2
  document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1152)

  Источник: [cmp.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731) · [cmp.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_49aca786596f7d3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:194 (cmp: cmp_write_str_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-731)

- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L7064)

  Завершает запись двоичного объекта.

  **Форма вызова [`mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L7064):**

  ```lm2
  document\binary\mpack\mpack_finish_bin(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

  Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

  см.: mpack_start_bin()
  см.: mpack_write_bytes()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1050) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1050) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7ccd7367ff5cd067).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L7070)

  Завершает запись двоичного объекта расширенного type.

  **Форма вызова [`mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L7070):**

  ```lm2
  document\binary\mpack\mpack_finish_ext(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

  Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  см.: mpack_start_ext()
  см.: mpack_write_bytes()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1068) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1055) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1068) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2a8809877d0dec24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L7082)

  Завершает запись string.

  **Форма вызова [`mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L7082):**

  ```lm2
  document\binary\mpack\mpack_finish_str(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать только после соответствующего вызова mpack_start_str() и после записи byte string с помощью mpack_write_bytes().

  Это будет отслеживать записи, чтобы гарантировать запись правильного количества элементов.

  см.: mpack_start_str()
  см.: mpack_write_bytes()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1024) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b51951e7af6ef4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5659)

  Открывает двоичный объект. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_bin().

  **Форма вызова [`mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5659):**

  ```lm2
  document\binary\mpack\mpack_start_bin(input_writer input_count)
  ```

  **Реализация C:** [mpack-writer.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1202)

  Источник: [mpack-writer.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-979) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644) · [mpack-writer.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-984) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ff07501cb1ac410a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5413)

  Открывает type расширения. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_ext().

  **Форма вызова [`mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5413):**

  ```lm2
  document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-writer.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1209)

  Источник: [mpack-writer.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-987) · [Адаптер LMX: document.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5403) · [mpack-writer.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e3ccc3e330654e04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5674)

  Открывает string. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_str().

  **Форма вызова [`mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5674):**

  ```lm2
  document\binary\mpack\mpack_start_str(input_writer input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы записать всю string сразу, используйте вместо этого mpack_write_str() или mpack_write_cstr().

  MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON.

  </details>

  **Реализация C:** [mpack-writer.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1196)

  Источник: [mpack-writer.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644) · [mpack-writer.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5644)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bb8280610c50e2db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5245)

  Записывает двоичный объект.

  **Форма вызова [`mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5245):**

  ```lm2
  document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для потоковой передачи двоичного объекта по частям используйте вместо этого mpack_start_bin().

  Вам не следует вызывать mpack_finish_bin() после этого вызова; это выполняет как старт, так и финиш.

  </details>

  **Реализация C:** [mpack-writer.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1303)

  Источник: [mpack-writer.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-930) · [Адаптер LMX: document.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5236) · [mpack-writer.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5236)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41bdf82b81018ad8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

  <a id="scenario-data_mpack_binary"></a>
  **Сохранить нулевой байт в бинарном значении**

  Бинарное значение MessagePack получает явную длину. Поэтому последовательность A, ноль, B, ! сохраняется целиком, хотя строковые функции остановились бы на втором байте.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/mpack.lm2"

  MpackBinary:
      return: int
      run:
          []char: payloadBytes := "A\0B!\0"
          const: @char: payload := @payloadBytes[0]
          document\binary\mpack\mpack_writer_t: writer
          document\binary\mpack\mpack_tree_t: tree
          @char: data := 0
          size_t: bytes := 0
          document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
          document\binary\mpack_write_bin(@writer, payload, 4)
          Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
          document\binary\mpack_tree_init_data(@tree, data, bytes)
          document\binary\mpack_tree_parse(@tree)
          Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
          document\binary\mpack\mpack_node_t: value := document\binary\mpack_tree_root(@tree)
          Standard\assert(document\binary\mpack_node_bin_size(value) = 4)
          Standard\assert(Standard\memcmp(document\binary\mpack_node_bin_data(value), payload, 4) = 0)
          Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
          Standard\free(data)
          Standard\puts("binary bytes: 4, zero preserved")
          return: 0
  ```

  После чтения размер снова равен 4, а побайтовое сравнение подтверждает совпадение всей последовательности. Дерево чтения удаляем до освобождения закодированных данных.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.lm3&lang=ru&ref=main#line-1)

- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5231)

  Записывает часть byte для string, двоичного объекта или type расширения, который был открыт mpack_write_tag() или одной из function mpack_start_*().

  **Форма вызова [`mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5231):**

  ```lm2
  document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его можно вызывать несколько раз для записи данных порциями, если общее количество записанных byte соответствует счетчику, указанному при запуске составного type.

  По завершении необходимо вызвать соответствующую function mpack_finish_*().

  Чтобы сразу записать целую string, двоичный объект или type расширения, используйте вместо этого одну из function mpack_write_*().

  см.: mpack_write_tag()
  см.: mpack_start_str()
  см.: mpack_start_bin()
  см.: mpack_start_ext()
  см.: mpack_finish_str()
  см.: mpack_finish_bin()
  см.: mpack_finish_ext()
  см.: mpack_finish_type()

  </details>

  **Реализация C:** [mpack-writer.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1319)

  Источник: [mpack-writer.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1000) · [Адаптер LMX: document.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5221) · [mpack-writer.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1022) · [Адаптер LMX: document.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_82bdb2ab5af035be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5148)

  Записывает string, завершающуюся нулем. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5148):**

  ```lm2
  document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr(), особенно если вы будете читать его как UTF-8.

  . Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

  </details>

  **Реализация C:** [mpack-writer.c:1325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1325)

  Источник: [mpack-writer.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141) · [mpack-writer.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b07f3659922b6d07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5156)

  Записывает string с нулевым завершением или нулевой узел, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5156):**

  ```lm2
  document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr_or_nil(), особенно если вы будете читать его как UTF-8.

  . Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

  </details>

  **Реализация C:** [mpack-writer.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1333)

  Источник: [mpack-writer.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-887) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141) · [mpack-writer.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-899) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7fa961f4f87b4eae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5398)

  Записывает type расширения.

  **Форма вызова [`mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5398):**

  ```lm2
  document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для потоковой передачи BLOB-объекта расширения частями используйте вместо этого mpack_start_ext().

  type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

  Вам не следует вызывать mpack_finish_ext() после этого вызова; это выполняет как старт, так и финиш.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-writer.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1311)

  Источник: [mpack-writer.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5387) · [mpack-writer.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-954) · [Адаптер LMX: document.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5387)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2229d4f1c281bfe2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L7094)

  Пишет ноль.

  **Форма вызова [`mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L7094):**

  ```lm2
  document\binary\mpack\mpack_write_nil(input_writer)
  ```

  **Реализация C:** [mpack-writer.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-644)

  Источник: [mpack-writer.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-628) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cefc3dba276d9ec8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5217)

  Напишите предварительно закодированный object пакета сообщений.

  **Форма вызова [`mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5217):**

  ```lm2
  document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
  ```

  **Реализация C:** [mpack-writer.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-660)

  Источник: [mpack-writer.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5208) · [mpack-writer.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-631) · [Адаптер LMX: document.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5208)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_23fd96a6c4aba9f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5258)

  Пишет string.

  **Форма вызова [`mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5258):**

  ```lm2
  document\binary\mpack\mpack_write_str(input_writer input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для потоковой передачи string частями используйте вместо этого mpack_start_str().

  MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8(), особенно если вы будете читать его обратно как UTF-8.

  . Вам не следует вызывать mpack_finish_str() после вызова этого; это выполняет как старт, так и финиш.

  Составные помощники и другие function

  </details>

  **Реализация C:** [mpack-writer.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1248)

  Источник: [mpack-writer.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1244) · [mpack-writer.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-846) · [Адаптер LMX: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1fa06c4dd09eba00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5445)

  Записывает заголовок object MessagePack (тег MPack).

  **Форма вызова [`mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5445):**

  ```lm2
  document\binary\mpack\mpack_write_tag(input_writer input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение представляет собой карту, array, string, двоичный type или type расширения, содержащиеся в нем элементы или byte должны быть записаны отдельно и должна быть вызвана соответствующая function завершения (как если бы была вызвана одна из function mpack_start_*().)

  см.: mpack_write_bytes()
  см.: mpack_finish_map()
  см.: mpack_finish_array()
  см.: mpack_finish_str()
  см.: mpack_finish_bin()
  см.: mpack_finish_ext()
  см.: mpack_finish_type()

  </details>

  **Реализация C:** [mpack-writer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-592)

  Источник: [mpack-writer.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5438) · [mpack-writer.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5438)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41db42b324b84b29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5457)

  Записывает timestamp.

  **Форма вызова [`mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5457):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5450)

  Источник: [mpack-writer.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5450) · [mpack-writer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5450)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c315c6bcdba2c294).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5163)

  Записывает string с нулевым завершением, гарантируя, что она действительна. UTF-8. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5163):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

  mpack_error_invalid, если string недействительна UTF-8

  </details>

  **Реализация C:** [mpack-writer.c:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1349)

  Источник: [mpack-writer.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141) · [mpack-writer.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-913) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4dad4c2af4a596f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5171)

  Записывает string с нулевым завершением, гарантируя, что она действительна UTF-8, или записывает ноль, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5171):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

  mpack_error_invalid, если string недействительна UTF-8

  </details>

  **Реализация C:** [mpack-writer.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1359)

  Источник: [mpack-writer.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141) · [mpack-writer.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-928) · [Адаптер LMX: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f3f8c85f230e598b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L7014)

  Возвращает пользовательский context для callback записи.

  **Форма вызова [`mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L7014):**

  ```lm2
  document\binary\mpack\mpack_writer_context(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_writer_set_context
  см.: mpack_writer_set_flush

  </details>

  **Реализация в заголовке:** [mpack-writer.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7008)

  Источник: [mpack-writer.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7008) · [mpack-writer.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7008)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ab9d21f22d7f79c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6998)

  Очищает модуль записи MPack, очищая и закрывая базовый stream, если таковой имеется. Возвращает окончательное состояние ошибки средства записи.

  **Форма вызова [`mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6998):**

  ```lm2
  document\binary\mpack\mpack_writer_destroy(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сброс не выполняется, если устройство записи находится в состоянии ошибки. Присоединенная function удаления вызывается независимо от того, находится ли записывающее устройство в состоянии ошибки.

  Это будет подтверждено в режиме отслеживания, если средство записи не находится в состоянии ошибки и имеет какие-либо незакрытые составные type. Если вы хотите отменить запись в середине документа, вам необходимо пометить ошибку в записывающем устройстве перед его уничтожением (например, mpack_error_data).

  Обратите внимание, что программа записи может вызвать ошибку и вызвать обработчик ошибок во время финальной очистки. Выполнять longjmp или выбрасывать этот обработчик ошибок безопасно, но если вы это сделаете, модуль записи не будет уничтожен и function удаления не будет вызвана. Вы по-прежнему можете получить состояние ошибки записи, и вам придется снова вызвать `mpack_writer_destroy`(). (Второй вызов гарантированно не приведет к повторному вызову вашего обработчика ошибок, поскольку модуль записи уже находится в состоянии ошибки.)

  см.: mpack_writer_set_error_handler
  см.: mpack_writer_set_flush
  см.: mpack_writer_set_teardown
  см.: mpack_writer_flag_error
  см.: mpack_error_data

  </details>

  **Реализация C:** [mpack-writer.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-531)

  Источник: [mpack-writer.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6991) · [mpack-writer.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6991)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1feed7fdf766ac83).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5572)

  Устанавливает пользовательский pointer для передачи в callback средства записи, такие как сброс или удаление.

  **Форма вызова [`mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5572):**

  ```lm2
  document\binary\mpack\mpack_writer_set_context(input_writer input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_writer_context()

  </details>

  **Реализация в заголовке:** [mpack-writer.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5565)

  Источник: [mpack-writer.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5565) · [mpack-writer.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5565)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8bf1978dceba90f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5627)

  **Форма вызова [`mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5627):**

  ```lm2
  document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
  ```

  **Реализация C:** [mpack-writer.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-60)

  **Реализация в заголовке:** [mpack-writer.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:5621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5621)

  Источник: [mpack-writer.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:5621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5621)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93abca2121690913).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8334)

  Закодируйте field type string или byte. Для string передайте strlen(s) в качестве размера.

  **Форма вызова [`pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8334):**

  ```lm2
  document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
  ```

  **Реализация C:** [pb_encode.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-725)

  Источник: [pb_encode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8323) · [pb_encode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8323)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_485f0b4ddeac7324).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:166 (nanopb: pb_encode_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8323)

- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8302)

  Закодируйте заголовок field, указав type провода вручную. Вам нужно использовать это, если вы хотите записать упакованные array из field callback.

  **Форма вызова [`pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8302):**

  ```lm2
  document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
  ```

  **Реализация C:** [pb_encode.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-684)

  Источник: [pb_encode.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8290) · [pb_encode.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8290)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_a54e4a7cd9436da1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:147 (nanopb: pb_encode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8290)

  <a id="scenario-more_data_nanopb_varint"></a>
  **Записать поле Protocol Buffers вручную**

  Соберём одно поле: номер 1, целое значение 150. Тег задаёт номер поля и способ записи, а varint хранит небольшие целые в переменном числе байтов.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/archives_nanopb.lm2"

  NanopbVarint:
      return: int
      run:
          [16]uint8_t: bytes
          document\binary\nanopb\pb_ostream_t: output := document\binary\pb_ostream_from_buffer(@bytes[0], 16)
          document\binary\nanopb\pb_istream_t: input
          document\binary\nanopb\pb_wire_type_t: wire
          uint32_t: field
          uint64_t: value
          native_bool: eof
          Standard\assert(document\binary\pb_encode_tag(@output, NanopbNative\PB_WT_VARINT(), 1))
          Standard\assert(document\binary\pb_encode_varint(@output, 150))
          Standard\assert(output\bytes_written = 3 && bytes[0] = 8 && bytes[1] = 150 && bytes[2] = 1)
          input := document\binary\pb_istream_from_buffer(@bytes[0], output\bytes_written)
          Standard\assert(document\binary\pb_decode_tag(@input, @wire, @field, @eof))
          Standard\assert(!eof && wire = NanopbNative\PB_WT_VARINT() && field = 1)
          Standard\assert(document\binary\pb_decode_varint(@input, @value))
          Standard\assert(value = 150 && input\bytes_left = 0)
          Standard\puts("field 1: 150; encoded bytes: 3")
          return: 0
  ```

  Получаем точные байты 08 96 01; чтение восстанавливает тег и значение 150 и исчерпывает вход. Оба потока используют буфер вызывающей стороны.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.lm3&lang=ru&ref=main#line-1)

- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8349)

  Кодируйте заголовок field на основе type и номера field, определенных в structure field. Вызовите это из callback перед записью содержимого field.

  **Форма вызова [`pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8349):**

  ```lm2
  document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
  ```

  **Реализация C:** [pb_encode.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-690)

  Источник: [pb_encode.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8339) · [pb_encode.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8339)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_cc645e2bce8325eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:143 (nanopb: pb_encode_tag_for_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8339)

- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7962)

  Создайте output stream для записи в buffer memory. Количество записанных byte можно узнать в потокеstream.bytes_written после кодирования сообщения.

  **Форма вызова [`pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7962):**

  ```lm2
  document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В качестве альтернативы вы можете использовать собственный stream, который записывает непосредственно, например.
  файл или сетевой socket.

  </details>

  **Реализация C:** [pb_encode.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-72)

  Источник: [pb_encode.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7953) · [pb_encode.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7953)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_8176051447849d37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:114 (nanopb: pb_ostream_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7953)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L2133)

  **Форма вызова [`cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L2133):**

  ```lm2
  document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1301)

  Источник: [cmp.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_36a44cbd4e0e9502).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:442 (cmp: cmp_write_fixmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L947)

  **Форма вызова [`cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L947):**

  ```lm2
  document\binary\cmp\cmp_write_nfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-822)

  Источник: [cmp.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d96adb997b6fc456).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:403 (cmp: cmp_write_nfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1304)

  Записывает object в бэкэнд

  **Форма вызова [`cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1304):**

  ```lm2
  document\binary\cmp\cmp_write_object(input_ctx input_obj)
  ```

  **Реализация C:** [cmp.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1577)

  Источник: [cmp.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295) · [cmp.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d9ddecef8467c90d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:237 (cmp: cmp_write_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295)

- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1313)

  Записывает object на серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack.

  **Форма вызова [`cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1313):**

  ```lm2
  document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
  ```

  **Реализация C:** [cmp.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1671)

  Источник: [cmp.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295) · [cmp.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_48b11c380099c404).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:244 (cmp: cmp_write_object_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1295)

- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L2092)

  **Форма вызова [`cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L2092):**

  ```lm2
  document\binary\cmp\cmp_write_pfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-814)

  Источник: [cmp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_eedd40dad7a83583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:402 (cmp: cmp_write_pfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L961)

  **Форма вызова [`cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L961):**

  ```lm2
  document\binary\cmp\cmp_write_sfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-830)

  Источник: [cmp.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c8ff0112bfdd724f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:405 (cmp: cmp_write_sfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-939)

- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2413)

  Пишет правду на серверную часть

  **Форма вызова [`cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2413):**

  ```lm2
  document\binary\cmp\cmp_write_true(input_ctx)
  ```

  **Реализация C:** [cmp.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-998)

  Источник: [cmp.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378) · [cmp.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b8a09e70b3398efd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:168 (cmp: cmp_write_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L2106)

  **Форма вызова [`cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L2106):**

  ```lm2
  document\binary\cmp\cmp_write_ufix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-889)

  Источник: [cmp.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2ac5310d4e9e3df0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:411 (cmp: cmp_write_ufix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2084)

- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L7116)

  Начинает создавать array.

  **Форма вызова [`mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L7116):**

  ```lm2
  document\binary\mpack\mpack_build_array(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После этого должны следовать элементы, и после завершения необходимо вызвать mpack_complete_array(). Количество элементов определяется автоматически.

  Если вы заранее знаете количество элементов в array, более эффективно вместо этого вызвать mpack_start_array(), даже если вы уже находитесь в другой открытой сборке.

  Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_array(), затем внутри него mpack_start_array(), затем внутри него mpack_build_array() и так далее.

  см.: mpack_complete_array() для завершения этого array.
  см.: mpack_start_array(), если вы уже знаете размер array.
  подробности реализации см. в mpack_build_map().

  </details>

  **Реализация C:** [mpack-writer.c:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1815)

  Источник: [mpack-writer.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-763) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111) · [mpack-writer.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f5fd06cbe309516).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L7122)

  Начинает строить карту.

  **Форма вызова [`mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L7122):**

  ```lm2
  document\binary\mpack\mpack_build_map(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должно следовать четное количество элементов, и по завершении необходимо вызвать mpack_complete_map(). Количество элементов определяется автоматически.

  Если вы заранее знаете количество элементов на карте, более эффективно вместо этого вызвать mpack_start_map(), даже если вы уже находитесь в другой открытой сборке.

  Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_map(), затем внутри него mpack_start_map(), затем внутри него mpack_build_map() и так далее.

  Модуль записи в режиме сборки перенаправляет запись в buffer компоновщика, который распределяет память по мере необходимости. После завершения построения последней карты или array отложенное сообщение включает в себя вычисленные размеры array и карты в записывающее устройство.
  Карты и array Builder кодируются точно так же, как и обычные карты и array в итоговом сообщении.

  Такое косвенное кодирование является дорогостоящим, поскольку требует как минимум дополнительной копии всех данных, записанных в построителе (но не дополнительных копий для вложенных построителей). Ожидайте снижения скорости вдвое или более.

  Хорошая стратегия — использовать это на ранних этапах разработки, когда ваши сообщения постоянно меняются, а затем ближе к выпуску, когда format сообщений стабилизируются, заменить все вызовы сборки вызовами запуска с заранее вычисленными размерами. Или не делайте этого, если обнаружите, что сборщик мало влияет на производительность, потому что даже со сборщиками MPack работает чрезвычайно быстро.

  Примечание. Когда array или карта начинает создаваться, ничего не будет сброшено до завершения. Если вы создаете большое сообщение, которое не помещается в output stream, вы не получите сообщение об ошибке, пока все не будет записано.

  см.: mpack_complete_map(), чтобы завершить эту карту.
  см.: mpack_start_map(), если вы уже знаете размер карты.

  </details>

  **Реализация C:** [mpack-writer.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1811)

  Источник: [mpack-writer.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111) · [mpack-writer.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_67770a2733cdbc24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L7047)

  **Форма вызова [`mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L7047):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_pop(input_writer)
  ```

  **Реализация в заголовке:** [mpack-writer.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-719) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-719) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bdc3b3e486d7cbc8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L7052)

  **Форма вызова [`mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L7052):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_push(input_writer)
  ```

  **Реализация в заголовке:** [mpack-writer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  Источник: [mpack-writer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_733a67333bb950fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L7128)

  Завершает строящийся array.

  **Форма вызова [`mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L7128):**

  ```lm2
  document\binary\mpack\mpack_complete_array(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_build_array()

  </details>

  **Реализация C:** [mpack-writer.c:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1823)

  Источник: [mpack-writer.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-823) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111) · [mpack-writer.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-828) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2f54a3195e816cc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L7134)

  Завершает построение карты.

  **Форма вызова [`mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L7134):**

  ```lm2
  document\binary\mpack\mpack_complete_map(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_build_map()

  </details>

  **Реализация C:** [mpack-writer.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1819)

  Источник: [mpack-writer.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-830) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111) · [mpack-writer.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-835) · [Адаптер LMX: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7111)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2e869dc675c38adb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5469)

  Завершает запись данного составного type.

  **Форма вызова [`mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5469):**

  ```lm2
  document\binary\mpack\mpack_finish_type(input_writer input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество элементов или byte.

  Ее можно вызвать с соответствующим type вместо соответствующей function mpack_finish_*(), если вы хотите завершить динамический type.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  Источник: [mpack-writer.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1073) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462) · [mpack-writer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_614d576dd6da1bd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3606)

  **Форма вызова [`mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3606):**

  ```lm2
  document\binary\mpack\mpack_store_i16(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3600)

  Источник: [mpack-common.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3600)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_75dca7baaf3576b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:943 (mpack: mpack_store_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3600)

- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3617)

  **Форма вызова [`mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3617):**

  ```lm2
  document\binary\mpack\mpack_store_i32(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3611)

  Источник: [mpack-common.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3611)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e721a25d72d990e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:944 (mpack: mpack_store_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3611)

- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3628)

  **Форма вызова [`mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3628):**

  ```lm2
  document\binary\mpack\mpack_store_i64(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3622)

  Источник: [mpack-common.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3622)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f13c67308d97362f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:945 (mpack: mpack_store_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3622)

- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3639)

  **Форма вызова [`mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3639):**

  ```lm2
  document\binary\mpack\mpack_store_i8(input_p input_val)
  ```

  **Реализация в заголовке:** [mpack-common.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3633)

  Источник: [mpack-common.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3633)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2596d32edeebfe11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:942 (mpack: mpack_store_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3633)

- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5371)

  Универсальные средства записи C++ для примитивных значений

  **Форма вызова [`mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5371):**

  ```lm2
  document\binary\mpack\mpack_write(input_writer input_value)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (13)</summary>

  - [mpack-writer.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1193) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1197) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1201) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1205) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1209) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1213) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1217) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1221) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1225) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1229) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)
  - [mpack-writer.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1233) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)

  </details>

  Источник: [mpack-writer.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363) · [mpack-writer.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5363)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f0839668df1a57fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L7088)

  Записывает boolean значение со значением false.

  **Форма вызова [`mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L7088):**

  ```lm2
  document\binary\mpack\mpack_write_false(input_writer)
  ```

  **Реализация C:** [mpack-writer.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-656)

  Источник: [mpack-writer.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-625) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f67947729fefdee6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5302)

  Записывает 16-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5302):**

  ```lm2
  document\binary\mpack\mpack_write_i16(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-986)

  Источник: [mpack-writer.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:5295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5295) · [mpack-writer.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:5295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5295)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e47410e655b94d05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5314)

  Записывает 32-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5314):**

  ```lm2
  document\binary\mpack\mpack_write_i32(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1008)

  Источник: [mpack-writer.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5307) · [mpack-writer.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5307)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c1eafd5678fd8bab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5337)

  Записывает 64-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5337):**

  ```lm2
  document\binary\mpack\mpack_write_i64(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1034)

  Источник: [mpack-writer.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-568) · [Адаптер LMX: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5330) · [mpack-writer.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5330)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a9a9b202f7e51c5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5382)

  Записывает 8-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5382):**

  ```lm2
  document\binary\mpack\mpack_write_i8(input_writer input_value)
  ```

  **Реализация C:** [mpack-writer.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-972)

  Источник: [mpack-writer.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-559) · [Адаптер LMX: document.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5375) · [mpack-writer.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-560) · [Адаптер LMX: document.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5375)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0fce32f512f6b486).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5203)

  Универсальная запись C++ для пар ключ-значение

  **Форма вызова [`mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5203):**

  ```lm2
  document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (13)</summary>

  - [mpack-writer.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1244) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1259) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1264) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1274) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1279) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1284) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1294) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)
  - [mpack-writer.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1299) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)

  </details>

  Источник: [mpack-writer.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1237) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194) · [mpack-writer.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5194)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b53f1222a57a609b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5358)

  Записывает timestamp.

  **Форма вызова [`mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5358):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-writer.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1096)

  Источник: [mpack-writer.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-634) · [Адаптер LMX: document.lm2:5349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5349) · [mpack-writer.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-643) · [Адаптер LMX: document.lm2:5349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5349)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7b216b4948881c38).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5326)

  Записывает метку времени с заданным количеством секунд (и нулевыми наносекундами).

  **Форма вызова [`mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5326):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5319)

  Источник: [mpack-writer.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-645) · [Адаптер LMX: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5319) · [mpack-writer.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5319)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9365c7522e4c4420).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L7100)

  Записывает boolean значение со значением true.

  **Форма вызова [`mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L7100):**

  ```lm2
  document\binary\mpack\mpack_write_true(input_writer)
  ```

  **Реализация C:** [mpack-writer.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-652)

  Источник: [mpack-writer.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-622) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_02f008906efffc20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5266)

  Записывает string, проверяя ее корректность UTF-8..

  **Форма вызова [`mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5266):**

  ```lm2
  document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

  Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

  mpack_error_invalid, если string недействительна UTF-8

  </details>

  **Реализация C:** [mpack-writer.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1340)

  Источник: [mpack-writer.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-861) · [Адаптер LMX: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5249) · [mpack-writer.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-872) · [Адаптер LMX: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6ae4f0263848e039).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L7025)

  Возвращает объем оставшегося места в buffer. Это значение может быть сброшено после записи, если byte сбрасываются в базовый stream.

  **Форма вызова [`mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L7025):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_left(input_writer)
  ```

  **Реализация в заголовке:** [mpack-writer.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  Источник: [mpack-writer.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018) · [mpack-writer.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b8976a67a745d6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L7032)

  Возвращает (текущий) размер buffer. Это может измениться после записи, если callback сброса изменит buffer.

  **Форма вызова [`mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L7032):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_size(input_writer)
  ```

  <a id="worked-capi_c65c200fe1e86757"></a>
  **Пример на LMX · `mpack_writer_buffer_size`**

  Сверим ответ `mpack_writer_buffer_size` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := document\binary\mpack\mpack_writer_buffer_size(writer)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [mpack-writer.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  Источник: [mpack-writer.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018) · [mpack-writer.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c65c200fe1e86757).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L7039)

  Возвращает количество byte, хранящихся в данный момент в buffer. Это может быть меньше общего количества записанных byte, если byte были сброшены в базовый stream.

  **Форма вызова [`mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L7039):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_used(input_writer)
  ```

  **Реализация в заголовке:** [mpack-writer.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  Источник: [mpack-writer.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018) · [mpack-writer.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7018)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4bdcb9ebc7c45162).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L7004)

  Запрашивает состояние ошибки средства записи MPack.

  **Форма вызова [`mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L7004):**

  ```lm2
  document\binary\mpack\mpack_writer_error(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если модуль записи находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6991)

  Источник: [mpack-writer.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6991) · [mpack-writer.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6991)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_031ac310a99cd714).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5425)

  Помещает средство записи в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5425):**

  ```lm2
  document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вам помечать ошибки извне, например, если вы проверяете данные во время их записи или если вы хотите отменить запись в середине документа. (Автор записи подтвердит, если вы попытаетесь уничтожить его без ошибок и с незамкнутыми составными type. В этом случае вам следует пометить mpack_error_data перед его уничтожением.)

  Если средство записи уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

  см.: mpack_writer_destroy
  см.: mpack_error_data

  </details>

  **Реализация C:** [mpack-writer.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-363)

  Источник: [mpack-writer.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-504) · [Адаптер LMX: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418) · [mpack-writer.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4faaa64440a4d631).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L7106)

  Сбрасывает любые буферизованные данные в базовый stream.

  **Форма вызова [`mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L7106):**

  ```lm2
  document\binary\mpack\mpack_writer_flush_message(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если средство записи подключено к socket и вы держите его открытым, вам нужно будет вызвать его после написания сообщения (или набора сообщений), чтобы данные действительно были отправлены.

  Нет необходимости вызывать это, если впоследствии вы не оставите средство записи открытым. Вы можете просто вызвать `mpack_writer_destroy()`, и он будет очищен перед очисткой.

  Это будет подтверждено, если записывающему устройству не назначена function очистки.

  Если отслеживание записи включено, это приведет к прерыванию и пометке @ref mpack_error_bug, если у средства записи есть какие-либо открытые составные type, гарантируя, что ни один составной type еще не открыт. Это предотвращает появление бесконечного сообщения из-за ошибки «отсутствует завершение».

  </details>

  **Реализация C:** [mpack-writer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-382)

  Источник: [mpack-writer.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043) · [mpack-writer.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4028be0111232b5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5602)

  Инициализирует модуль записи MPack с заданным buffer. Средство записи не принимает на себя владение buffer.

  **Форма вызова [`mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5602):**

  ```lm2
  document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попытка записи за пределы buffer приведет к ошибке mpack_error_too_big, если только с помощью mpack_writer_set_flush() не установлена function очистки. Чтобы использовать данные без очистки, вызовите mpack_writer_buffer_used(), чтобы определить количество записанных byte.

  </details>

  **Реализация C:** [mpack-writer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-124)

  Источник: [mpack-writer.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5593) · [mpack-writer.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5593)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_07873768560b69d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5433)

  Инициализирует модуль записи MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для mpack_writer_init(), которая может привести к сбою при настройке.

  **Форма вызова [`mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5433):**

  ```lm2
  document\binary\mpack\mpack_writer_init_error(input_writer input_error)
  ```

  **Реализация C:** [mpack-writer.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-139)

  Источник: [mpack-writer.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418) · [mpack-writer.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_673b615344c00b20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5182)

  Устарело.

  **Форма вызова [`mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5182):**

  ```lm2
  document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_writer_init_filename().

  </details>

  **Реализация в заголовке:** [mpack-writer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5175)

  Источник: [mpack-writer.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5175) · [mpack-writer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cbff09b5417446b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5189)

  Инициализирует модуль записи MPack, который записывает в файл.

  **Форма вызова [`mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5189):**

  ```lm2
  document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_memory, если выделение не удалось. mpack_error_io, если файл невозможно открыть.

  </details>

  **Реализация C:** [mpack-writer.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-350)

  Источник: [mpack-writer.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5175) · [mpack-writer.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_13c0e4297473490b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5616)

  Инициализирует модуль записи MPack, используя расширяемый buffer.

  **Форма вызова [`mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5616):**

  ```lm2
  document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Данные помещаются в данный pointer данных, если и когда средство записи уничтожается без ошибок. pointer данных имеет вид NULL во время записи и останется NULL в случае возникновения ошибки.

  Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  mpack_error_memory, если buffer не увеличивается при очистке.

  </details>

  **Реализация C:** [mpack-writer.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-276)

  Источник: [mpack-writer.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5607) · [mpack-writer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5607)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_076a676cd78471eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5588)

  Инициализирует модуль записи MPack, который записывает в libc FILE. Это можно использовать для записи в стандартный вывод или стандартный поток ошибок или в файл, открытый отдельно.

  **Форма вызова [`mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5588):**

  ```lm2
  document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: запись находится в буфере. Если вы хотите записать другие данные в FILE между сообщениями, вы должны сначала очистить его.

  см.: mpack_writer_flush_message

  </details>

  **Реализация C:** [mpack-writer.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-329)

  Источник: [mpack-writer.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-291) · [Адаптер LMX: document.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5577) · [mpack-writer.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5577)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6c37617af322963d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5524)

  Устанавливает function ошибки, которая будет вызываться, когда на записывающем устройстве отмечена ошибка.

  **Форма вызова [`mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5524):**

  ```lm2
  document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function ошибки.

  См. определение mpack_writer_error_t для получения дополнительной информации о том, что можно сделать с помощью callback при ошибке.

  см.: mpack_writer_error_t

  </details>

  **Реализация в заголовке:** [mpack-writer.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5517)

  Источник: [mpack-writer.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5517) · [mpack-writer.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5517)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fbe555075402e1db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5536)

  Устанавливает function сброса для записи данных, когда buffer заполнен.

  **Форма вызова [`mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5536):**

  ```lm2
  document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если function очистки не используется, попытка записи за пределы buffer приведет к результату mpack_error_too_big.

  Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи в function сброса.

  см.: mpack_writer_context()

  </details>

  **Реализация C:** [mpack-writer.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-147)

  Источник: [mpack-writer.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5529) · [mpack-writer.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5529)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_97db13325372ab5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5548)

  Устанавливает function удаления, которая будет вызываться при уничтожении средства записи.

  **Форма вызова [`mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5548):**

  ```lm2
  document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function удаления.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5541)

  Источник: [mpack-writer.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5541) · [mpack-writer.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5541)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_165b885842a63868).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5512)

  Устанавливает версию спецификации MessagePack, которая будет создана.

  **Форма вызова [`mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5512):**

  ```lm2
  document\binary\mpack\mpack_writer_set_version(input_writer input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать для взаимодействия со старыми библиотеками, которые не поддерживают новейшие функции MessagePack (например, type `str8`).

  примечание: для этого требуется `MPACK_COMPATIBILITY`.

  </details>

  **Реализация в заголовке:** [mpack-writer.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5505)

  Источник: [mpack-writer.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5505) · [mpack-writer.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5505)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e4fb99da4091d31b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5475)

  **Форма вызова [`mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5475):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
  ```

  **Реализация C:** [mpack-writer.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-50)

  **Реализация в заголовке:** [mpack-writer.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  Источник: [mpack-writer.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_317809427e13ad07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5481)

  **Форма вызова [`mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5481):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
  ```

  **Реализация C:** [mpack-writer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-55)

  **Реализация в заголовке:** [mpack-writer.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  Источник: [mpack-writer.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f66dcbc1716a3c2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5500)

  **Форма вызова [`mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5500):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
  ```

  **Реализация C:** [mpack-writer.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-40)

  **Реализация в заголовке:** [mpack-writer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:5492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5492)

  Источник: [mpack-writer.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:5492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5492)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8b2b1b22443529e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5487)

  **Форма вызова [`mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5487):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
  ```

  **Реализация C:** [mpack-writer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-45)

  **Реализация в заголовке:** [mpack-writer.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  Источник: [mpack-writer.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5462)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b4691253f72c131).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8369)

  Закодируйте сообщение buffer одного протокола из structure C в stream. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает src_struct, должна соответствовать описанию в field. Предполагается, что все обязательные field в structure заполнены.

  **Форма вызова [`pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8369):**

  ```lm2
  document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример использования:
  MyMessage msg = {};
  uint8_t buffer[64];
  pb_ostream_t stream;

  msg.field1 = 42;
  stream = pb_ostream_from_buffer(buffer, sizeof(buffer));
  pb_encode(&stream, MyMessage_fields, &msg);

  ******************
  Закодировать все field *
  *******************

  </details>

  **Реализация C:** [pb_encode.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-521)

  Источник: [pb_encode.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-517) · [pb_encode.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8354)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_33f10b4ea11fed0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:77 (nanopb: pb_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8354)

- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8402)

  Расширенная версия pb_encode с несколькими опциями управления процессом кодирования:

  **Форма вызова [`pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8402):**

  ```lm2
  document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PB_ENCODE_DELIMITED: добавьте длину сообщения в виде переменной.
  Соответствует writeDelimitedTo() в protobuf Google API.

  PB_ENCODE_NULLTERMINATED: . Добавьте к сообщению нулевой byte для завершения.
  Примечание. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_ENCODE_DELIMITED — лучший вариант для совместимости.

  </details>

  **Реализация C:** [pb_encode.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-545)

  Источник: [pb_encode.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8387) · [pb_encode.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8387)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_fd5681b3d8d2645f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:93 (nanopb: pb_encode_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8387)

- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8249)

  Закодируйте значение fixed32, sfixed32 или float. Вам нужно передать pointer на C-переменную размером 4 bytes.

  **Форма вызова [`pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8249):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
  ```

  **Реализация C:** [pb_encode.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-646)

  Источник: [pb_encode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240) · [pb_encode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_21725e27a32d82e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:170 (nanopb: pb_encode_fixed32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240)

- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8257)

  Закодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на C-переменную размером 8 bytes.

  **Форма вызова [`pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8257):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
  ```

  **Реализация C:** [pb_encode.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-663)

  Источник: [pb_encode.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240) · [pb_encode.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_88816a066ece8c87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:175 (nanopb: pb_encode_fixed64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8240)

- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8382)

  Закодируйте field подсообщения. Вам нужно передать array pb_field_t и pointer на структуру, как и в случае с pb_encode(). При этом подсообщение кодируется дважды: сначала для расчета размера сообщения, а затем для его фактической записи.

  **Форма вызова [`pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8382):**

  ```lm2
  document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
  ```

  **Реализация C:** [pb_encode.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-733)

  Источник: [pb_encode.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8354) · [pb_encode.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8354)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_59ee3ef668f7aa1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:189 (nanopb: pb_encode_submessage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8354)

- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8433)

  Закодируйте сообщение, чтобы получить размер закодированных данных, но не сохраняйте данные.

  **Форма вызова [`pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8433):**

  ```lm2
  document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
  ```

  **Реализация C:** [pb_encode.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-566)

  Источник: [pb_encode.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8421) · [pb_encode.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8421)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_2c2de848b28f8979).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:101 (nanopb: pb_get_encoded_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8421)

- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L8319)

  function для записи в stream pb_ostream_t. Вы можете использовать это, если вам нужно добавить к сообщению некоторые пользовательские заголовки.

  **Форма вызова [`pb_write`](../../docs/core_catalog/bindings/document.lm2#L8319):**

  ```lm2
  document\binary\nanopb\pb_write(input_stream input_buf input_count)
  ```

  **Реализация C:** [pb_encode.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-93)

  Источник: [pb_encode.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8307) · [pb_encode.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8307)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_7cbc287123f968c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:134 (nanopb: pb_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8307)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
