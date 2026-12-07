# DTD и проверка документа

DTD и проверка документа — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-validation"></a>
## DTD и проверка документа

DTD задаёт объявления элементов, атрибутов и сущностей. Проверка сопоставляет документ с этими объявлениями; функции writer для DTD формируют текст объявления, а не проверяют документ.

### Запись объявлений DTD

| Аргументы | Назначение и использование |
| --- | --- |
| `writer` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `pubid`, `sysid`, `content` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer и формат объявления; pe выбирает parameter entity, ndataid задаёт notation внешней неразобранной сущности, subset — текст DTD. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L108951)

  Завершите XML-файл DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTD(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2848) · [xmlwriter.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6bfb57516dce31b2).

- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L108958)

  Завершите список атрибутов xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDAttlist(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3337) · [xmlwriter.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a61c66b5c43f7542).

- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L108965)

  Завершите элемент xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDElement(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3110) · [xmlwriter.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_026b7e57b1db7507).

- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L108972)

  Завершите объект xml DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDEntity(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3578) · [xmlwriter.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5df57ce24fac0a23).

- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L105099)

  DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTD(writer := input_writer; name := input_name; pubid := input_pubid; sysid := input_sysid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2710) · [xmlwriter.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c8bd681fe778d17).

- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L105547)

  Определение списка атрибутов DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDAttlist(writer := input_writer; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3251) · [xmlwriter.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_158b5d4c447ff4a3).

- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L105555)

  Определение элемента DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDElement(writer := input_writer; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3024) · [xmlwriter.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d9cd1b14cc5b1c4).

- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L105633)

  Определение сущности DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDEntity(writer := input_writer; pe := input_pe; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3478) · [xmlwriter.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_da31f2a133cb9acf).

- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L105173)

  Напишите DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTD(writer := input_writer; name := input_name; pubid := input_pubid; sysid := input_sysid; subset := input_subset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2986) · [xmlwriter.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_718acdb1b7d1f13c).

- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L105228)

  Напишите DTD ATTLIST.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDAttlist(writer := input_writer; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3441) · [xmlwriter.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fe6d907f2dcf766).

- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L105237)

  Напишите элемент DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDElement(writer := input_writer; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3214) · [xmlwriter.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a048fa0eb5007e1).

- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L105657)

  Напишите сущность DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDEntity(writer := input_writer; pe := input_pe; name := input_name; pubid := input_pubid; sysid := input_sysid; ndataid := input_ndataid; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3694) · [xmlwriter.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df084bc4133e66ff).

- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L105717)

  Напишите внешнюю сущность DTD. Объект должен быть запущен с #xmlTextWriterStartDTDEntity.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntity(writer := input_writer; pe := input_pe; name := input_name; pubid := input_pubid; sysid := input_sysid; ndataid := input_ndataid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3768) · [xmlwriter.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f3a93dcb4c4b2463).

- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L105153)

  Запишите содержимое внешнего объекта DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntityContents(writer := input_writer; pubid := input_pubid; sysid := input_sysid; ndataid := input_ndataid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3816) · [xmlwriter.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16b402ee722004bc).

- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L105675)

  Напишите внутреннюю сущность DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDInternalEntity(writer := input_writer; pe := input_pe; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3728) · [xmlwriter.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b80508aa1d4120a).

- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L105109)

  Определение обозначения DTD

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDNotation(writer := input_writer; name := input_name; pubid := input_pubid; sysid := input_sysid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3946) · [xmlwriter.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5ed4629630027322).

- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f)

  DTD удобные function

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L310) · [xmlwriter.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1a55fb169581992f).

- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac)

  DTD Удобные function определения списка атрибутов

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L378) · [xmlwriter.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_003209f3e09701ac).

- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e)

  DTD Удобные function определения элемента

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L348) · [xmlwriter.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_995ce271d0a52e1e).

- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777)

  DTD Удобные function определения объекта

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L408) · [xmlwriter.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd4c6b18ab159777).

- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L105342)

  Напишите DTD с форматированной частью объявлений разметки.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTD(writer := input_writer; name := input_name; pubid := input_pubid; sysid := input_sysid; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2952) · [xmlwriter.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dcc8d03ee95773e1).

- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L105433)

  Напишите отформатированный DTD ATTLIST..

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDAttlist(writer := input_writer; name := input_name; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3411) · [xmlwriter.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4fe618a16f0a6b0).

- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L105443)

  Напишите отформатированный элемент DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDElement(writer := input_writer; name := input_name; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3184) · [xmlwriter.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c92e99246467268a).

- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L105695)

  Запишите отформатированный внутренний объект DTD.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDInternalEntity(writer := input_writer; pe := input_pe; name := input_name; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:3661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3661) · [xmlwriter.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06b48d75e9902be9).

### Проверка документа и значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | Проверяемый документ, узел или текстовое значение с длиной, а также DTD/Relax NG/XSD-модель. QName/namespace задают имя проверяемого элемента. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L108234)

  **Результат:** context проверки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetValidCtxt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3288) · [parser.h:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ec2ebaa42c89d1e).

- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L103710)

  Подтвердить документ.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDocument(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6365) · [parser.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b217c1560f490885).

- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L103726)

  Проверьте документ на соответствие DTD.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDtd(ctxt := input_ctxt; doc := input_doc; dtd := input_dtd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6105) · [parser.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9504dafc05a868de).

- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L109061)

  Освободите structure context проверки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeValidCtxt(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L677) · [valid.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9663ba690f3ce2e9).

- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L109127)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsBaseChar(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L80) · [chvalid.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a660bfa071fdc92).

- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L109133)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsBlank(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L92) · [chvalid.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_66ca1f3c23b7103c).

- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L109139)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsChar(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L104) · [chvalid.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_546903b7b98feb45).

- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L109145)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsCombining(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L116) · [chvalid.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b78bfcc1fa497252).

- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L109151)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsDigit(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L128) · [chvalid.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf9aa9c3346a9041).

- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L109157)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsExtender(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L140) · [chvalid.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae6146a8c138b3f8).

- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L101701)

  Определите, имеет ли атрибут type ID. Если у нас есть DTD(s), то это делается, если была запрошена загрузка DTD. В случае документов HTML, анализируемых с помощью анализатора HTML, обнаружение ID выполняется систематически.

  **Результат:** 0 или 1 в зависимости от результата поиска или -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsID(doc := input_doc; elem := input_elem; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2313) · [valid.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_63fafcd16ed9c0b8).

- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L109163)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsIdeographic(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L152) · [chvalid.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_644171fc08bb8b74).

- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L101113)

  Найдите в DTD, принимает ли элемент смешанный контент или ANY (в основном, если он должен принимать дочерние элементы текста).

  **Результат:** 0, если нет, 1, если да, и -1, если описание элемента недоступно.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsMixedElement(doc := input_doc; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3018) · [valid.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d52c3619d8d23a13).

- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L109169)

  **Результат:** true, если argument действителен, в противном случае — false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsPubidChar(ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L164) · [chvalid.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_977e5959e439679b).

- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L101685)

  Определите, имеет ли атрибут type Ref. В случае, если у нас есть DTD(s), тогда это просто, в противном случае мы используем эвристику: имя Ref (прописные или строчные буквы).

  **Результат:** 0 или 1 в зависимости от результата поиска.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsRef(doc := input_doc; elem := input_elem; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2644) · [valid.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a4c3d2b329b3b8d).

- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L106571)

  Выделить/освободить context проверки

  **Результат:** новый context проверки или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewValidCtxt()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [valid.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L658) · [valid.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74805546136987d9).

- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L104702)

  Используйте схему RelaxNG для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `rng` — NULL, то проверка схемы RelaxNG деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidate(reader := input_reader; rng := input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlreader.c:4353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4353) · [xmlreader.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a8b8c49d21d9449f).

- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L105022)

  Используйте context схемы RelaxNG для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `ctxt` — NULL, то проверка схемы RelaxNG деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidateCtxt(reader := input_reader; ctxt := input_ctxt; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlreader.c:4334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4334) · [xmlreader.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_297e212b4f9b914c).

- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L104716)

  Используйте W3C XSD schema для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `xsd` — NULL, то проверка схемы XML деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidate(reader := input_reader; xsd := input_xsd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlreader.c:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4316) · [xmlreader.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c1147984bfecf67c).

- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L105055)

  Используйте context W3C XSD schema для проверки документа во время его обработки. Активация возможна только до первого Read(). Если `ctxt` — NULL, то проверка схемы XML деактивируется.

  **Результат:** 0 в случае, если проверка схем может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidateCtxt(reader := input_reader; ctxt := input_ctxt; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlreader.c:4297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4297) · [xmlreader.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddbfcca0964dfb19).

- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L105944)

  Выполняет связанный с проверкой дополнительный шаг нормализации значений атрибутов:

  **Результат:** новая нормализованная string, если нормализация необходима, в противном случае NULL. Вызывающий должен освободить возвращаемое значение.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidCtxtNormalizeAttributeValue(ctxt := input_ctxt; doc := input_doc; elem := input_elem; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3459) · [valid.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd8c1c7c57d3606e).

- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L105858)

  Попробуйте проверить определение одного атрибута. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeDecl(ctxt := input_ctxt; doc := input_doc; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3620) · [valid.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ff46f37155dadb7).

- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L99009)

  Убедитесь, что данное значение атрибута соответствует правильному производству.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeValue(type := input_type; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3309) · [valid.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_797deeff265b4d61).

- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L105790)

  Попробуйте проверить instance документа.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateDocument(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6346) · [valid.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d381f041796c030c).

- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L105761)

  Выполняет последний этап проверки документа после завершения всех этапов дополнительной проверки.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateDocumentFinal(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5988) · [valid.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288ec1be5dfaddb6).

- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L105874)

  Попробуйте проверить документ на instance DTD.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateDtd(ctxt := input_ctxt; doc := input_doc; dtd := input_dtd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6047) · [valid.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb5688a264e7da97).

- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L105769)

  Выполняет заключительные этапы проверки содержимого DTD после анализа всех подмножеств.

  **Результат:** 1, если он действителен, или 0, если он недействителен, и -1, если он неправильно сформирован.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateDtdFinal(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6204) · [valid.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f49028a4af8ad6f9).

- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L105923)

  Попробуйте проверить поддерево под элементом.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5799) · [valid.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cc1ecf5eaa3aed25).

- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L105891)

  Попробуйте проверить определение одного элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateElementDecl(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3750) · [valid.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08a57dc09b51598d).

- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L98543)

  Некоторые вспомогательные function

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNCName(value := input_value; space := input_space)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L346) · [tree.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6dff3e929aeedc61).

- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L98551)

  Убедитесь, что значение соответствует лексическому пространству NMToken.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNMToken(value := input_value; space := input_space)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L459) · [tree.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L953)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_98484020db25d502).

- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L98559)

  Убедитесь, что значение соответствует лексическому пространству имени.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateName(value := input_value; space := input_space)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L424) · [tree.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aefecff9b0ae97b6).

- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L97092)

  Убедитесь, что данное значение соответствует значению Name.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNameValue(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3104) · [valid.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_03844ef054e50807).

- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L97099)

  Убедитесь, что данное значение соответствует продукции Names.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNamesValue(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3149) · [valid.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4343db7ce5d44817).

- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L97106)

  Убедитесь, что данное значение соответствует производству Nmtoken.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokenValue(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3180) · [valid.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fddbddf739579c24).

- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L97113)

  Убедитесь, что данное значение соответствует производству Nmtokens.

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokensValue(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3236) · [valid.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6cf43b6327e21f2).

- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L106028)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNotationDecl(ctxt := input_ctxt; doc := input_doc; nota := input_nota)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5f670b24fae27ee9).

- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L105841)

  Убедитесь, что данное имя соответствует объявлению нотации. [ VC: Обозначение объявлено ]

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateNotationUse(ctxt := input_ctxt; doc := input_doc; notationName := input_notationName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2985) · [valid.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4efc2377ccfd03b9).

- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L106014)

  Попробуйте проверить один атрибут элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateOneAttribute(ctxt := input_ctxt; doc := input_doc; elem := input_elem; attr := input_attr; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3868) · [valid.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_536ee64d58f86173).

- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L105908)

  Попробуйте проверить один элемент и его атрибуты. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateOneElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5436) · [valid.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_611084e0ec20e5ff).

- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L105967)

  Попробуйте проверить одно объявление namespace для элемента. Выполняет следующие проверки, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateOneNamespace(ctxt := input_ctxt; doc := input_doc; elem := input_elem; prefix := input_prefix; ns := input_ns; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:4038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L4038) · [valid.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67f2dc13b0c54c47).

- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L105983)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidatePopElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem; qname := input_qname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ef6d032787434a5).

- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L105747)

  Проверьте CData, проанализированную на предмет проверки, в текущем stack.

  **Результат:** 1, если проблем с проверкой не обнаружено, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidatePushCData(ctxt := input_ctxt; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5307) · [valid.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_845b73372ab2b7ad).

- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L105993)

  Поместите начало нового элемента в stack проверки.

  **Результат:** 1, если проблем с проверкой не обнаружено, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidatePushElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem; qname := input_qname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5209) · [valid.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9c6ebabe7da6e363).

- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L98567)

  Убедитесь, что значение соответствует лексическому пространству QName.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateQName(value := input_value; space := input_space)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L381) · [tree.h:947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L947)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e842b43d81287ebd).

- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L105777)

  Попробуйте проверить корневой элемент. Выполняет следующую проверку, как описано в рекомендации XML-1.0 :

  **Результат:** 1, если он действителен, или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidateRoot(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5730) · [valid.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1414c6919e479786).

### Объявления, ID и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L106056)

  Атрибут

  **Результат:** атрибут decl или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddAttributeDecl(ctxt := input_ctxt; dtd := input_dtd; elem := input_elem; name := input_name; ns := input_ns; type := input_type; def := input_def; defaultValue := input_defaultValue; tree := input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1553) · [valid.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91fb2a9233db601a).

- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L101206)

  Добавьте новую сущность во внешнее подмножество документа.

  **Результат:** pointer на сущность или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddDtdEntity(doc := input_doc; name := input_name; type := input_type; publicId := input_publicId; systemId := input_systemId; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [entities.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L333) · [entities.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5d421e366c4a2670).

- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L106096)

  Элемент

  **Результат:** сущность или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddElementDecl(ctxt := input_ctxt; dtd := input_dtd; name := input_name; type := input_type; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1092) · [valid.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1972206efd2a2ca0).

- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L105825)

  Добавьте атрибут в таблицу ID документа.

  **Результат:** новый xmlID или NULL при ошибке.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddID(ctxt := input_ctxt; doc := input_doc; value := input_value; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2263) · [valid.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bc6c5b4eab203ae8).

- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L100085)

  IDs

  **Результат:** 1 в случае успеха, 0, если ID уже существует, -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddIDSafe(attr := input_attr; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2248) · [valid.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ec29c264d270ac1).

- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L106076)

  Обозначения

  **Результат:** обозначение или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddNotationDecl(ctxt := input_ctxt; dtd := input_dtd; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1914) · [valid.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8cb82640e93408a).

- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L105808)

  IDREF-ы

  **Результат:** новая ошибка xmlRef или NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddRef(ctxt := input_ctxt; doc := input_doc; value := input_value; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2531) · [valid.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_588c29c6d4013795).

- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L106248)

  Процедура проверки диапазона

  **Результат:** true, если символ действителен, в противном случае false

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharInRange(val := input_val; group := input_group)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chvalid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L23) · [chvalid.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_92b086f98320c12e).

- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L106897)

  Создайте копию таблицы атрибутов.

  **Результат:** новый xmlAttributeTable или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyAttributeTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1817) · [valid.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c2a318ce38917ca).

- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L101459)

  Создайте копию описания содержимого элемента.

  **Результат:** новый xmlElementContent или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyDocElementContent(doc := input_doc; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L768) · [valid.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9eba0a1fa54191ed).

- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L107196)

  Скопируйте DTD.

  **Результат:** скопированный DTD или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyDtd(dtd := input_dtd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:4204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4204) · [tree.h:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1026)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d068c026176ebce6).

- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L107208)

  Создайте копию описания содержимого элемента. Устарело, вместо этого используйте #xmlCopyDocElementContent.

  **Результат:** новый xmlElementContent или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyElementContent(content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L862) · [valid.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cde7102bcda324f6).

- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L107241)

  Создайте копию таблицы элементов.

  **Результат:** новый xmlElementTable или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyElementTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1330) · [valid.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e240510e4390922).

- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L107285)

  Скопируйте узел атрибута перечисления (рекурсивно).

  **Результат:** только что созданный xmlEnumeration или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyEnumeration(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1449) · [valid.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_924af4708d558290).

- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L107681)

  Создайте копию таблицы обозначений.

  **Результат:** новый xmlNotationTable или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyNotationTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2057) · [valid.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0887b42f4925913).

- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L96777)

  Перечисление

  **Результат:** только что созданный xmlEnumeration или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateEnumeration(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1403) · [valid.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d3008629552ed819).

- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L108072)

  **Результат:** кодировка из объявления кодировки. Это может отличаться от фактической кодировки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDeclaredEncoding(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1719) · [parser.h:1941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ff146de47d138eb).

- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L103839)

  Разберите DTD.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.
  `input` в любом случае будет освобожден function.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDtd(ctxt := input_ctxt; input := input_input; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11496) · [parser.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_acd8b5e33404b46e).

- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L100017)

  Выводит отладочную информацию для DTD.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDTD(output := input_output; dtd := input_dtd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1474) · [debugXML.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d1e63310542f0dc5).

- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L100521)

  Это приведет к сбросу содержимого объявления атрибута как определения XML DTD .

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeDecl(buf := input_buf; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1832) · [valid.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_50d6a9ead9dc45bf).

- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L100534)

  При этом содержимое таблицы атрибутов будет выгружено как определение XML DTD .

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeTable(buf := input_buf; table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1868) · [valid.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e45abf2558a1de0).

- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L100596)

  Это приведет к сбросу содержимого объявления элемента как определения XML DTD .

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpElementDecl(buf := input_buf; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1344) · [valid.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_990b6527305c671c).

- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L100609)

  При этом содержимое таблицы элементов будет выгружено как определение XML DTD .

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpElementTable(buf := input_buf; table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1380) · [valid.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ebd4de52e8170e32).

- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L100648)

  Это приведет к сбросу содержимого объявления нотации как определения XML DTD .

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpNotationDecl(buf := input_buf; nota := input_nota)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2071) · [valid.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ebfddefe57af592).

- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L100660)

  XML_DEPRECATED, все еще используется в lxml.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpNotationTable(buf := input_buf; table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2093) · [valid.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5e78000ce0eeafc7).

- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L106886)

  Освободите memory, используемую hash table объектов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeAttributeTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1754) · [valid.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1a5c77d1a71e6e6).

- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L101471)

  Освободите structure содержимого элемента. Все поддерево удаляется.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeDocElementContent(doc := input_doc; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L876) · [valid.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac9c33ea162244f0).

- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L107185)

  Освободите structure DTD.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeDtd(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L814) · [tree.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_96ce7b7d99cc694e).

- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L107219)

  Освободите structure содержимого элемента. Все поддерево удаляется. Устарело, вместо этого используйте #xmlFreeDocElementContent.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeElementContent(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L931) · [valid.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e2bacfb694b6a90).

- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L107230)

  Освободите memory, используемую hash table элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeElementTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1276) · [valid.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_97c72168d0a38b28).

- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L107294)

  XML_DEPRECATED, необходим для кастомного attributeDecl SAX handler

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeEnumeration(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1432) · [valid.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5eb0309bddfafa22).

- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L107326)

  Освободите memory, используемую hash table ID.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeIDTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2303) · [valid.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_56ee4800bb3558f2).

- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L107670)

  Освободите memory, используемую hash table объектов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeNotationTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2007) · [valid.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddf47dfb471428ac).

- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L108406)

  Освободите memory, используемую hash table Ref.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeRefTable(table := input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2631) · [valid.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d4927e91f671660).

- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L101960)

  Найдите DTD для описания этого атрибута этого элемента.

  **Результат:** xmlAttribute или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdAttrDesc(dtd := input_dtd; elem := input_elem; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2908) · [valid.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f2d32d81c1de8016).

- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L101913)

  Найдите описание этого элемента по DTD.

  **Результат:** xmlElement или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdElementDesc(dtd := input_dtd; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2783) · [valid.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_80d20bda7190e2e7).

- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L101126)

  Найдите общую сущность во внешнем подмножестве `doc`.

  **Результат:** pointer на сущность или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdEntity(doc := input_doc; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [entities.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L447) · [entities.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59b7335254944443).

- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L101926)

  Найдите DTD для описания этого обозначения.

  **Результат:** xmlNotation или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdNotationDesc(dtd := input_dtd; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2965) · [valid.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_40aabe17a237c206).

- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L101944)

  Найдите в DTD описание квалифицированного атрибута этого элемента.

  **Результат:** xmlAttribute или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdQAttrDesc(dtd := input_dtd; elem := input_elem; name := input_name; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2942) · [valid.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b7bdb58f951474c2).

- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L101975)

  Найдите описание этого элемента по DTD.

  **Результат:** xmlElement или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDtdQElementDesc(dtd := input_dtd; name := input_name; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2887) · [valid.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e198299448f99fc8).

- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L101073)

  Найдите в таблице ID документа атрибут с заданным ID.

  **Результат:** атрибут или NULL, если не найден.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetID(doc := input_doc; ID := input_ID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2410) · [valid.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d77fc92b47fa72d3).

- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L101060)

  Найдите набор каталожных номеров для прилагаемого ID.

  **Результат:** список узлов, соответствующих ID или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetRefs(doc := input_doc; ID := input_ID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2748) · [valid.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d24ae257883b0736).

- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L104500)

  Загрузите и проанализируйте DTD.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.
  `input` в любом случае будет освобожден function.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOParseDTD(sax := input_sax; input := input_input; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11573) · [parser.h:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1545)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a9fa810b59d59e4).

- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L101294)

  Выделите structure содержимого элемента для документа.

  **Результат:** новая structure содержимого элемента или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDocElementContent(doc := input_doc; name := input_name; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L695) · [valid.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_17455cf6f6336e6c).

- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L101247)

  Создайте узел DTD.

  **Результат:** pointer на новый object DTD или NULL, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewDtd(doc := input_doc; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L622) · [tree.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e8feff7aff7bcd4a).

- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L98450)

  Содержимое элемента

  **Результат:** новая structure содержимого элемента или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewElementContent(name := input_name; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L752) · [valid.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62b8cf8f1d21a52c).

- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L96881)

  Загрузите и проанализируйте внешнее подмножество.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseDTD(publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11684) · [parser.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05b0ba6d58181955).

- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L107932)

  Разберите объявление нотации. Всегда потребляет '<!'.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseNotationDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5339) · [parserInternals.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52088940d4b447db).

- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L108062)

  Анализ type атрибута Notation.

  **Результат:** дерево атрибутов нотации, построенное при анализе

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseNotationType(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5730) · [parserInternals.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8a800dfb6dc40326).

- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlerror.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2b0c2f4267011b5a).

- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlerror.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44bfd6f6e786babb).

- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L101445)

  Удалите данный атрибут из таблицы ID документа.

  **Результат:** -1, если поиск не удался, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRemoveID(doc := input_doc; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2386) · [valid.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a222dd0bc0519ae).

- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L101432)

  Удалите данный атрибут из таблицы Ref, поддерживаемой внутри.

  **Результат:** -1, если поиск не удался, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRemoveRef(doc := input_doc; attr := input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:2691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2691) · [valid.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef22999403e11e0b).

- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L99492)

  Что делать, если объявление нотации было проанализировано.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2NotationDecl(ctx := input_ctx; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L709) · [SAX2.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_69c77bfd4146912b).

- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L104272)

  Загрузите и проанализируйте внешнее подмножество.

  **Результат:** результирующий xmlDtd или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseDTD(sax := input_sax; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11622) · [parser.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91fce35a17373938).

- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L106185)

  Это приведет к сбросу содержимого определения содержимого элемента. Предназначено только для процедуры отладки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSnprintfElementContent(buf := input_buf; size := input_size; content := input_content; englob := input_englob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L961) · [valid.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ea2527d2141e380).

- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L106199)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSprintfElementContent(buf := input_buf; content := input_content; englob := input_englob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9a58efbd621692e0).

- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L108682)

  Получить статус достоверности из context parser

  **Результат:** значение flag 1, если оно действительно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsValid(reader := input_reader)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlreader.c:4672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4672) · [xmlreader.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d8f7bfd51e23ef8e).

- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97531)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefDoValidityCheckingDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L892) · [parser.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_962e810c6d3a30d2).

- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97564)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefLoadExtDtdDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1010) · [parser.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1447)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e28977792512ab6d).

- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L106110)

  Проверка на основе поддержки регулярных выражений

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidBuildContentModel(ctxt := input_ctxt; elem := input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L586) · [valid.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea5ae671f30e91b6).

- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L101993)

  Создайте/расширьте список потенциальных дочерних элементов, разрешенных деревом контента.

  **Результат:** номер элемента в списке или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidGetPotentialChildren(ctree := input_ctree; names := input_names; len := input_len; max := input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6395) · [valid.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1d19851a0f102a6).

- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L102893)

  нужен только для `xmllint --insert`

  **Результат:** номер элемента в списке или -1 в случае ошибки. Если function возвращает значение `max`, вызывающей стороне предлагается увеличить принимающий array и повторить попытку.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidGetValidElements(prev := input_prev; next := input_next; names := input_names; max := input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:6446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6446) · [valid.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_96b95b90fd4e63b9).

- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L101652)

  Выполняет связанный с проверкой дополнительный шаг нормализации значений атрибутов:

  **Результат:** новая нормализованная string, если нормализация необходима, в противном случае NULL. Вызывающий должен освободить возвращаемое значение.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlValidNormalizeAttributeValue(doc := input_doc; elem := input_elem; name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [valid.c:3556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3556) · [valid.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a081a2d4e63784d8).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
