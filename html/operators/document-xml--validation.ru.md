# DTD и проверка документа

DTD и проверка документа — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L104977) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-validation"></a>
## DTD и проверка документа

DTD задаёт объявления элементов, атрибутов и сущностей. Проверка сопоставляет документ с этими объявлениями; функции writer для DTD формируют текст объявления, а не проверяют документ.

### Запись объявлений DTD

| Аргументы | Назначение и использование |
| --- | --- |
| `writer` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `pubid`, `sysid`, `content` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer и формат объявления; pe выбирает parameter entity, ndataid задаёт notation внешней неразобранной сущности, subset — текст DTD. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L117660)

  Завершите XML-файл DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L117660):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTD(input_writer)
  ```

  <a id="worked-capi_6bfb57516dce31b2"></a>
  **Пример на LMX · `xmlTextWriterEndDTD`**

  Сверим ответ `xmlTextWriterEndDTD` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlTextWriterEndDTD(writer)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [xmlwriter.c:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2855)

  Источник: [xmlwriter.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2848) · [xmlwriter.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-308) · [Адаптер LMX: document.lm2:117625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6bfb57516dce31b2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L117667)

  Завершите список атрибутов xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L117667):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDAttlist(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3344)

  Источник: [xmlwriter.c:3337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3337) · [xmlwriter.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:117625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a61c66b5c43f7542).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L117674)

  Завершите элемент xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L117674):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDElement(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3117)

  Источник: [xmlwriter.c:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3110) · [xmlwriter.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:117625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_026b7e57b1db7507).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L117681)

  Завершите объект xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L117681):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDEntity(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3585)

  Источник: [xmlwriter.c:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3578) · [xmlwriter.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:117625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5df57ce24fac0a23).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L113535)

  DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L113535):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTD(input_writer input_name input_pubid input_sysid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите XML-файл DTD.

  </details>

  **Реализация C:** [xmlwriter.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2720)

  Источник: [xmlwriter.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2710) · [xmlwriter.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:113524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c8bd681fe778d17).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113245)

  Определение списка атрибутов DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113245):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDAttlist(input_writer input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите XML-файл DTD ATTLIST..

  </details>

  **Реализация C:** [xmlwriter.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3259)

  Источник: [xmlwriter.c:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3251) · [xmlwriter.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:113228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_158b5d4c447ff4a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113253)

  Определение элемента DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113253):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDElement(input_writer input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите элемент xml DTD.

  </details>

  **Реализация C:** [xmlwriter.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3032)

  Источник: [xmlwriter.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3024) · [xmlwriter.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-339) · [Адаптер LMX: document.lm2:113228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d9cd1b14cc5b1c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L113110)

  Определение сущности DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L113110):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDEntity(input_writer input_pe input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите XML-файл DTD ATTLIST..

  </details>

  **Реализация C:** [xmlwriter.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3487)

  Источник: [xmlwriter.c:3478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3478) · [xmlwriter.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:113099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_da31f2a133cb9acf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L113492)

  Напишите DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L113492):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTD(input_writer input_name input_pubid input_sysid input_subset)
  ```

  **Реализация C:** [xmlwriter.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2997)

  Источник: [xmlwriter.c:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2986) · [xmlwriter.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:113480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_718acdb1b7d1f13c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113392)

  Напишите DTD ATTLIST.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113392):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDAttlist(input_writer input_name input_content)
  ```

  **Реализация C:** [xmlwriter.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3450)

  Источник: [xmlwriter.c:3441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3441) · [xmlwriter.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:113373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fe6d907f2dcf766).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113401)

  Напишите элемент DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113401):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDElement(input_writer input_name input_content)
  ```

  **Реализация C:** [xmlwriter.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3223)

  Источник: [xmlwriter.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3214) · [xmlwriter.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:113373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a048fa0eb5007e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L113167)

  Напишите сущность DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L113167):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid input_content)
  ```

  **Реализация C:** [xmlwriter.c:3707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3707)

  Источник: [xmlwriter.c:3694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3694) · [xmlwriter.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:113152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df084bc4133e66ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113186)

  Напишите внешнюю сущность DTD. Объект должен быть запущен с #xmlTextWriterStartDTDEntity.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113186):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid)
  ```

  **Реализация C:** [xmlwriter.c:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3780)

  Источник: [xmlwriter.c:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3768) · [xmlwriter.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:113172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f3a93dcb4c4b2463).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L113585)

  Запишите содержимое внешнего объекта DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L113585):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntityContents(input_writer input_pubid input_sysid input_ndataid)
  ```

  **Реализация C:** [xmlwriter.c:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3826)

  Источник: [xmlwriter.c:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3816) · [xmlwriter.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:113574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16b402ee722004bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113147)

  Напишите внутреннюю сущность DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113147):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDInternalEntity(input_writer input_pe input_name input_content)
  ```

  **Реализация C:** [xmlwriter.c:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3738)

  Источник: [xmlwriter.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3728) · [xmlwriter.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:113135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b80508aa1d4120a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L113545)

  Определение обозначения DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L113545):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDNotation(input_writer input_name input_pubid input_sysid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Напишите сущность DTD.

  </details>

  **Реализация C:** [xmlwriter.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3956)

  Источник: [xmlwriter.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3946) · [xmlwriter.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:113524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5ed4629630027322).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f)

  DTD удобные function

  **Форма вызова `xmlTextWriterWriteFormatDTD`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2935)

  Источник: [xmlwriter.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-310) · [Описание LMX: scientific_formats_libxml2.lmx:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1423) · [xmlwriter.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-314) · [Описание LMX: scientific_formats_libxml2.lmx:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1423)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1a55fb169581992f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac)

  DTD Удобные function определения списка атрибутов

  **Форма вызова `xmlTextWriterWriteFormatDTDAttlist`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3396)

  Источник: [xmlwriter.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-378) · [Описание LMX: scientific_formats_libxml2.lmx:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1424) · [xmlwriter.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-382) · [Описание LMX: scientific_formats_libxml2.lmx:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_003209f3e09701ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e)

  DTD Удобные function определения элемента

  **Форма вызова `xmlTextWriterWriteFormatDTDElement`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3169)

  Источник: [xmlwriter.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-348) · [Описание LMX: scientific_formats_libxml2.lmx:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1425) · [xmlwriter.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-352) · [Описание LMX: scientific_formats_libxml2.lmx:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_995ce271d0a52e1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777)

  DTD Удобные function определения объекта

  **Форма вызова `xmlTextWriterWriteFormatDTDInternalEntity`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3644)

  Источник: [xmlwriter.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-408) · [Описание LMX: scientific_formats_libxml2.lmx:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1426) · [xmlwriter.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-412) · [Описание LMX: scientific_formats_libxml2.lmx:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1426)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd4c6b18ab159777).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L113444)

  Напишите DTD с форматированной частью объявлений разметки.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L113444):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTD(input_writer input_name input_pubid input_sysid input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2964)

  Источник: [xmlwriter.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2952) · [xmlwriter.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:113429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dcc8d03ee95773e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113315)

  Напишите отформатированный DTD ATTLIST..

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L113315):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDAttlist(input_writer input_name input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3421)

  Источник: [xmlwriter.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3411) · [xmlwriter.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:113292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4fe618a16f0a6b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113325)

  Напишите отформатированный элемент DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L113325):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDElement(input_writer input_name input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:3194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3194)

  Источник: [xmlwriter.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3184) · [xmlwriter.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-357) · [Адаптер LMX: document.lm2:113292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c92e99246467268a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113130)

  Запишите отформатированный внутренний объект DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113130):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDInternalEntity(input_writer input_pe input_name input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:3672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3672)

  Источник: [xmlwriter.c:3661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-3661) · [xmlwriter.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:113115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06b48d75e9902be9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Проверка документа и значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | Проверяемый документ, узел или текстовое значение с длиной, а также DTD/Relax NG/XSD-модель. QName/namespace задают имя проверяемого элемента. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116931)

  **Результат:** context проверки.

  **Форма вызова [`xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116931):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetValidCtxt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3295)

  Источник: [parserInternals.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3288) · [parser.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1936) · [Адаптер LMX: document.lm2:116925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ec2ebaa42c89d1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L111648)

  Подтвердить документ.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L111648):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDocument(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично #xmlValidateDocument, но использует обработчик ошибок context анализатора.

  Опцию XML_PARSE_DTDLOAD следует включить в context синтаксического анализатора, чтобы внешние объекты работали.

  с: 2.14.0

  </details>

  **Реализация C:** [valid.c:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6380)

  Источник: [valid.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6365) · [parser.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1530) · [Адаптер LMX: document.lm2:111639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111639)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b217c1560f490885).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L111664)

  Проверьте документ на соответствие DTD.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L111664):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDtd(input_ctxt input_doc input_dtd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично #xmlValidateDtd, но использует обработчик ошибок context анализатора.

  с: 2.14.0

  </details>

  **Реализация C:** [valid.c:6118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6118)

  Источник: [valid.c:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6105) · [parser.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1533) · [Адаптер LMX: document.lm2:111653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9504dafc05a868de).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117770)

  Освободите structure context проверки.

  **Форма вызова [`xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117770):**

  ```lm2
  document\xml\libxml2\xmlFreeValidCtxt(input_arg1)
  ```

  **Реализация C:** [valid.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-683)

  Источник: [valid.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-677) · [valid.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:117765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9663ba690f3ce2e9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L117824)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L117824):**

  ```lm2
  document\xml\libxml2\xmlIsBaseChar(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsBaseChar_ch или #xmlIsBaseCharQ.

  </details>

  **Реализация C:** [chvalid.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-87)

  Источник: [chvalid.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-80) · [chvalid.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a660bfa071fdc92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L117830)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L117830):**

  ```lm2
  document\xml\libxml2\xmlIsBlank(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsBlank_ch или #xmlIsBlankQ.

  </details>

  **Реализация C:** [chvalid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-99)

  Источник: [chvalid.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-92) · [chvalid.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_66ca1f3c23b7103c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L117836)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L117836):**

  ```lm2
  document\xml\libxml2\xmlIsChar(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsChar_ch или #xmlIsCharQ.

  </details>

  **Реализация C:** [chvalid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-111)

  Источник: [chvalid.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-104) · [chvalid.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_546903b7b98feb45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L117842)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L117842):**

  ```lm2
  document\xml\libxml2\xmlIsCombining(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsCombiningQ.

  </details>

  **Реализация C:** [chvalid.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-123)

  Источник: [chvalid.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-116) · [chvalid.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b78bfcc1fa497252).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L117848)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L117848):**

  ```lm2
  document\xml\libxml2\xmlIsDigit(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsDigit_ch или #xmlIsDigitQ.

  </details>

  **Реализация C:** [chvalid.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-135)

  Источник: [chvalid.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-128) · [chvalid.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf9aa9c3346a9041).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L117854)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L117854):**

  ```lm2
  document\xml\libxml2\xmlIsExtender(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsExtender_ch или #xmlIsExtenderQ.

  </details>

  **Реализация C:** [chvalid.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-147)

  Источник: [chvalid.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-140) · [chvalid.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae6146a8c138b3f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L109717)

  Определите, имеет ли атрибут type ID. Если у нас есть DTD(s), то это делается, если была запрошена загрузка DTD. В случае документов HTML, анализируемых с помощью анализатора HTML, обнаружение ID выполняется систематически.

  **Результат:** 0 или 1 в зависимости от результата поиска или -1, если memory allocation не удалось.

  **Форма вызова [`xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L109717):**

  ```lm2
  document\xml\libxml2\xmlIsID(input_doc input_elem input_attr)
  ```

  **Реализация C:** [valid.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2326)

  Источник: [valid.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2313) · [valid.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:109705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109705)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_63fafcd16ed9c0b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L117860)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L117860):**

  ```lm2
  document\xml\libxml2\xmlIsIdeographic(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsIdeographicQ.

  </details>

  **Реализация C:** [chvalid.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-159)

  Источник: [chvalid.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-152) · [chvalid.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_644171fc08bb8b74).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L109180)

  Найдите в DTD, принимает ли элемент смешанный контент или ANY (в основном, если он должен принимать дочерние элементы текста).

  **Результат:** 0, если нет, 1, если да, и -1, если описание элемента недоступно.

  **Форма вызова [`xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L109180):**

  ```lm2
  document\xml\libxml2\xmlIsMixedElement(input_doc input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3031)

  Источник: [valid.c:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3018) · [valid.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:109170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d52c3619d8d23a13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L117866)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова [`xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L117866):**

  ```lm2
  document\xml\libxml2\xmlIsPubidChar(input_ch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlIsPubidChar_ch или #xmlIsPubidCharQ.

  </details>

  **Реализация C:** [chvalid.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-171)

  Источник: [chvalid.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-164) · [chvalid.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:117818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_977e5959e439679b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L109701)

  Определите, имеет ли атрибут type Ref. В случае, если у нас есть DTD(s), тогда это просто, в противном случае мы используем эвристику: имя Ref (прописные или строчные буквы).

  **Результат:** 0 или 1 в зависимости от результата поиска.

  **Форма вызова [`xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L109701):**

  ```lm2
  document\xml\libxml2\xmlIsRef(input_doc input_elem input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать. Эта function будет удалена из публичного API.

  </details>

  **Реализация C:** [valid.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2658)

  Источник: [valid.c:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2644) · [valid.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:109689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a4c3d2b329b3b8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L114589)

  Выделить/освободить context проверки

  **Результат:** новый context проверки или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L114589):**

  ```lm2
  document\xml\libxml2\xmlNewValidCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделите structure context проверки.

  </details>

  **Реализация C:** [valid.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-664)

  Источник: [valid.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-658) · [valid.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:114582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74805546136987d9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L112546)

  Используйте схему RelaxNG для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `rng` — NULL, то проверка схемы RelaxNG деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L112546):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidate(input_reader input_rng)
  ```

  **Реализация C:** [xmlreader.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4364)

  Источник: [xmlreader.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4353) · [xmlreader.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-301) · [Адаптер LMX: document.lm2:112536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a8b8c49d21d9449f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L112867)

  Используйте context схемы RelaxNG для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `ctxt` — NULL, то проверка схемы RelaxNG деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L112867):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidateCtxt(input_reader input_ctxt input_options)
  ```

  **Реализация C:** [xmlreader.c:4346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4346)

  Источник: [xmlreader.c:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4334) · [xmlreader.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:112855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_297e212b4f9b914c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L112560)

  Используйте W3C XSD schema для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `xsd` — NULL, то проверка схемы XML деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L112560):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidate(input_reader input_xsd)
  ```

  **Реализация C:** [xmlreader.c:4327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4327)

  Источник: [xmlreader.c:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4316) · [xmlreader.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:112550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c1147984bfecf67c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L112900)

  Используйте context W3C XSD schema для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `ctxt` — NULL, то проверка схемы XML деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L112900):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidateCtxt(input_reader input_ctxt input_options)
  ```

  **Реализация C:** [xmlreader.c:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4309)

  Источник: [xmlreader.c:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4297) · [xmlreader.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:112888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddbfcca0964dfb19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L113874)

  Выполняет связанный с проверкой дополнительный шаг нормализации значений атрибутов:

  **Результат:** новая нормализованная string, если нормализация необходима, в противном случае NULL. Вызывающий должен освободить возвращаемое значение.

  **Форма вызова [`xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L113874):**

  ```lm2
  document\xml\libxml2\xmlValidCtxtNormalizeAttributeValue(input_ctxt input_doc input_elem input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Если объявленное значение не CDATA, то процессор XML должен дополнительно обработать нормализованное значение атрибута, отбрасывая все начальные и конечные символы пробела (\#x20) и заменяя последовательности символов пробела (\#x20) одним символом пробела (\#x20).

  Также проверьте VC: Автономная декларация документа в P32 и обновите `ctxt->valid` соответствующим образом.

  </details>

  **Реализация C:** [valid.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3483)

  Источник: [valid.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3459) · [valid.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:113859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd8c1c7c57d3606e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L113740)

  Попробуйте проверить определение одного атрибута. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L113740):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeDecl(input_ctxt input_doc input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: Допустимый атрибут по умолчанию ]
  - [ VC: Перечисление ]
  - [ VC: ID Атрибут по умолчанию ]

  Уникальность ID/IDREF  и сопоставление выполняются отдельно.

  </details>

  **Реализация C:** [valid.c:3640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3640)

  Источник: [valid.c:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3620) · [valid.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:113728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ff46f37155dadb7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L114094)

  Убедитесь, что данное значение атрибута соответствует правильному производству.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L114094):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeValue(input_type input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [ VC: ID ]
  Значения type ID должны соответствовать производному имени....

  [ VC: IDREF ]
  Значения type IDREF должны соответствовать продукции Name, а значения type IDREFS должны соответствовать Names...

  [ VC: Имя сущности ] Значения type ENTITY должны соответствовать продукции Name, значения type ENTITIES должны соответствовать Именам...

  [ VC: Name Token ] Значения type NMTOKEN должны соответствовать производству Nmtoken; значения type NMTOKENS должны соответствовать Nmtokens.

  </details>

  **Реализация C:** [valid.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3334)

  Источник: [valid.c:3309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3309) · [valid.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:114085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114085)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_797deeff265b4d61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L113672)

  Попробуйте проверить instance документа.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L113672):**

  ```lm2
  document\xml\libxml2\xmlValidateDocument(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: эта function не может сообщать о malloc или других сбоях.
  Используйте #xmlCtxtValidateDocument.

  Выполняет все проверки, описанные в XML Rec, т. е. проверяет внутреннее и внешнее подмножество (если оно присутствует) и проверяет дерево документа.

  </details>

  **Реализация C:** [valid.c:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6361)

  Источник: [valid.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6346) · [valid.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:113663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d381f041796c030c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L113643)

  Выполняет последний этап проверки документа после завершения всех этапов дополнительной проверки.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L113643):**

  ```lm2
  document\xml\libxml2\xmlValidateDocumentFinal(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Выполняет следующие проверки, описанные в XML Rec:

  - Проверьте все определения IDREF/IDREFS attributes на достоверность.

  </details>

  **Реализация C:** [valid.c:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6004)

  Источник: [valid.c:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5988) · [valid.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:113634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113634)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288ec1be5dfaddb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L113756)

  Попробуйте проверить документ на instance DTD.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L113756):**

  ```lm2
  document\xml\libxml2\xmlValidateDtd(input_ctxt input_doc input_dtd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что внутреннее подмножество (если оно присутствует) отделено (т. е. не используется), что может вызвать проблемы, если присутствуют атрибуты ID или IDREF.

  </details>

  **Реализация C:** [valid.c:6061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6061)

  Источник: [valid.c:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6047) · [valid.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:113745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb5688a264e7da97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L113651)

  Выполняет заключительные этапы проверки содержимого DTD после анализа всех подмножеств.

  **Результат:** 1, если он действителен, или 0, если он недействителен, и -1, если он неправильно сформирован.

  **Форма вызова [`xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L113651):**

  ```lm2
  document\xml\libxml2\xmlValidateDtdFinal(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Выполняет следующие проверки, описанные в XML Rec:

  - проверьте, что атрибуты type ENTITY и ENTITIES по умолчанию или возможные значения соответствуют одному из определенных объектов.
  - проверьте, что атрибуты type NOTATION по умолчанию или возможные значения соответствуют одному из определенных обозначений.

  </details>

  **Реализация C:** [valid.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6223)

  Источник: [valid.c:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6204) · [valid.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:113634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113634)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f49028a4af8ad6f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L113805)

  Попробуйте проверить поддерево под элементом.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L113805):**

  ```lm2
  document\xml\libxml2\xmlValidateElement(input_ctxt input_doc input_elem)
  ```

  **Реализация C:** [valid.c:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5809)

  Источник: [valid.c:5799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5799) · [valid.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:113794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113794)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cc1ecf5eaa3aed25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L113773)

  Попробуйте проверить определение одного элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L113773):**

  ```lm2
  document\xml\libxml2\xmlValidateElementDecl(input_ctxt input_doc input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: один ID для каждого type элемента ]
  - [ VC: Нет повторяющихся type ]
  - [ VC: Объявление уникального type элемента ]

  </details>

  **Реализация C:** [valid.c:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3768)

  Источник: [valid.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3750) · [valid.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:113761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08a57dc09b51598d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L107503)

  Некоторые вспомогательные function

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L107503):**

  ```lm2
  document\xml\libxml2\xmlValidateNCName(input_value input_space)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Убедитесь, что значение соответствует лексическому пространству NCName.

  </details>

  **Реализация C:** [tree.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-355)

  Источник: [tree.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-346) · [tree.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:107494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6dff3e929aeedc61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L107511)

  Убедитесь, что значение соответствует лексическому пространству NMToken.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L107511):**

  ```lm2
  document\xml\libxml2\xmlValidateNMToken(input_value input_space)
  ```

  **Реализация C:** [tree.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-468)

  Источник: [tree.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-459) · [tree.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-953) · [Адаптер LMX: document.lm2:107494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_98484020db25d502).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L107519)

  Убедитесь, что значение соответствует лексическому пространству имени.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L107519):**

  ```lm2
  document\xml\libxml2\xmlValidateName(input_value input_space)
  ```

  **Реализация C:** [tree.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-433)

  Источник: [tree.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-424) · [tree.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-950) · [Адаптер LMX: document.lm2:107494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aefecff9b0ae97b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L115387)

  Убедитесь, что данное значение соответствует значению Name.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L115387):**

  ```lm2
  document\xml\libxml2\xmlValidateNameValue(input_value)
  ```

  <a id="worked-capi_03844ef054e50807"></a>
  **Пример на LMX · `xmlValidateNameValue`**

  Сверим ответ `xmlValidateNameValue` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlValidateNameValue(givenValue)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [valid.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3112)

  Источник: [valid.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3104) · [valid.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:115373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_03844ef054e50807).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L115394)

  Убедитесь, что данное значение соответствует продукции Names.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L115394):**

  ```lm2
  document\xml\libxml2\xmlValidateNamesValue(input_value)
  ```

  **Реализация C:** [valid.c:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3157)

  Источник: [valid.c:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3149) · [valid.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:115373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4343db7ce5d44817).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L115401)

  Убедитесь, что данное значение соответствует производству Nmtoken.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L115401):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokenValue(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [ VC: token имени ]

  </details>

  **Реализация C:** [valid.c:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3190)

  Источник: [valid.c:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3180) · [valid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:115373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fddbddf739579c24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L115408)

  Убедитесь, что данное значение соответствует производству Nmtokens.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L115408):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokensValue(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [ VC: token имени ]

  </details>

  **Реализация C:** [valid.c:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3246)

  Источник: [valid.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3236) · [valid.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:115373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6cf43b6327e21f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L113909)

  **Форма вызова [`xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L113909):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationDecl(input_ctxt input_doc input_nota)
  ```

  **Реализация C:** [valid.c:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3265)

  Источник: [valid.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:113900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5f670b24fae27ee9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L113688)

  Убедитесь, что данное имя соответствует объявлению нотации. [ VC: Обозначение объявлено ]

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L113688):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationUse(input_ctxt input_doc input_notationName)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2998)

  Источник: [valid.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2985) · [valid.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:113677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113677)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4efc2377ccfd03b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L113895)

  Попробуйте проверить один атрибут элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L113895):**

  ```lm2
  document\xml\libxml2\xmlValidateOneAttribute(input_ctxt input_doc input_elem input_attr input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: type значения атрибута ]
  - [ VC: фиксированный атрибут по умолчанию ]
  - [ VC: Имя сущности ]
  - [ VC: жетон имени ]
  - [ VC: ID ]
  - [ VC: IDREF ]
  - [ VC: Имя объекта ]
  - [ VC: Атрибуты обозначений ]

  ID/IDREF  Уникальность и соответствие обрабатываются отдельно.

  </details>

  **Реализация C:** [valid.c:3895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3895)

  Источник: [valid.c:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3868) · [valid.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:113879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113879)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_536ee64d58f86173).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L113790)

  Попробуйте проверить один элемент и его атрибуты. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L113790):**

  ```lm2
  document\xml\libxml2\xmlValidateOneElement(input_ctxt input_doc input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: Элемент действителен ]
  - [ VC: Обязательный атрибут ]

  Затем вызывает #xmlValidateOneAttribute для каждого присутствующего атрибута.

  Проверки ID/IDREF  обрабатываются отдельно.

  </details>

  **Реализация C:** [valid.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5457)

  Источник: [valid.c:5436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5436) · [valid.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-343) · [Адаптер LMX: document.lm2:113778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113778)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_611084e0ec20e5ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L113854)

  Попробуйте проверить одно объявление namespace для элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L113854):**

  ```lm2
  document\xml\libxml2\xmlValidateOneNamespace(input_ctxt input_doc input_elem input_prefix input_ns input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: type значения атрибута ]
  - [ VC: фиксированный атрибут по умолчанию ]
  - [ VC: Имя сущности ]
  - [ VC: жетон имени ]
  - [ VC: ID ]
  - [ VC: IDREF ]
  - [ VC: Имя объекта ]
  - [ VC: Атрибуты обозначений ]

  ID/IDREF  Уникальность и соответствие обрабатываются отдельно.

  </details>

  **Реализация C:** [valid.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-4066)

  Источник: [valid.c:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-4038) · [valid.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:113836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67f2dc13b0c54c47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L113821)

  **Форма вызова [`xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L113821):**

  ```lm2
  document\xml\libxml2\xmlValidatePopElement(input_ctxt input_doc input_elem input_qname)
  ```

  **Реализация C:** [valid.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5390)

  Источник: [valid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:113810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ef6d032787434a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L113629)

  Проверьте CData, проанализированную на предмет проверки, в текущем stack.

  **Результат:** 1, если проблем с проверкой не обнаружено, или 0 в противном случае.

  **Форма вызова [`xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L113629):**

  ```lm2
  document\xml\libxml2\xmlValidatePushCData(input_ctxt input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:5318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5318)

  Источник: [valid.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5307) · [valid.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:113618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_845b73372ab2b7ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L113831)

  Поместите начало нового элемента в stack проверки.

  **Результат:** 1, если проблем с проверкой не обнаружено, или 0 в противном случае.

  **Форма вызова [`xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L113831):**

  ```lm2
  document\xml\libxml2\xmlValidatePushElement(input_ctxt input_doc input_elem input_qname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5221)

  Источник: [valid.c:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5209) · [valid.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:113810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c6ebabe7da6e363).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L107527)

  Убедитесь, что значение соответствует лексическому пространству QName.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L107527):**

  ```lm2
  document\xml\libxml2\xmlValidateQName(input_value input_space)
  ```

  **Реализация C:** [tree.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-390)

  Источник: [tree.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-381) · [tree.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-947) · [Адаптер LMX: document.lm2:107494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e842b43d81287ebd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L113659)

  Попробуйте проверить корневой элемент. Выполняет следующую проверку, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова [`xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L113659):**

  ```lm2
  document\xml\libxml2\xmlValidateRoot(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  - [ VC: type корневого элемента ]

  Он не пытается выполнить рекурсию или применить к элементу другие проверки.

  </details>

  **Реализация C:** [valid.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5747)

  Источник: [valid.c:5730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-5730) · [valid.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:113634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113634)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1414c6919e479786).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Объявления, ID и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L113935)

  Атрибут

  **Результат:** атрибут decl или NULL в случае ошибки.

  **Форма вызова [`xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L113935):**

  ```lm2
  document\xml\libxml2\xmlAddAttributeDecl(input_ctxt input_dtd input_elem input_name input_ns input_type input_def input_defaultValue input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте новое объявление атрибута.

  </details>

  **Реализация C:** [valid.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1568)

  Источник: [valid.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1553) · [valid.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:113914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91fb2a9233db601a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L109271)

  Добавьте новую сущность во внешнее подмножество документа.

  **Результат:** pointer на сущность или NULL в случае ошибки

  **Форма вызова [`xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L109271):**

  ```lm2
  document\xml\libxml2\xmlAddDtdEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #xmlAddEntity обеспечивает лучшую обработку ошибок.

  </details>

  **Реализация C:** [entities.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-347)

  Источник: [entities.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-333) · [entities.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:109244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5d421e366c4a2670).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L113973)

  Элемент

  **Результат:** сущность или NULL в случае ошибки.

  **Форма вызова [`xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L113973):**

  ```lm2
  document\xml\libxml2\xmlAddElementDecl(input_ctxt input_dtd input_name input_type input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте новое объявление элемента.

  </details>

  **Реализация C:** [valid.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1103)

  Источник: [valid.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1092) · [valid.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:113958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1972206efd2a2ca0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L113723)

  Добавьте атрибут в таблицу ID документа.

  **Результат:** новый xmlID или NULL при ошибке.

  **Форма вызова [`xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L113723):**

  ```lm2
  document\xml\libxml2\xmlAddID(input_ctxt input_doc input_value input_attr)
  ```

  **Реализация C:** [valid.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2273)

  Источник: [valid.c:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2263) · [valid.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:113710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc6c5b4eab203ae8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L108090)

  IDs

  **Результат:** 1 в случае успеха, 0, если ID уже существует, -1, если memory allocation не удалось.

  **Форма вызова [`xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L108090):**

  ```lm2
  document\xml\libxml2\xmlAddIDSafe(input_attr input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте атрибут в таблицу ID документа.

  с: 2.13.0

  </details>

  **Реализация C:** [valid.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2259)

  Источник: [valid.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2248) · [valid.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:108081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ec29c264d270ac1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L113953)

  Обозначения

  **Результат:** обозначение или NULL в случае ошибки.

  **Форма вызова [`xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L113953):**

  ```lm2
  document\xml\libxml2\xmlAddNotationDecl(input_ctxt input_dtd input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте новое объявление нотации.

  </details>

  **Реализация C:** [valid.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1925)

  Источник: [valid.c:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1914) · [valid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:113940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113940)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8cb82640e93408a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L113706)

  IDREF-ы

  **Результат:** новая ошибка xmlRef или NULL.

  **Форма вызова [`xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L113706):**

  ```lm2
  document\xml\libxml2\xmlAddRef(input_ctxt input_doc input_value input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте новую декларацию ref.

  устарело: не использовать. Эта function будет удалена из публичного API.

  </details>

  **Реализация C:** [valid.c:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2544)

  Источник: [valid.c:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2531) · [valid.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:113693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113693)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_588c29c6d4013795).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L114080)

  Процедура проверки диапазона

  **Результат:** true, если символ действителен, в противном случае false

  **Форма вызова [`xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L114080):**

  ```lm2
  document\xml\libxml2\xmlCharInRange(input_val input_group)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет двоичный поиск таблицы диапазонов, чтобы определить, действителен ли char.

  </details>

  **Реализация C:** [chvalid.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-32)

  Источник: [chvalid.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=ru#line-23) · [chvalid.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:114071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_92b086f98320c12e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115612)

  Создайте копию таблицы атрибутов.

  **Результат:** новый xmlAttributeTable или NULL в случае ошибки.

  **Форма вызова [`xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115612):**

  ```lm2
  document\xml\libxml2\xmlCopyAttributeTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1826)

  Источник: [valid.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1817) · [valid.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:115605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115605)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c2a318ce38917ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109476)

  Создайте копию описания содержимого элемента.

  **Результат:** новый xmlElementContent или NULL в случае ошибки.

  **Форма вызова [`xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109476):**

  ```lm2
  document\xml\libxml2\xmlCopyDocElementContent(input_doc input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-778)

  Источник: [valid.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-768) · [valid.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:109467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109467)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9eba0a1fa54191ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L115911)

  Скопируйте DTD.

  **Результат:** скопированный DTD или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L115911):**

  ```lm2
  document\xml\libxml2\xmlCopyDtd(input_dtd)
  ```

  **Реализация C:** [tree.c:4211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4211)

  Источник: [tree.c:4204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-4204) · [tree.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1026) · [Адаптер LMX: document.lm2:115904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115904)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d068c026176ebce6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L115923)

  Создайте копию описания содержимого элемента. Устарело, вместо этого используйте #xmlCopyDocElementContent.

  **Результат:** новый xmlElementContent или NULL в случае ошибки.

  **Форма вызова [`xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L115923):**

  ```lm2
  document\xml\libxml2\xmlCopyElementContent(input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-872)

  Источник: [valid.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-862) · [valid.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:115916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115916)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cde7102bcda324f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L115956)

  Создайте копию таблицы элементов.

  **Результат:** новый xmlElementTable или NULL в случае ошибки.

  **Форма вызова [`xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L115956):**

  ```lm2
  document\xml\libxml2\xmlCopyElementTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1339)

  Источник: [valid.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1330) · [valid.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:115949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e240510e4390922).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L116000)

  Скопируйте узел атрибута перечисления (рекурсивно).

  **Результат:** только что созданный xmlEnumeration или NULL в случае ошибки.

  **Форма вызова [`xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L116000):**

  ```lm2
  document\xml\libxml2\xmlCopyEnumeration(input_cur)
  ```

  <a id="worked-capi_924af4708d558290"></a>
  **Пример на LMX · `xmlCopyEnumeration`**

  Сохраним адрес, возвращённый `xmlCopyEnumeration`, и проверим его перед обращением к данным.

  ```lm2
  address :@document\xml\libxml2\XML_DEPRECATED_xmlEnumeration document\xml\libxml2\xmlCopyEnumeration(cur)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1459)

  Источник: [valid.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1449) · [valid.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:115993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_924af4708d558290).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L116390)

  Создайте копию таблицы обозначений.

  **Результат:** новый xmlNotationTable или NULL в случае ошибки.

  **Форма вызова [`xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L116390):**

  ```lm2
  document\xml\libxml2\xmlCopyNotationTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2066)

  Источник: [valid.c:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2057) · [valid.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:116383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0887b42f4925913).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L115084)

  Перечисление

  **Результат:** только что созданный xmlEnumeration или NULL в случае ошибки.

  **Форма вызова [`xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L115084):**

  ```lm2
  document\xml\libxml2\xmlCreateEnumeration(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте и инициализируйте узел атрибута перечисления.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1413)

  Источник: [valid.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1403) · [valid.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:115077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d3008629552ed819).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L116855)

  **Результат:** кодировка из объявления кодировки. Это может отличаться от фактической кодировки.

  **Форма вызова [`xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L116855):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDeclaredEncoding(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1727)

  Источник: [parserInternals.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1719) · [parser.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1941) · [Адаптер LMX: document.lm2:116849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116849)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ff146de47d138eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L111778)

  Разберите DTD.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.
  `input` в любом случае будет освобожден function.

  **Форма вызова [`xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L111778):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDtd(input_ctxt input_input input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Опцию XML_PARSE_DTDLOAD следует включить в context синтаксического анализатора, чтобы внешние объекты работали.

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11512)

  Источник: [parser.c:11496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11496) · [parser.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1525) · [Адаптер LMX: document.lm2:111766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_acd8b5e33404b46e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L106800)

  Выводит отладочную информацию для DTD.

  **Форма вызова [`xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L106800):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDTD(input_output input_dtd)
  ```

  **Реализация C:** [debugXML.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1481)

  Источник: [debugXML.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1474) · [debugXML.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:106793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d1e63310542f0dc5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L108502)

  Это приведет к сбросу содержимого объявления атрибута как определения XML DTD .

  **Форма вызова [`xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L108502):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeDecl(input_buf input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlSaveTree.

  </details>

  **Реализация C:** [valid.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1842)

  Источник: [valid.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1832) · [valid.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:108494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_50d6a9ead9dc45bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L108515)

  При этом содержимое таблицы атрибутов будет выгружено как определение XML DTD .

  **Форма вызова [`xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L108515):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeTable(input_buf input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [valid.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1878)

  Источник: [valid.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1868) · [valid.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:108507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108507)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e45abf2558a1de0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L108576)

  Это приведет к сбросу содержимого объявления элемента как определения XML DTD .

  **Форма вызова [`xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L108576):**

  ```lm2
  document\xml\libxml2\xmlDumpElementDecl(input_buf input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlSaveTree.

  </details>

  **Реализация C:** [valid.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1354)

  Источник: [valid.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1344) · [valid.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:108568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108568)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_990b6527305c671c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L108589)

  При этом содержимое таблицы элементов будет выгружено как определение XML DTD .

  **Форма вызова [`xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L108589):**

  ```lm2
  document\xml\libxml2\xmlDumpElementTable(input_buf input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [valid.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1390)

  Источник: [valid.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1380) · [valid.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:108581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108581)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ebd4de52e8170e32).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L108628)

  Это приведет к сбросу содержимого объявления нотации как определения XML DTD .

  **Форма вызова [`xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L108628):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationDecl(input_buf input_nota)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [valid.c:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2081)

  Источник: [valid.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2071) · [valid.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:108620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ebfddefe57af592).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L108640)

  XML_DEPRECATED, все еще используется в lxml.

  **Форма вызова [`xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L108640):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationTable(input_buf input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом содержимое таблицы обозначений будет выгружено как определение XML
  DTD .

  устарело: не использовать.

  </details>

  **Реализация C:** [valid.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2103)

  Источник: [valid.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2093) · [valid.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:108633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108633)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5e78000ce0eeafc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115601)

  Освободите memory, используемую hash table объектов.

  **Форма вызова [`xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115601):**

  ```lm2
  document\xml\libxml2\xmlFreeAttributeTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1762)

  Источник: [valid.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1754) · [valid.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:115595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1a5c77d1a71e6e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109488)

  Освободите structure содержимого элемента. Все поддерево удаляется.

  **Форма вызова [`xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109488):**

  ```lm2
  document\xml\libxml2\xmlFreeDocElementContent(input_doc input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-885)

  Источник: [valid.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-876) · [valid.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:109480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac9c33ea162244f0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L115900)

  Освободите structure DTD.

  **Форма вызова [`xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L115900):**

  ```lm2
  document\xml\libxml2\xmlFreeDtd(input_cur)
  ```

  **Реализация C:** [tree.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-820)

  Источник: [tree.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-814) · [tree.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-984) · [Адаптер LMX: document.lm2:115895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_96ce7b7d99cc694e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L115934)

  Освободите structure содержимого элемента. Все поддерево удаляется. Устарело, вместо этого используйте #xmlFreeDocElementContent.

  **Форма вызова [`xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L115934):**

  ```lm2
  document\xml\libxml2\xmlFreeElementContent(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-940)

  Источник: [valid.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-931) · [valid.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:115927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e2bacfb694b6a90).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L115945)

  Освободите memory, используемую hash table элементов.

  **Форма вызова [`xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L115945):**

  ```lm2
  document\xml\libxml2\xmlFreeElementTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1284)

  Источник: [valid.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1276) · [valid.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:115939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_97c72168d0a38b28).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L116009)

  XML_DEPRECATED, необходим для кастомного attributeDecl SAX handler

  **Форма вызова [`xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L116009):**

  ```lm2
  document\xml\libxml2\xmlFreeEnumeration(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите узел атрибута перечисления (рекурсивно).

  </details>

  **Реализация C:** [valid.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1438)

  Источник: [valid.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-1432) · [valid.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:116004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5eb0309bddfafa22).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L116041)

  Освободите memory, используемую hash table ID.

  **Форма вызова [`xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L116041):**

  ```lm2
  document\xml\libxml2\xmlFreeIDTable(input_table)
  ```

  **Реализация C:** [valid.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2309)

  Источник: [valid.c:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2303) · [valid.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:116036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116036)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_56ee4800bb3558f2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L116379)

  Освободите memory, используемую hash table объектов.

  **Форма вызова [`xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L116379):**

  ```lm2
  document\xml\libxml2\xmlFreeNotationTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2015)

  Источник: [valid.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2007) · [valid.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:116373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddf47dfb471428ac).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L117115)

  Освободите memory, используемую hash table Ref.

  **Форма вызова [`xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L117115):**

  ```lm2
  document\xml\libxml2\xmlFreeRefTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать. Эта function будет удалена из публичного API.

  </details>

  **Реализация C:** [valid.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2640)

  Источник: [valid.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2631) · [valid.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:117109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117109)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d4927e91f671660).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L109917)

  Найдите DTD для описания этого атрибута этого элемента.

  **Результат:** xmlAttribute или NULL, если не найден.

  **Форма вызова [`xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L109917):**

  ```lm2
  document\xml\libxml2\xmlGetDtdAttrDesc(input_dtd input_elem input_name)
  ```

  **Реализация C:** [valid.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2919)

  Источник: [valid.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2908) · [valid.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:109907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f2d32d81c1de8016).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L109889)

  Найдите описание этого элемента по DTD.

  **Результат:** xmlElement или NULL, если не найден.

  **Форма вызова [`xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L109889):**

  ```lm2
  document\xml\libxml2\xmlGetDtdElementDesc(input_dtd input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. return value NULL также может означать, что memory allocation не удалось.

  </details>

  **Реализация C:** [valid.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2794)

  Источник: [valid.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2783) · [valid.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:109880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_80d20bda7190e2e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L109193)

  Найдите общую сущность во внешнем подмножестве `doc`.

  **Результат:** pointer на сущность или NULL, если не найден.

  **Форма вызова [`xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L109193):**

  ```lm2
  document\xml\libxml2\xmlGetDtdEntity(input_doc input_name)
  ```

  **Реализация C:** [entities.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-455)

  Источник: [entities.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-447) · [entities.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:109184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59b7335254944443).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L109902)

  Найдите DTD для описания этого обозначения.

  **Результат:** xmlNotation или NULL, если не найден.

  **Форма вызова [`xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L109902):**

  ```lm2
  document\xml\libxml2\xmlGetDtdNotationDesc(input_dtd input_name)
  ```

  **Реализация C:** [valid.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2974)

  Источник: [valid.c:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2965) · [valid.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:109893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_40aabe17a237c206).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L109947)

  Найдите в DTD описание квалифицированного атрибута этого элемента.

  **Результат:** xmlAttribute или NULL, если не найден.

  **Форма вызова [`xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L109947):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQAttrDesc(input_dtd input_elem input_name input_prefix)
  ```

  **Реализация C:** [valid.c:2954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2954)

  Источник: [valid.c:2942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2942) · [valid.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:109936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b7bdb58f951474c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L109931)

  Найдите описание этого элемента по DTD.

  **Результат:** xmlElement или NULL, если не найден.

  **Форма вызова [`xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L109931):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQElementDesc(input_dtd input_name input_prefix)
  ```

  **Реализация C:** [valid.c:2897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2897)

  Источник: [valid.c:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2887) · [valid.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:109921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e198299448f99fc8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L109140)

  Найдите в таблице ID документа атрибут с заданным ID.

  **Результат:** атрибут или NULL, если не найден.

  **Форма вызова [`xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L109140):**

  ```lm2
  document\xml\libxml2\xmlGetID(input_doc input_ID)
  ```

  **Реализация C:** [valid.c:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2419)

  Источник: [valid.c:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2410) · [valid.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:109131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d77fc92b47fa72d3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L109127)

  Найдите набор каталожных номеров для прилагаемого ID.

  **Результат:** список узлов, соответствующих ID или NULL в случае ошибки.

  **Форма вызова [`xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L109127):**

  ```lm2
  document\xml\libxml2\xmlGetRefs(input_doc input_ID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать. Эта function будет удалена из публичного API.

  </details>

  **Реализация C:** [valid.c:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2759)

  Источник: [valid.c:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2748) · [valid.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:109118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d24ae257883b0736).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L112422)

  Загрузите и проанализируйте DTD.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.
  `input` в любом случае будет освобожден function.

  **Форма вызова [`xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L112422):**

  ```lm2
  document\xml\libxml2\xmlIOParseDTD(input_sax input_input input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlCtxtParseDtd.

  </details>

  **Реализация C:** [parser.c:11586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11586)

  Источник: [parser.c:11573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11573) · [parser.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1545) · [Адаптер LMX: document.lm2:112411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a9fa810b59d59e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109355)

  Выделите structure содержимого элемента для документа.

  **Результат:** новая structure содержимого элемента или NULL в случае ошибки.

  **Форма вызова [`xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109355):**

  ```lm2
  document\xml\libxml2\xmlNewDocElementContent(input_doc input_name input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-707)

  Источник: [valid.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-695) · [valid.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:109344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_17455cf6f6336e6c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L109339)

  Создайте узел DTD.

  **Результат:** pointer на новый object DTD или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L109339):**

  ```lm2
  document\xml\libxml2\xmlNewDtd(input_doc input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если документ предоставлен, это ошибка, если у него уже есть внешнее подмножество. Если документ не имеет внешнего подмножества, ему будет присвоен созданный DTD.

  Чтобы создать внутреннее подмножество, используйте #xmlCreateIntSubset.

  </details>

  **Реализация C:** [tree.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-639)

  Источник: [tree.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-622) · [tree.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:109317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e8feff7aff7bcd4a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L107749)

  Содержимое элемента

  **Результат:** новая structure содержимого элемента или NULL в случае ошибки.

  **Форма вызова [`xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L107749):**

  ```lm2
  document\xml\libxml2\xmlNewElementContent(input_name input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделите structure содержимого элемента.
  Устарело в пользу #xmlNewDocElementContent.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-764)

  Источник: [valid.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-752) · [valid.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:107740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107740)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62b8cf8f1d21a52c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L115184)

  Загрузите и проанализируйте внешнее подмножество.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.

  **Форма вызова [`xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L115184):**

  ```lm2
  document\xml\libxml2\xmlParseDTD(input_publicId input_systemId)
  ```

  **Реализация C:** [parser.c:11693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11693)

  Источник: [parser.c:11684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11684) · [parser.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1542) · [Адаптер LMX: document.lm2:115176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05b0ba6d58181955).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116609)

  Разберите объявление нотации. Всегда потребляет '<!'.

  **Форма вызова [`xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116609):**

  ```lm2
  document\xml\libxml2\xmlParseNotationDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [82] NotationDecl ::= '<!NOTATION' S Имя S (ExternalID | PublicID) S? '>'

  Следовательно, на самом деле есть варианты 3:

  'PUBLIC' S PubidLiteral 'PUBLIC' S PubidLiteral S SystemLiteral 'SYSTEM' S SystemLiteral

  См. примечание к #xmlParseExternalID.

  </details>

  **Реализация C:** [parser.c:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5359)

  Источник: [parser.c:5339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5339) · [parserInternals.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:116537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52088940d4b447db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L116845)

  Анализ type атрибута Notation.

  **Результат:** дерево атрибутов нотации, построенное при анализе

  **Форма вызова [`xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L116845):**

  ```lm2
  document\xml\libxml2\xmlParseNotationType(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Примечание: ведущая часть 'NOTATION' S уже разобрана...

  [58] NotationType ::= 'NOTATION' S '(' S? Name (S? '|' S? Name)* S? ')'

  [ VC: Notation Attributes ] Значения этого type должны соответствовать одному из имен нотации, включенных в объявление; все имена нотаций в объявлении должны быть объявлены.

  </details>

  **Реализация C:** [parser.c:5748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5748)

  Источник: [parser.c:5730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5730) · [parserInternals.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:116831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116831)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8a800dfb6dc40326).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a)

  **Форма вызова `xmlParserValidityError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-889)

  Источник: [xmlerror.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1028) · [Описание LMX: scientific_formats_libxml2.lmx:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1000)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2b0c2f4267011b5a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb)

  **Форма вызова `xmlParserValidityWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-913)

  Источник: [xmlerror.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1032) · [Описание LMX: scientific_formats_libxml2.lmx:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44bfd6f6e786babb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L109462)

  Удалите данный атрибут из таблицы ID документа.

  **Результат:** -1, если поиск не удался, и 0 в противном случае.

  **Форма вызова [`xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L109462):**

  ```lm2
  document\xml\libxml2\xmlRemoveID(input_doc input_attr)
  ```

  **Реализация C:** [valid.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2394)

  Источник: [valid.c:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2386) · [valid.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:109453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a222dd0bc0519ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L109449)

  Удалите данный атрибут из таблицы Ref, поддерживаемой внутри.

  **Результат:** -1, если поиск не удался, и 0 в противном случае.

  **Форма вызова [`xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L109449):**

  ```lm2
  document\xml\libxml2\xmlRemoveRef(input_doc input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать. Эта function будет удалена из публичного API.

  </details>

  **Реализация C:** [valid.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2702)

  Источник: [valid.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-2691) · [valid.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:109440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109440)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef22999403e11e0b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L107186)

  Что делать, если объявление нотации было проанализировано.

  **Форма вызова [`xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L107186):**

  ```lm2
  document\xml\libxml2\xmlSAX2NotationDecl(input_ctx input_name input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-718)

  Источник: [SAX2.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-709) · [SAX2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:107159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_69c77bfd4146912b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L112406)

  Загрузите и проанализируйте внешнее подмножество.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.

  **Форма вызова [`xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L112406):**

  ```lm2
  document\xml\libxml2\xmlSAXParseDTD(input_sax input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlCtxtParseDtd.

  </details>

  **Реализация C:** [parser.c:11634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11634)

  Источник: [parser.c:11622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11622) · [parser.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1538) · [Адаптер LMX: document.lm2:112396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112396)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91fce35a17373938).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L107373)

  Это приведет к сбросу содержимого определения содержимого элемента. Предназначено только для процедуры отладки.

  **Форма вызова [`xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L107373):**

  ```lm2
  document\xml\libxml2\xmlSnprintfElementContent(input_buf input_size input_content input_englob)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-973)

  Источник: [valid.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-961) · [valid.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:107361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ea2527d2141e380).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L107390)

  **Форма вызова [`xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L107390):**

  ```lm2
  document\xml\libxml2\xmlSprintfElementContent(input_buf input_content input_englob)
  ```

  **Реализация C:** [valid.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-955)

  Источник: [valid.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:107378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107378) · [valid.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9a58efbd621692e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L117301)

  Получить статус достоверности из context parser

  **Результат:** значение flag 1, если оно действительно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L117301):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsValid(input_reader)
  ```

  **Реализация C:** [xmlreader.c:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4679)

  Источник: [xmlreader.c:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4672) · [xmlreader.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:117223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d8f7bfd51e23ef8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105725)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105725):**

  ```lm2
  document\xml\libxml2\xmlThrDefDoValidityCheckingDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_DTDVALID.

  </details>

  **Реализация C:** [globals.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-900)

  Источник: [globals.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-892) · [parser.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1441) · [Адаптер LMX: document.lm2:105718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_962e810c6d3a30d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105758)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105758):**

  ```lm2
  document\xml\libxml2\xmlThrDefLoadExtDtdDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_DTDLOAD.

  </details>

  **Реализация C:** [globals.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1018)

  Источник: [globals.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1010) · [parser.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1447) · [Адаптер LMX: document.lm2:105718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e28977792512ab6d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L113987)

  Проверка на основе поддержки регулярных выражений

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова [`xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L113987):**

  ```lm2
  document\xml\libxml2\xmlValidBuildContentModel(input_ctxt input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  (Повторно) Постройте автоматы, связанные с моделью контента этого элемента.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [valid.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-597)

  Источник: [valid.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-586) · [valid.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:113978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea5ae671f30e91b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L109965)

  Создайте/расширьте список потенциальных дочерних элементов, разрешенных деревом контента.

  **Результат:** номер элемента в списке или -1 в случае ошибки.

  **Форма вызова [`xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L109965):**

  ```lm2
  document\xml\libxml2\xmlValidGetPotentialChildren(input_ctree input_names input_len input_max)
  ```

  **Реализация C:** [valid.c:6406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6406)

  Источник: [valid.c:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6395) · [valid.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:109952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1d19851a0f102a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L110835)

  нужен только для `xmllint --insert`

  **Результат:** номер элемента в списке или -1 в случае ошибки. Если function возвращает значение `max`, вызывающей стороне предлагается увеличить принимающий array и повторить попытку.

  **Форма вызова [`xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L110835):**

  ```lm2
  document\xml\libxml2\xmlValidGetValidElements(input_prev input_next input_names input_max)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает список разрешенных дочерних элементов для вставки в существующее дерево, соблюдая при этом ограничения достоверности, налагаемые Dtd. Точка вставки определяется с помощью `prev` и `next` следующими способами:
  вставить перед 'node': xmlValidGetValidElements(node->prev, node, ...
  чтобы вставить следующий узел 'node': xmlValidGetValidElements(, узел->следующий, ...
  заменить 'node': xmlValidGetValidElements(node->предыдущий, узел->следующий, ...
  добавить дочерний элемент к 'node': xmlValidGetValidElements(NULL, node->childs, добавить дочерний элемент к 'node': xmlValidGetValidElements(node->last, NULL, ...

  pointer на имена элементов вставляются в начало array и их не нужно освобождать.

  устарела: эта функция будет удалена.

  </details>

  **Реализация C:** [valid.c:6472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6472)

  Источник: [valid.c:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-6446) · [valid.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:110822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_96b95b90fd4e63b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L109684)

  Выполняет связанный с проверкой дополнительный шаг нормализации значений атрибутов:

  **Результат:** новая нормализованная string, если нормализация необходима, в противном случае NULL. Вызывающий должен освободить возвращаемое значение.

  **Форма вызова [`xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L109684):**

  ```lm2
  document\xml\libxml2\xmlValidNormalizeAttributeValue(input_doc input_elem input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Если объявленное значение не CDATA, то процессор XML должен дополнительно обработать нормализованное значение атрибута, отбрасывая все начальные и конечные символы пробела (\#x20) и заменяя последовательности символов пробела (\#x20) одним символом пробела (\#x20).

  </details>

  **Реализация C:** [valid.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3576)

  Источник: [valid.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=ru#line-3556) · [valid.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=ru#line-301) · [Адаптер LMX: document.lm2:109671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109671)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a081a2d4e63784d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
