# Бинарные форматы данных

Бинарные форматы данных — библиотеки Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L652) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2788) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7911) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8649) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15475) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Байтовые буферы](document-binary--buffers.ru.md) | 51 |
| [Типы и значения](document-binary--values.ru.md) | 214 |
| [Декодирование и чтение — 1](document-binary--read-01.ru.md) | 302 |
| [Декодирование и чтение — 2](document-binary--read-02.ru.md) | 113 |
| [Кодирование и запись — 1](document-binary--write-01.ru.md) | 298 |
| [Кодирование и запись — 2](document-binary--write-02.ru.md) | 145 |

## Содержание

- [Контексты, параметры и ошибки](#purpose-configuration)
- [Деревья и обход](#purpose-trees)

<a id="purpose-configuration"></a>
## Контексты, параметры и ошибки

Контекст связывает формат с источником байтов, выходным буфером и обработкой ошибок. CMP и MPack работают с MessagePack, QCBOR и TinyCBOR — с CBOR, Nanopb — с Protocol Buffers.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data`, `buffer`, `buf`, `size` | Исходный или выходной буфер с длиной; пределы MPack ограничивают размер сообщения и число узлов, node_pool предоставляет заранее выделенные узлы. |
| `error`, `read`, `write`, `skip`, `context` | Callbacks ввода-вывода, обработки ошибок и завершения с пользовательским контекстом; close_when_done задаёт закрытие переданного файлового потока. |
| `str`, `bytes`, `message`, `format`, `varargs`, `print`, `istream`, `ostream` | Строка/байты сообщения, формат диагностического вывода или Nanopb-поток с описанием поля. Flags задаёт режим операции, uErr — сохраняемый код ошибки QCBOR. |

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L15519)

  **Форма вызова [`cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L15519):**

  ```lm2
  document\binary\tinycbor\cbor_error_string(input_error)
  ```

  **Реализация C:** [cborerrorstrings.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=ru#line-80)

  Источник: [cbor.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:15514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15514)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_af53907239dc3b15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:206 (tinycbor: cbor_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:15514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15514)

- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15619)

  Инициализирует анализатор CBOR для анализа byte `size`, начинающихся с buffer \a. При анализе будут использоваться flag, установленные в `flags.`. iterator для первого элемента возвращается в `it.`.

  **Форма вызова [`cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15619):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  structure `parser` должна оставаться допустимой на протяжении всего процесса декодирования. Совместное использование одного CborParser несколькими thread, выполняющими итерацию одновременно, не является thread-safe, но object можно скопировать, чтобы несколько thread могли выполнять итерацию.

  </details>

  **Реализация C:** [cborparser.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-336)

  Источник: [cborparser.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-326) · [cbor.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:15604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15604)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7bc3525d35c88fd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:355 (tinycbor: cbor_parser_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:15604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15604)

- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1205)

  Инициализирует context CMP.

  **Форма вызова [`cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1205):**

  ```lm2
  document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы не собираетесь читать, `read` может быть NULL, но вызов function `*read*` приведет к сбою; чека нет.

  `skip` может быть NULL, и в этом случае function пропуска будут использовать `read`.

  Если вы не собираетесь писать, `write` может быть NULL, но вызов function `*write*` приведет к сбою; чека нет.

  </details>

  **Реализация C:** [cmp.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-789)

  Источник: [cmp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1191) · [cmp.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1191)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3fede6602bf80f33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:137 (cmp: cmp_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1191)

- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2356)

  Возвращает версию MessagePack, используемую CMP.

  **Форма вызова [`cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2356):**

  ```lm2
  document\binary\cmp\cmp_mp_version()
  ```

  **Реализация C:** [cmp.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-803)

  Источник: [cmp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350) · [cmp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_08f8746b69de6589).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:145 (cmp: cmp_mp_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350)

- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2374)

  Возвращает строковое описание ошибки context CMP.

  **Форма вызова [`cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2374):**

  ```lm2
  document\binary\cmp\cmp_strerror(input_ctx)
  ```

  **Реализация C:** [cmp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-807)

  Источник: [cmp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:2367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2367) · [cmp.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:2367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2367)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_09dcba533d2ecf6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:148 (cmp: cmp_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:2367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2367)

- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2362)

  Возвращает версию CMP.

  **Форма вызова [`cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2362):**

  ```lm2
  document\binary\cmp\cmp_version()
  ```

  **Реализация C:** [cmp.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-799)

  Источник: [cmp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350) · [cmp.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_481dd9eb7c705fb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:142 (cmp: cmp_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2350)

- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2808)

  Реализуйте это и определите `MPACK_CUSTOM_ASSERT` для использования пользовательской function утверждения.

  **Форма вызова [`mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2808):**

  ```lm2
  document\binary\mpack\mpack_assert_fail(input_message)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не должна возвращать значение. Если это так, MPack выполнит `abort`().

  Если вы используете C++, обязательно включите `mpack.h` туда, где вы определяете это, чтобы получить правильную связь (или определите его extern "C" .)

  Утверждения используются только тогда, когда включен `MPACK_DEBUG`, и могут быть вызваны ошибками в MPack или ошибками из-за неправильного использования MPack.

  </details>

  **Реализация C:** [mpack-platform.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-59)

  Источник: [mpack-platform.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-891) · [Адаптер LMX: document.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2803) · [mpack-platform.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2803)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc6b05a21c9a44cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2815)

  Если у нас есть собственный обработчик утверждений, по умолчанию он оборачивается функцией разрыва. Это позволяет пользователям MPack реализовывать только mpack_assert_fail(), не беспокоясь о разнице между утверждением и прерыванием.

  **Форма вызова [`mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2815):**

  ```lm2
  document\binary\mpack\mpack_break_hit(input_message)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPACK_CUSTOM_BREAK доступен для определения отдельного обработчика прерывания (который необходим для набора модульных тестов), но для простоты он не предлагается в mpack-config.h.

  </details>

  **Реализация C — варианты исходников:** [mpack-platform.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-112) · [mpack-platform.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-116)

  Источник: [mpack-platform.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-103) · [mpack-platform.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1699) · [Адаптер LMX: document.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2803)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_259c0718e55d36e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2)

  **Форма вызова `mpack_break_hit_format`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mpack-platform.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-47)

  Источник: [mpack-platform.h:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1701) · [Описание LMX: archives_mpack.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dd858b6825ec94b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L5775)

  Преобразует ошибку MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

  **Форма вызова [`mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L5775):**

  ```lm2
  document\binary\mpack\mpack_error_to_string(input_error)
  ```

  **Реализация C:** [mpack-common.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-28)

  Источник: [mpack-common.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5769) · [mpack-common.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5769)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f23c0e829806d130).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:178 (mpack: mpack_error_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5769)

- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3532)

  **Форма вызова [`mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3532):**

  ```lm2
  document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
  ```

  **Реализация C:** [mpack-common.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-745)

  Источник: [mpack-common.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3524)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb9c78e4683bccee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:736 (mpack: mpack_print_file_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3524)

- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L6487)

  **Форма вызова [`mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L6487):**

  ```lm2
  document\binary\mpack\mpack_print_flush(input_print)
  ```

  **Реализация C:** [mpack-common.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-738)

  Источник: [mpack-common.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-734) · [Адаптер LMX: document.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6483)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fe2a7213dfc5307b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:734 (mpack: mpack_print_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-734) · [Адаптер LMX: document.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6483)

- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3024)

  Возвращает true, если данная string не содержит нулевых byte.

  **Форма вызова [`mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3024):**

  ```lm2
  document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
  ```

  **Реализация C:** [mpack-common.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-699)

  Источник: [mpack-common.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1174) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016) · [mpack-common.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1177) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e929009c2c9d9af3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1177 (mpack: mpack_str_check_no_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1177) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L3031)

  Возвращает true, если заданная string UTF-8  действительна.

  **Форма вызова [`mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L3031):**

  ```lm2
  document\binary\mpack\mpack_utf8_check(input_str input_bytes)
  ```

  **Реализация C:** [mpack-common.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-691)

  Источник: [mpack-common.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016) · [mpack-common.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bbbb000d8d92d23f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1167 (mpack: mpack_utf8_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3038)

  Возвращает true, если заданная string UTF-8  действительна и не содержит нулевых символов.

  **Форма вызова [`mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3038):**

  ```lm2
  document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
  ```

  **Реализация C:** [mpack-common.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-695)

  Источник: [mpack-common.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1169) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016) · [mpack-common.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cb79da0415c2c689).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1172 (mpack: mpack_utf8_check_no_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3016)

- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L8188)

  **Форма вызова [`pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L8188):**

  ```lm2
  document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
  ```

  **Реализация C:** [pb_common.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-300)

  Источник: [pb.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8179)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_3eab66be499737ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb](https://github.com/nanopb/nanopb)

- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7920)

  Проверьте текстовую string UTF-8 .

  **Форма вызова [`pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7920):**

  ```lm2
  document\binary\nanopb\pb_validate_utf8(input_s)
  ```

  <a id="worked-capi_a91b7bd7b30e865e"></a>
  **Пример на LMX · `pb_validate_utf8`**

  Сохраним ответ `pb_validate_utf8` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\nanopb\pb_validate_utf8(s)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pb_common.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-334)

  Источник: [pb_common.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7914) · [pb_common.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7914)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_a91b7bd7b30e865e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:41 (nanopb: pb_validate_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7914)

- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L8709)

  Получить string, описывающую error code.

  **Результат:** string с описанием ошибки, завершающаяся NULL, или «Неопознанная ошибка», если ошибка неизвестна.

  Это не является thread-safe, поскольку для форматирования используется статический buffer, но это всего лишь диагностика, а единственным последствием является неправильное описание.

  **Форма вызова [`qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L8709):**

  ```lm2
  document\binary\qcbor\qcbor_err_to_str(input_uErr)
  ```

  **Реализация C:** [qcbor_err_to_str.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_err_to_str.c&lang=ru#line-22)

  Источник: [qcbor_common.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:8700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8700) · [qcbor_common.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:8700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8700)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_613a46034d7a217c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

<a id="example-capi_08f8746b69de6589"></a>
### Пример на LMX · `cmp_mp_version`

Собеседник использует пятую редакцию формата MessagePack. Проверим редакцию, с которой работает CMP.

```lm2
MessagePackRevision:
    return: uint32_t
    run:
        return: document\binary\cmp\cmp_mp_version()
```

Функция возвращает 5. Это номер спецификации формата, у самой библиотеки своя нумерация выпусков.

[`cmp_mp_version`](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_08f8746b69de6589) · [Исходные данные](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L45) · [Проверка вызова](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L58)

**Практические примеры**

- [Записать и прочитать массив MessagePack](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#scenario-more_data_cmp_messagepack)

<a id="purpose-trees"></a>
## Деревья и обход

MPack может разобрать сообщение в дерево и предоставить корневой узел для последующего обхода. Дерево владеет своим состоянием; буфер исходных данных сохраняют согласно выбранному способу загрузки.

| Аргументы | Назначение и использование |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Исходный или выходной буфер с длиной; пределы MPack ограничивают размер сообщения и число узлов, node_pool предоставляет заранее выделенные узлы. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | Callbacks ввода-вывода, обработки ошибок и завершения с пользовательским контекстом; close_when_done задаёт закрытие переданного файлового потока. |

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13890)

  Продвинуть вывод суммы, предполагая, что она была записана вызывающим абонентом.

  **Форма вызова [`UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13890):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function для увеличения длины данных. См. qcbor/UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-329)

  Источник: [UsefulBuf.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-326) · [UsefulBuf.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1343) · [Адаптер LMX: document.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13881)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_158568affc2b0550).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1358 (qcbor: UsefulOutBuf_Advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1358) · [Адаптер LMX: document.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13881)

- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4935)

  **Форма вызова [`mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4935):**

  ```lm2
  document\binary\mpack\mpack_track_peek_element(input_track input_read)
  ```

  **Реализация C:** [mpack-common.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-483)

  Источник: [mpack-common.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4922)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_85e623e5fbcb75d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1145 (mpack: mpack_track_peek_element)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4922)

- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6967)

  Возвращает пользовательский context для callback дерева.

  **Форма вызова [`mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6967):**

  ```lm2
  document\binary\mpack\mpack_tree_context(input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_tree_set_context
  см.: mpack_tree_init_stream

  </details>

  **Реализация в заголовке:** [mpack-node.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6961)

  Источник: [mpack-node.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6961) · [mpack-node.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ea234ce4878c7653).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:549 (mpack: mpack_tree_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6961)

- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6921)

  Уничтожает дерево.

  **Форма вызова [`mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6921):**

  ```lm2
  document\binary\mpack\mpack_tree_destroy(input_tree)
  ```

  **Реализация C:** [mpack-node.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1218)

  Источник: [mpack-node.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915) · [mpack-node.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d82bd3f9b9389285).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:529 (mpack: mpack_tree_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915)

- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6927)

  Возвращает состояние ошибки дерева.

  **Форма вызова [`mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6927):**

  ```lm2
  document\binary\mpack\mpack_tree_error(input_tree)
  ```

  **Реализация в заголовке:** [mpack-node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915)

  Источник: [mpack-node.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915) · [mpack-node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4ff9db1471756334).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:508 (mpack: mpack_tree_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6915)

- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5030)

  Помещает дерево в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5030):**

  ```lm2
  document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

  Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

  </details>

  **Реализация C:** [mpack-node.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1233)

  Источник: [mpack-node.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023) · [mpack-node.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8e68a095e8fb8e30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:593 (mpack: mpack_tree_flag_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023)

- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L4970)

  Устарело.

  **Форма вызова [`mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L4970):**

  ```lm2
  document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tree_init_data().

  </details>

  **Реализация в заголовке:** [mpack-node.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961)

  Источник: [mpack-node.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961) · [mpack-node.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b5f4785bd744c09f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:325 (mpack: mpack_tree_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961)

- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L4978)

  Инициализирует анализатор дерева с заданными данными.

  **Форма вызова [`mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L4978):**

  ```lm2
  document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа. Дерево будет выделять страницы узлов по мере необходимости и освобождать их при уничтожении.

  Дерево необходимо уничтожить с помощью mpack_tree_destroy().

  Любые datatype string или blob ссылаются на исходные данные, поэтому данный pointer данных должен оставаться действительным до тех пор, пока дерево не будет уничтожено.

  </details>

  **Реализация C:** [mpack-node.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1019)

  Источник: [mpack-node.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961) · [mpack-node.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b9db04ab02eec767).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:318 (mpack: mpack_tree_init_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4961)

- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L5038)

  Инициализирует дерево MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для другой function <tt>mpack_tree_init*()</tt> , установка которой может привести к сбою.

  **Форма вызова [`mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L5038):**

  ```lm2
  document\binary\mpack\mpack_tree_init_error(input_tree input_error)
  ```

  **Реализация C:** [mpack-node.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1063)

  Источник: [mpack-node.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023) · [mpack-node.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ed9fb60c06aea73e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:379 (mpack: mpack_tree_init_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5023)

- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L4991)

  Устарело.

  **Форма вызова [`mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L4991):**

  ```lm2
  document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tree_init_filename().

  </details>

  **Реализация в заголовке:** [mpack-node.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982)

  Источник: [mpack-node.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982) · [mpack-node.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_89b5ec8723c3ebc8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:400 (mpack: mpack_tree_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982)

- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5000)

  Инициализирует дерево для анализа данного файла. Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

  **Форма вызова [`mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5000):**

  ```lm2
  document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файл открывается, полностью загружается в memory и закрывается до возврата этого вызова.

  </details>

  **Реализация C:** [mpack-node.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1203)

  Источник: [mpack-node.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982) · [mpack-node.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e000073b4aad11ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:393 (mpack: mpack_tree_init_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4982)

- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L5018)

  Инициализирует анализатор дерева с заданными данными, используя заданный пул данных узла для хранения результатов.

  **Форма вызова [`mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L5018):**

  ```lm2
  document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа.

  Если данные не помещаются в пул, в дереве будет помечен флаг `mpack_error_too_big`.

  Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

  </details>

  **Реализация C:** [mpack-node.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1039)

  Источник: [mpack-node.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:5005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5005) · [mpack-node.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:5005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5005)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93e2e3aadc3dcf0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:371 (mpack: mpack_tree_init_pool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:5005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5005)

- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5109)

  Инициализирует дерево для анализа данного libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

  **Форма вызова [`mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5109):**

  ```lm2
  document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

  FILE полностью загружается в memory (и закрывается, если требуется) до возврата этого вызова.

  предупреждение: дерево прочитает все данные в FILE перед их анализом. Если это используется на стандартном вводе, parser будет блокироваться до тех пор, пока не закроется, даже если в него было записано полное сообщение!

  </details>

  **Реализация C:** [mpack-node.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1193)

  Источник: [mpack-node.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:5096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5096) · [mpack-node.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:5096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5096)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4e18b47ce8fa9e08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:424 (mpack: mpack_tree_init_stdfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:5096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5096)

- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5067)

  Инициализирует анализатор дерева из неограниченного stream или stream неизвестной длины.

  **Форма вызова [`mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5067):**

  ```lm2
  document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализатор можно использовать для чтения одного сообщения из stream неизвестной длины или нескольких сообщений из неограниченного stream, что позволяет использовать его для связи RPC. Вызовите `mpack_tree_parse`() для анализа сообщения из блокирующего stream или `mpack_tree_try_parse`() для неблокирующего stream.

  stream будет использовать расширяемый внутренний buffer для хранения самого последнего сообщения, а также выделенные страницы узлов для дерева синтаксического анализа.

  В этой function должны быть указаны максимальные допуски на размер сообщения и количество узлов (поскольку stream не ограничен). Их можно изменить позже с помощью mpack_tree_set_limits().

  mpack_node_data_t  для размера узлов.

  см.: mpack_tree_read_t
  см.: mpack_reader_context()

  </details>

  **Реализация C:** [mpack-node.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1072)

  Источник: [mpack-node.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5055) · [mpack-node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5055)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2428ea94225aa229).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:356 (mpack: mpack_tree_init_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5055)

- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6986)

  Анализирует сообщение MessagePack в дереве immutable узлов.

  **Форма вызова [`mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6986):**

  ```lm2
  document\binary\mpack\mpack_tree_parse(input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха корневой узел будет доступен под именем `mpack_tree_root`().
  В противном случае будет отмечена соответствующая ошибка.

  Его можно вызывать повторно для анализа серии сообщений из источника данных. При этом все предыдущие узлы этого дерева и их содержимое (включая корневой узел) становятся недействительными.

  Если это вызывается с stream (см. `mpack_tree_init_stream`()), stream должен блокироваться до тех пор, пока данные не станут доступны. (В противном случае, если это вызывается в неблокирующем stream, синтаксический анализ завершится с ошибкой `mpack_error_io`, когда function заполнения вернет 0.)

  Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

  </details>

  **Реализация C:** [mpack-node.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-939)

  Источник: [mpack-node.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6981) · [mpack-node.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6981)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_eef4ec5a7dc3f07d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:470 (mpack: mpack_tree_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6981)

- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6947)

  Возвращает корневой узел дерева, если дерево не находится в состоянии ошибки. В противном случае возвращает нулевой узел.

  **Форма вызова [`mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6947):**

  ```lm2
  document\binary\mpack\mpack_tree_root(input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_tree_parse() никогда не вызывался, дерево подтвердит.

  Древовидные function

  предупреждение: перед вызовом этого метода необходимо вызвать mpack_tree_parse(). Если

  </details>

  **Реализация C:** [mpack-node.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-993)

  Источник: [mpack-node.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-989) · [mpack-node.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6931)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f8e99d1f938a5226).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:503 (mpack: mpack_tree_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6931)

- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5091)

  Устанавливает пользовательский pointer для передачи в callback дерева, такие как демонтаж.

  **Форма вызова [`mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5091):**

  ```lm2
  document\binary\mpack\mpack_tree_set_context(input_tree input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mpack_reader_context()

  </details>

  **Реализация в заголовке:** [mpack-node.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5084)

  Источник: [mpack-node.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5084) · [mpack-node.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5084)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c805ded352b63f2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:539 (mpack: mpack_tree_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5084)

- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5050)

  Устанавливает function ошибки, которая будет вызываться, когда в дереве отмечена ошибка.

  **Форма вызова [`mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5050):**

  ```lm2
  document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function ошибки.

  См. определение mpack_tree_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

  см.: mpack_tree_error_t

  </details>

  **Реализация в заголовке:** [mpack-node.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5043)

  Источник: [mpack-node.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-553) · [Адаптер LMX: document.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5043) · [mpack-node.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5043)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7c545f350576b7e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:566 (mpack: mpack_tree_set_error_handler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5043)

- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5136)

  Устанавливает максимальный размер byte и максимальное количество узлов, разрешенных для одного сообщения.

  **Форма вызова [`mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5136):**

  ```lm2
  document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию используется SIZE_MAX (без ограничений), если не вызывается `mpack_tree_init_stream`() (где требуются максимальные значения).

  Если используется пул узлов, предел узлов равен меньшему из этого предела и размера пула.

  mpack_node_data_t для размера узлов.

  </details>

  **Реализация C:** [mpack-node.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1089)

  Источник: [mpack-node.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:5128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5128) · [mpack-node.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:5128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5128)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cffb990a5e1d2993).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:450 (mpack: mpack_tree_set_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:5128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5128)

- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5079)

  Устанавливает function удаления, которая будет вызываться при уничтожении дерева.

  **Форма вызова [`mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5079):**

  ```lm2
  document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function удаления.

  </details>

  **Реализация в заголовке:** [mpack-node.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5072)

  Источник: [mpack-node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:5072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5072) · [mpack-node.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5072)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c2bc267336e27c1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:579 (mpack: mpack_tree_set_teardown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5072)

- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6977)

  Возвращает размер текущего проанализированного сообщения в byte.

  **Форма вызова [`mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6977):**

  ```lm2
  document\binary\mpack\mpack_tree_size(input_tree)
  ```

  <a id="worked-capi_a5ac14d4475c244a"></a>
  **Пример на LMX · `mpack_tree_size`**

  Сравним результат `mpack_tree_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\binary\mpack\mpack_tree_size(tree)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в buffer есть что-то после object MessagePack, это можно использовать для его поиска.

  Это значение равно нулю, если во время анализа дерева произошла ошибка (поскольку часть данных, которую занимает первый полный object, не может быть определена, если данные недействительны или повреждены).

  </details>

  **Реализация в заголовке:** [mpack-node.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6971)

  Источник: [mpack-node.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6971) · [mpack-node.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6971)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a5ac14d4475c244a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:522 (mpack: mpack_tree_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6971)

- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6957)

  Пытается проанализировать сообщение MessagePack из неблокирующего stream в дерево immutable узлов.

  **Форма вызова [`mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6957):**

  ```lm2
  document\binary\mpack\mpack_tree_try_parse(input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В дерево в mpack_tree_init_stream() должна быть передана неблокирующая function чтения.

  Если это возвращает true, сообщение доступно в mpack_tree_root(). Узлы дерева и данные будут действительны до следующего запуска анализа.

  Если это возвращает false, сообщение недоступно, поскольку либо еще недостаточно данных, либо произошла ошибка. Вы должны проверять дерево на наличие ошибок всякий раз, когда это возвращает false. Если ошибки нет, попробуйте еще раз позже, когда будет доступно больше данных. (Вам потребуется выбрать()/poll() для базового socket или использовать какой-либо другой асинхронный механизм, чтобы определить, когда у него есть данные.)

  Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

  см.: mpack_tree_init_stream()

  </details>

  **Реализация C:** [mpack-node.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-970)

  Источник: [mpack-node.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:6951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6951) · [mpack-node.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:6951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6951)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b06c3d134583060c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:494 (mpack: mpack_tree_try_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:6951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6951)

- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L8009)

  Инициализируйте structure iterator field в начале. Возвращает false, если type сообщения пуст.

  **Форма вызова [`pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L8009):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
  ```

  **Реализация C:** [pb_common.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-156)

  Источник: [pb_common.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-14) · [Адаптер LMX: document.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7998) · [pb_common.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7998)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_eb471c4867fb7323).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:16 (nanopb: pb_field_iter_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7998)

- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7993)

  То же, что pb_field_iter_begin(), но для константного pointer сообщения. Обратите внимание, что pointer в pb_field_iter_t не будут константными, но их не следует записывать при использовании этих function.

  **Форма вызова [`pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7993):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
  ```

  **Реализация C:** [pb_common.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-290)

  Источник: [pb_common.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:7981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7981) · [pb_common.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:7981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7981)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_b893e321c12cd883).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:24 (nanopb: pb_field_iter_begin_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:7981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7981)

- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L8024)

  Получите iterator field для field расширения.

  **Форма вызова [`pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L8024):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
  ```

  **Реализация C:** [pb_common.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-166)

  Источник: [pb_common.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014) · [pb_common.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_578b259e10b59f75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:19 (nanopb: pb_field_iter_begin_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014)

- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7976)

  **Форма вызова [`pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7976):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
  ```

  **Реализация C:** [pb_common.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-295)

  Источник: [pb_common.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:7967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7967)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_3eb6e85baedeaa3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:25 (nanopb: pb_field_iter_begin_extension_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:7967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7967)

- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L8038)

  Перемещайте iterator до тех пор, пока он не укажет на field с данным тегом. Возвращает false, если такого field не существует.

  **Форма вызова [`pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L8038):**

  ```lm2
  document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
  ```

  **Реализация C:** [pb_common.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-195)

  Источник: [pb_common.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8029) · [pb_common.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8029)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_9b9ee467dc069452).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:33 (nanopb: pb_field_iter_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8029)

- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L8542)

  Найдите field type PB_LTYPE_EXTENSION или верните false, если оно не найдено. В сообщении может быть только одно field диапазона расширений.

  **Форма вызова [`pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L8542):**

  ```lm2
  document\binary\nanopb\pb_field_iter_find_extension(input_iter)
  ```

  **Реализация C:** [pb_common.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-246)

  Источник: [pb_common.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534) · [pb_common.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_0ce51e3e884ffe94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:37 (nanopb: pb_field_iter_find_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534)

- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L8549)

  Переместить iterator к следующему field. Возвращает false, когда iterator возвращается к первому field.

  **Форма вызова [`pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L8549):**

  ```lm2
  document\binary\nanopb\pb_field_iter_next(input_iter)
  ```

  **Реализация C:** [pb_common.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-188)

  Источник: [pb_common.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534) · [pb_common.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_b1fbdf1349b110c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:29 (nanopb: pb_field_iter_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8534)

[Все группы операторов](../operators.ru.md)
